extends Node2D
class_name OnlineArena

## Crown Rush: Arena Showdown - Online Multiplayer Arena
## Facilitates synchronized 2-player local Wi-Fi battles using Godot High-Level Multiplayer (ENet).
## Host arbitrates crown spawning, scoring, match timer, and victory resolution.

@export var match_duration: float = 90.0
@export var min_crowns: int = 14
@export var arena_bounds: Rect2 = Rect2(-1100, -750, 2200, 1500)

var time_left: float = 90.0
var is_match_active: bool = false
var host_crowns: int = 0
var guest_crowns: int = 0

var local_car: PlayerCar = null
var remote_car: PlayerCar = null

# Preloaded scenes
var player_scene: PackedScene = preload("res://scenes/actors/PlayerCar.tscn")
var crown_scene: PackedScene = preload("res://scenes/actors/Crown.tscn")
var pause_menu_scene: PackedScene = preload("res://scenes/ui/PauseMenu.tscn")

var next_crown_network_id: int = 1
var network_crowns: Dictionary = {} # id -> Crown node

@onready var hud: GameHUD = $HUD
@onready var host_spawn: Marker2D = $HostSpawn
@onready var guest_spawn: Marker2D = $GuestSpawn

func _ready() -> void:
	time_left = match_duration
	is_match_active = true
	GameState.is_online_match = true
	
	# Listen for network disconnection
	Net.match_disconnected.connect(_on_remote_player_disconnected)
	
	_spawn_multiplayer_cars()
	
	if multiplayer.is_server():
		# Host spawns initial crowns and broadcasts them
		_host_spawn_initial_crowns()
		
	# Wire HUD
	hud.setup_hud(local_car, 999, true)
	hud.pause_requested.connect(_on_pause_requested)
	
	# Start music
	AudioManager.start_music()

func _spawn_multiplayer_cars() -> void:
	var my_peer_id: int = multiplayer.get_unique_id()
	var other_peer_id: int = Net.opponent_peer_id
	
	# Determine host / guest cars
	var car_host: PlayerCar = player_scene.instantiate() as PlayerCar
	car_host.name = "Car_Host"
	car_host.global_position = host_spawn.global_position
	add_child(car_host)
	
	var car_guest: PlayerCar = player_scene.instantiate() as PlayerCar
	car_guest.name = "Car_Guest"
	car_guest.global_position = guest_spawn.global_position
	# Change guest car skin to purple/red
	var guest_spr: Sprite2D = car_guest.get_node_or_null("Sprite2D")
	if guest_spr:
		guest_spr.texture = preload("res://assets/art/enemy_car_purple.svg")
	add_child(car_guest)
	
	if multiplayer.is_server():
		car_host.set_multiplayer_authority(1)
		car_guest.set_multiplayer_authority(other_peer_id)
		local_car = car_host
		remote_car = car_guest
	else:
		car_host.set_multiplayer_authority(1)
		car_guest.set_multiplayer_authority(my_peer_id)
		local_car = car_guest
		remote_car = car_host
		
	# Remote car shouldn't have active camera
	var remote_cam: Camera2D = remote_car.get_node_or_null("Camera2D")
	if remote_cam:
		remote_cam.enabled = false
		
	# Wire crown collection requests to host
	local_car.crowns_changed.connect(_on_local_car_crowns_changed)

func _physics_process(delta: float) -> void:
	if not is_match_active:
		return
		
	# Broadcast local car transform to remote peer
	if is_instance_valid(local_car):
		rpc("rpc_sync_car_state", local_car.global_position, local_car.rotation, local_car.velocity, local_car.current_health, local_car.crowns_collected)
		
	# Host tick timer and crown generation
	if multiplayer.is_server():
		time_left -= delta
		rpc("rpc_sync_timer", time_left)
		
		if time_left <= 0.0:
			_host_conclude_match()
			
		# Check crown count
		if network_crowns.size() < min_crowns:
			_host_spawn_crown()

@rpc("any_peer", "call_remote", "unreliable_ordered")
func rpc_sync_car_state(pos: Vector2, rot: float, vel: Vector2, hp: float, crowns: int) -> void:
	if is_instance_valid(remote_car):
		# Smooth interpolation
		remote_car.global_position = remote_car.global_position.lerp(pos, 0.45)
		remote_car.rotation = lerp_angle(remote_car.rotation, rot, 0.45)
		remote_car.velocity = vel
		remote_car.current_health = hp
		remote_car.crowns_collected = crowns
		
		# Update remote opponent score on HUD
		if hud:
			hud.update_opponent_crowns(crowns)

@rpc("authority", "call_local", "unreliable_ordered")
func rpc_sync_timer(t: float) -> void:
	time_left = t
	if hud:
		hud.update_timer(time_left)

func _host_spawn_initial_crowns() -> void:
	for i in range(min_crowns):
		_host_spawn_crown()

func _host_spawn_crown() -> void:
	var cid: int = next_crown_network_id
	next_crown_network_id += 1
	var pos: Vector2 = Vector2(
		randf_range(arena_bounds.position.x + 100, arena_bounds.end.x - 100),
		randf_range(arena_bounds.position.y + 100, arena_bounds.end.y - 100)
	)
	rpc("rpc_spawn_crown", cid, pos)

@rpc("authority", "call_local", "reliable")
func rpc_spawn_crown(cid: int, pos: Vector2) -> void:
	var c: Crown = crown_scene.instantiate() as Crown
	c.global_position = pos
	network_crowns[cid] = c
	add_child(c)
	# Hook collection
	c.body_entered.connect(func(body):
		if body == local_car:
			rpc_id(1, "rpc_request_collect_crown", cid, multiplayer.get_unique_id())
	)

@rpc("any_peer", "call_local", "reliable")
func rpc_request_collect_crown(cid: int, collector_peer_id: int) -> void:
	if not multiplayer.is_server():
		return
	if not network_crowns.has(cid):
		return
		
	# Validate and remove crown
	rpc("rpc_remove_crown", cid, collector_peer_id)

@rpc("authority", "call_local", "reliable")
func rpc_remove_crown(cid: int, collector_peer_id: int) -> void:
	if network_crowns.has(cid):
		var c: Node = network_crowns[cid]
		network_crowns.erase(cid)
		if is_instance_valid(c):
			c.queue_free()
			
	# Update crown counter for the collector
	if collector_peer_id == multiplayer.get_unique_id():
		if is_instance_valid(local_car):
			local_car.collect_crown(1)
	else:
		if is_instance_valid(remote_car):
			remote_car.collect_crown(1)
			if hud:
				hud.update_opponent_crowns(remote_car.crowns_collected)

func _on_local_car_crowns_changed(new_count: int, bounty: int) -> void:
	if hud:
		hud.update_crowns(new_count, bounty)

func _host_conclude_match() -> void:
	if not is_match_active:
		return
	is_match_active = false
	
	var my_crowns: int = local_car.crowns_collected if is_instance_valid(local_car) else 0
	var their_crowns: int = remote_car.crowns_collected if is_instance_valid(remote_car) else 0
	
	var host_won: bool = my_crowns > their_crowns
	var is_draw: bool = (my_crowns == their_crowns)
	
	rpc("rpc_match_finished", host_won, is_draw, my_crowns, their_crowns)

@rpc("authority", "call_local", "reliable")
func rpc_match_finished(host_won: bool, is_draw: bool, h_crowns: int, g_crowns: int) -> void:
	is_match_active = false
	var am_i_host: bool = multiplayer.is_server()
	var my_crowns: int = h_crowns if am_i_host else g_crowns
	var opp_crowns: int = g_crowns if am_i_host else h_crowns
	var i_won: bool = (host_won and am_i_host) or (!host_won and !am_i_host and !is_draw)
	
	var reason_text: String = "MATCH FINISHED!"
	if is_draw:
		reason_text = "IT'S A DRAW!"
	elif i_won:
		reason_text = "VICTORY!"
	else:
		reason_text = "DEFEAT!"
		
	GameState.record_online_result(i_won, is_draw, my_crowns, opp_crowns, reason_text)
	
	if i_won and not is_draw:
		AudioManager.play_victory()
	else:
		AudioManager.play_defeat()
		
	var timer: SceneTreeTimer = get_tree().create_timer(1.2)
	timer.timeout.connect(func():
		Net.disconnect_match()
		get_tree().change_scene_to_file("res://scenes/ui/Result.tscn")
	)

func _on_remote_player_disconnected(reason: String) -> void:
	# Show notice and return to Lobby
	is_match_active = false
	GameState.record_online_result(false, false, 0, 0, reason)
	get_tree().change_scene_to_file("res://scenes/ui/Lobby.tscn")

func _on_pause_requested() -> void:
	var pause_menu: Node = pause_menu_scene.instantiate()
	add_child(pause_menu)
