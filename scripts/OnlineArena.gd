extends Node2D
class_name OnlineArena

## Crown Rush: Arena Showdown - Online Multiplayer Arena
## Facilitates synchronized 2-4 player local Wi-Fi battles using ENet.
## The host arbitrates crown spawning, scoring, match timer, and final standings.

@export var match_duration: float = 90.0
@export var min_crowns: int = 14
@export var arena_bounds: Rect2 = Rect2(-1100, -750, 2200, 1500)
const CROWN_SNAPSHOT_INTERVAL: float = 1.0

var time_left: float = 90.0
var is_match_active: bool = false

var local_car: PlayerCar = null
var local_peer_id: int = 1
var player_cars: Dictionary = {}

# Preloaded scenes
var player_scene: PackedScene = preload("res://scenes/actors/PlayerCar.tscn")
var projectile_scene: PackedScene = preload("res://scenes/actors/Projectile.tscn")
var crown_scene: PackedScene = preload("res://scenes/actors/Crown.tscn")
var pause_menu_scene: PackedScene = preload("res://scenes/ui/PauseMenu.tscn")

var next_crown_network_id: int = 1
var network_crowns: Dictionary = {} # id -> Crown node
var network_mystery_boxes: Dictionary = {} # id -> MysteryBox node
var next_fire_time_by_peer: Dictionary = {}
var remote_car_states: Dictionary = {}
var crown_snapshot_timer: float = 0.0

@onready var hud: GameHUD = $HUD
@onready var player_spawns: Array[Marker2D] = [$HostSpawn, $GuestSpawn, $PlayerSpawn3, $PlayerSpawn4]

func _ready() -> void:
	time_left = match_duration
	is_match_active = true
	GameState.is_online_match = true
	
	# Listen for network disconnection
	Net.match_disconnected.connect(_on_remote_player_disconnected)
	Net.peer_left.connect(_on_peer_left)
	Net.player_names_updated.connect(_on_player_names_updated)
	Net.player_skins_updated.connect(_on_player_skins_updated)
	var tire_trail_layer: Node2D = Node2D.new()
	tire_trail_layer.name = "TireTrailLayer"
	add_child(tire_trail_layer)
	
	_spawn_multiplayer_cars()
	_spawn_online_mystery_boxes()
	
	if multiplayer.is_server():
		# Host spawns initial crowns and broadcasts them
		_host_spawn_initial_crowns()
		
	# Wire HUD
	hud.setup_hud(local_car, 999, true)
	hud.setup_online_players(Net.get_active_player_ids(), local_peer_id, Net.player_names)
	hud.pause_requested.connect(_on_pause_requested)
	
	# Start music
	AudioManager.start_music()

func _spawn_multiplayer_cars() -> void:
	local_peer_id = multiplayer.get_unique_id()
	var peer_ids: Array[int] = Net.get_active_player_ids()
	if not peer_ids.has(local_peer_id):
		peer_ids.append(local_peer_id)
	peer_ids.sort()

	for index in range(mini(peer_ids.size(), player_spawns.size())):
		var peer_id: int = peer_ids[index]
		var car: PlayerCar = player_scene.instantiate() as PlayerCar
		car.name = "Car_Peer_" + str(peer_id)
		car.set_multiplayer_authority(peer_id)
		car.global_position = player_spawns[index].global_position
		add_child(car)
		player_cars[peer_id] = car

		if peer_id == local_peer_id:
			local_car = car
		else:
			var remote_camera: Camera2D = car.get_node_or_null("Camera2D") as Camera2D
			if remote_camera:
				remote_camera.enabled = false
			var car_sprite: Sprite2D = car.get_node_or_null("Sprite2D") as Sprite2D
			if car_sprite and Net.player_skins.has(peer_id):
				car_sprite.texture = GameState.VEHICLE_SKIN_TEXTURES[int(Net.player_skins[peer_id])]

	if is_instance_valid(local_car):
		local_car.crowns_changed.connect(_on_local_car_crowns_changed)

func _physics_process(delta: float) -> void:
	if not is_match_active:
		return
	_apply_remote_car_states(delta)
	if not multiplayer.is_server():
		crown_snapshot_timer -= delta
		if crown_snapshot_timer <= 0.0:
			_request_crown_snapshot()
			crown_snapshot_timer = CROWN_SNAPSHOT_INTERVAL
		
	# Broadcast local car transform to remote peer
	if is_instance_valid(local_car):
		if multiplayer.is_server():
			rpc("rpc_sync_car_state", local_peer_id, local_car.global_position, local_car.rotation, local_car.velocity)
		else:
			rpc_id(1, "rpc_submit_car_state", local_peer_id, local_car.global_position, local_car.rotation, local_car.velocity)
		
	# Host tick timer and crown generation
	if multiplayer.is_server():
		time_left -= delta
		rpc("rpc_sync_timer", time_left)
		
		if time_left <= 0.0:
			_host_conclude_match()
			return
		_host_check_survivors()
		if not is_match_active:
			return
			
		# Check crown count
		if network_crowns.size() < min_crowns:
			_host_spawn_crown()

func _request_crown_snapshot() -> void:
	if is_match_active and not multiplayer.is_server():
		rpc_id(1, "rpc_request_crown_snapshot")

@rpc("any_peer", "call_remote", "reliable")
func rpc_request_crown_snapshot() -> void:
	if not multiplayer.is_server():
		return
	var sender_id: int = multiplayer.get_remote_sender_id()
	var snapshot: Dictionary = {}
	for crown_id in network_crowns:
		var crown: Crown = network_crowns[crown_id] as Crown
		if is_instance_valid(crown):
			snapshot[crown_id] = crown.global_position
	rpc_id(sender_id, "rpc_sync_crown_snapshot", snapshot)

@rpc("authority", "call_remote", "reliable")
func rpc_sync_crown_snapshot(snapshot: Dictionary) -> void:
	var snapshot_ids: Dictionary = {}
	for crown_id in snapshot:
		var network_id: int = int(crown_id)
		snapshot_ids[network_id] = true
		_ensure_network_crown(network_id, snapshot[crown_id])
	for crown_id in network_crowns.keys():
		if snapshot_ids.has(int(crown_id)):
			continue
		var stale_crown: Node = network_crowns[crown_id]
		network_crowns.erase(crown_id)
		if is_instance_valid(stale_crown):
			stale_crown.queue_free()

@rpc("any_peer", "call_remote", "unreliable_ordered")
func rpc_submit_car_state(peer_id: int, pos: Vector2, rot: float, vel: Vector2) -> void:
	if not multiplayer.is_server() or multiplayer.get_remote_sender_id() != peer_id or not player_cars.has(peer_id):
		return
	rpc("rpc_sync_car_state", peer_id, pos, rot, vel)

@rpc("authority", "call_local", "unreliable_ordered")
func rpc_sync_car_state(peer_id: int, pos: Vector2, rot: float, vel: Vector2) -> void:
	if peer_id == local_peer_id:
		return
	var remote_car: PlayerCar = player_cars.get(peer_id) as PlayerCar
	if not is_instance_valid(remote_car):
		return
	remote_car_states[peer_id] = {"position": pos, "rotation": rot, "velocity": vel}

func _apply_remote_car_states(delta: float) -> void:
	for peer_id in remote_car_states:
		var remote_car: PlayerCar = player_cars.get(peer_id) as PlayerCar
		if not is_instance_valid(remote_car):
			continue
		var state: Dictionary = remote_car_states[peer_id]
		var max_correction: float = maxf(8.0, remote_car.base_max_speed * delta * 1.8)
		remote_car.global_position = remote_car.global_position.move_toward(state["position"], max_correction)
		remote_car.rotation = lerp_angle(remote_car.rotation, state["rotation"], clampf(delta * 12.0, 0.0, 1.0))
		remote_car.velocity = state["velocity"]

func request_online_projectile(peer_id: int) -> void:
	if not is_match_active or not player_cars.has(peer_id):
		return
	if multiplayer.is_server():
		_host_spawn_online_projectile(peer_id)
	else:
		rpc_id(1, "rpc_request_online_projectile", peer_id)

@rpc("any_peer", "call_remote", "reliable")
func rpc_request_online_projectile(peer_id: int) -> void:
	if not multiplayer.is_server() or multiplayer.get_remote_sender_id() != peer_id:
		return
	_host_spawn_online_projectile(peer_id)

func _host_spawn_online_projectile(peer_id: int) -> void:
	var shooter: PlayerCar = player_cars.get(peer_id) as PlayerCar
	if not is_instance_valid(shooter) or shooter.is_destroyed:
		return
	var now_msec: int = Time.get_ticks_msec()
	if now_msec < int(next_fire_time_by_peer.get(peer_id, 0)):
		return
	var cooldown_msec: int = int(shooter.base_fire_cooldown * 1000.0)
	if shooter.active_powerup == VehicleController.PowerUpType.RAPID_FIRE:
		cooldown_msec = int(float(cooldown_msec) * 0.4)
	next_fire_time_by_peer[peer_id] = now_msec + cooldown_msec
	var muzzle: Marker2D = shooter.get_node_or_null("Muzzle") as Marker2D
	if muzzle:
		rpc("rpc_spawn_online_projectile", peer_id, muzzle.global_position, shooter.rotation)

@rpc("authority", "call_local", "reliable")
func rpc_spawn_online_projectile(peer_id: int, spawn_position: Vector2, spawn_rotation: float) -> void:
	var shooter: PlayerCar = player_cars.get(peer_id) as PlayerCar
	if not is_instance_valid(shooter):
		return
	var projectile: Projectile = projectile_scene.instantiate() as Projectile
	projectile.global_position = spawn_position
	projectile.rotation = spawn_rotation
	projectile.shooter = shooter
	projectile.shooter_peer_id = peer_id
	projectile.online_match = true
	add_child(projectile)

func handle_online_projectile_hit(shooter_peer_id: int, target_car: PlayerCar, damage: float) -> void:
	if not multiplayer.is_server() or not is_instance_valid(target_car):
		return
	var target_peer_id: int = _get_peer_id_for_car(target_car)
	if target_peer_id == 0 or target_peer_id == shooter_peer_id or target_car.is_destroyed:
		return
	if target_car.is_invulnerable or target_car.active_powerup == VehicleController.PowerUpType.SHIELD:
		return
	target_car.current_health = maxf(0.0, target_car.current_health - damage)
	target_car.health_changed.emit(target_car.current_health, target_car.max_health)
	AudioManager.play_hit()
	if target_car.current_health <= 0.0:
		target_car.is_destroyed = true
		target_car.velocity = Vector2.ZERO
		target_car.collision_shape.set_deferred("disabled", true)
		target_car.sprite.modulate = Color(0.45, 0.5, 0.58, 1.0)
		EffectPool.play_explosion(target_car.global_position)
		AudioManager.play_explosion()
	rpc("rpc_sync_player_health", target_peer_id, target_car.current_health, target_car.is_destroyed)

func _get_peer_id_for_car(target_car: PlayerCar) -> int:
	for peer_id in player_cars:
		if player_cars[peer_id] == target_car:
			return int(peer_id)
	return 0

@rpc("authority", "call_local", "reliable")
func rpc_sync_player_health(peer_id: int, health: float, eliminated: bool) -> void:
	var target_car: PlayerCar = player_cars.get(peer_id) as PlayerCar
	if not is_instance_valid(target_car):
		return
	if not is_equal_approx(target_car.current_health, health):
		target_car.current_health = health
		target_car.health_changed.emit(health, target_car.max_health)
	if eliminated and not target_car.is_destroyed:
		target_car.is_destroyed = true
		target_car.velocity = Vector2.ZERO
		target_car.collision_shape.set_deferred("disabled", true)
		target_car.sprite.modulate = Color(0.45, 0.5, 0.58, 1.0)
		EffectPool.play_explosion(target_car.global_position)
		AudioManager.play_explosion()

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
	_ensure_network_crown(cid, pos)

func _ensure_network_crown(cid: int, pos: Vector2) -> void:
	if network_crowns.has(cid) and is_instance_valid(network_crowns[cid]):
		return
	var c: Crown = crown_scene.instantiate() as Crown
	c.global_position = pos
	add_child(c)
	network_crowns[cid] = c
	# Hook collection
	c.body_entered.connect(func(body):
		if body == local_car:
			_request_collect_crown(cid)
	)

func _request_collect_crown(cid: int) -> void:
	if not is_match_active:
		return
	if multiplayer.is_server():
		_host_collect_crown(cid, local_peer_id)
	else:
		rpc_id(1, "rpc_request_collect_crown", cid, local_peer_id)

@rpc("any_peer", "call_remote", "reliable")
func rpc_request_collect_crown(cid: int, collector_peer_id: int) -> void:
	if not multiplayer.is_server():
		return
	var sender_id: int = multiplayer.get_remote_sender_id()
	if sender_id != collector_peer_id:
		return
	_host_collect_crown(cid, collector_peer_id)

func _host_collect_crown(cid: int, collector_peer_id: int) -> void:
	if not is_match_active or not player_cars.has(collector_peer_id):
		return
	if not network_crowns.has(cid):
		return
	var collector: PlayerCar = player_cars[collector_peer_id] as PlayerCar
	if not is_instance_valid(collector) or collector.is_destroyed:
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
			
	var collector_car: PlayerCar = player_cars.get(collector_peer_id) as PlayerCar
	if is_instance_valid(collector_car):
		collector_car.collect_crown(1)
		if collector_peer_id != local_peer_id and hud:
			hud.update_opponent_crowns(collector_car.crowns_collected, collector_peer_id)

func _on_local_car_crowns_changed(new_count: int, bounty: int) -> void:
	if hud:
		hud.update_crowns(new_count, bounty)

func _host_check_survivors() -> void:
	var active_peer_ids: Array[int] = Net.get_active_player_ids()
	if active_peer_ids.size() < 2:
		return
	var survivors: Array[int] = []
	for peer_id in active_peer_ids:
		var car: PlayerCar = player_cars.get(peer_id) as PlayerCar
		if is_instance_valid(car) and not car.is_destroyed:
			survivors.append(peer_id)
	if survivors.size() == 1:
		_host_conclude_match(survivors[0])

func _host_conclude_match(survivor_peer_id: int = 0) -> void:
	if not is_match_active:
		return
	is_match_active = false
	var scores: Dictionary = {}
	var winning_peer_ids: Array[int] = []
	var highest_score: int = -1
	for peer_id in Net.get_active_player_ids():
		var car: PlayerCar = player_cars.get(peer_id) as PlayerCar
		var score: int = car.crowns_collected if is_instance_valid(car) else 0
		scores[peer_id] = score
		if score > highest_score:
			highest_score = score
			winning_peer_ids = [peer_id]
		elif score == highest_score:
			winning_peer_ids.append(peer_id)
	var is_draw: bool = survivor_peer_id == 0 and winning_peer_ids.size() != 1
	var winner_peer_id: int = survivor_peer_id
	if winner_peer_id == 0 and not is_draw:
		winner_peer_id = winning_peer_ids[0]
	var reason: String = "IT'S A DRAW!" if is_draw else "PLAYER " + str(winner_peer_id) + " WINS!"
	rpc("rpc_match_finished", scores, winner_peer_id, is_draw, reason)

@rpc("authority", "call_local", "reliable")
func rpc_match_finished(scores: Dictionary, winner_peer_id: int, is_draw: bool, reason: String) -> void:
	is_match_active = false
	Net.is_match_started = false
	if multiplayer.is_server():
		Net.reset_player_readiness()
	var my_crowns: int = int(scores.get(local_peer_id, 0))
	var opp_crowns: int = 0
	for peer_id in scores:
		if int(peer_id) != local_peer_id:
			opp_crowns = maxi(opp_crowns, int(scores[peer_id]))
	var i_won: bool = not is_draw and winner_peer_id == local_peer_id
	
	GameState.record_online_result(i_won, is_draw, my_crowns, opp_crowns, reason, scores, local_peer_id, winner_peer_id, Net.player_names)
	
	var timer: SceneTreeTimer = get_tree().create_timer(1.2)
	timer.timeout.connect(func():
		SceneTransitions.change_to("res://scenes/ui/Result.tscn")
	)

func _on_remote_player_disconnected(reason: String) -> void:
	# Show notice and return to Lobby
	is_match_active = false
	GameState.record_online_result(false, false, 0, 0, reason)
	SceneTransitions.change_to("res://scenes/ui/Lobby.tscn")

func _on_peer_left(peer_id: int) -> void:
	if not player_cars.has(peer_id):
		return
	remote_car_states.erase(peer_id)
	var leaving_car: Node = player_cars[peer_id]
	player_cars.erase(peer_id)
	if is_instance_valid(leaving_car):
		leaving_car.queue_free()
	if hud:
		hud.remove_online_player(peer_id)

func _on_player_names_updated(names: Dictionary) -> void:
	for peer_id in player_cars:
		var car: PlayerCar = player_cars[peer_id] as PlayerCar
		if is_instance_valid(car):
			car.set_online_display_name(str(names.get(peer_id, "Player " + str(peer_id))))
	if hud:
		hud.setup_online_players(Net.get_active_player_ids(), local_peer_id, names)

func _on_player_skins_updated(skins: Dictionary) -> void:
	for peer_id in skins:
		var peer_id_int: int = int(peer_id)
		if peer_id_int == local_peer_id or not player_cars.has(peer_id_int):
			continue
		var car: PlayerCar = player_cars[peer_id_int] as PlayerCar
		var car_sprite: Sprite2D = car.get_node_or_null("Sprite2D") as Sprite2D
		if is_instance_valid(car_sprite):
			var skin_index: int = clampi(int(skins[peer_id]), 0, GameState.VEHICLE_SKIN_TEXTURES.size() - 1)
			car_sprite.texture = GameState.VEHICLE_SKIN_TEXTURES[skin_index]

func _on_pause_requested() -> void:
	var pause_menu: Node = pause_menu_scene.instantiate()
	add_child(pause_menu)

func request_return_to_lobby() -> void:
	if not is_match_active:
		return
	if multiplayer.is_server():
		Net.reset_player_readiness()
		rpc("rpc_return_to_lobby")
	else:
		rpc_id(1, "rpc_request_return_to_lobby")

@rpc("any_peer", "call_remote", "reliable")
func rpc_request_return_to_lobby() -> void:
	if not multiplayer.is_server():
		return
	var sender_id: int = multiplayer.get_remote_sender_id()
	if not Net.get_active_player_ids().has(sender_id):
		return
	Net.reset_player_readiness()
	rpc("rpc_return_to_lobby")

@rpc("authority", "call_local", "reliable")
func rpc_return_to_lobby() -> void:
	is_match_active = false
	Net.is_match_started = false
	SceneTransitions.change_to("res://scenes/ui/Lobby.tscn")

func _spawn_online_mystery_boxes() -> void:
	var positions: Array[Vector2] = [
		Vector2(-520.0, -340.0), Vector2(520.0, -340.0),
		Vector2(-520.0, 340.0), Vector2(520.0, 340.0)
	]
	for index in range(positions.size()):
		var box: MysteryBox = preload("res://scenes/actors/MysteryBox.tscn").instantiate() as MysteryBox
		box.network_id = index + 1
		box.global_position = positions[index]
		add_child(box)
		network_mystery_boxes[box.network_id] = box

func request_online_mystery_box(box_id: int) -> void:
	if not is_match_active or not local_car or local_car.is_destroyed:
		return
	if multiplayer.is_server():
		_host_collect_mystery_box(box_id, local_peer_id)
	else:
		rpc_id(1, "rpc_request_collect_mystery_box", box_id, local_peer_id)

@rpc("any_peer", "call_remote", "reliable")
func rpc_request_collect_mystery_box(box_id: int, collector_peer_id: int) -> void:
	if not multiplayer.is_server() or multiplayer.get_remote_sender_id() != collector_peer_id:
		return
	_host_collect_mystery_box(box_id, collector_peer_id)

func _host_collect_mystery_box(box_id: int, collector_peer_id: int) -> void:
	if not is_match_active:
		return
	var box: MysteryBox = network_mystery_boxes.get(box_id) as MysteryBox
	var collector: PlayerCar = player_cars.get(collector_peer_id) as PlayerCar
	if not is_instance_valid(box) or not box.is_available or not is_instance_valid(collector) or collector.is_destroyed:
		return
	if collector.global_position.distance_squared_to(box.global_position) > 80.0 * 80.0:
		return
	var rewards: Array[int] = [
		MysteryBox.RewardType.NITRO,
		MysteryBox.RewardType.SHIELD,
		MysteryBox.RewardType.RAPID_FIRE
	]
	if collector.current_health < collector.max_health:
		rewards.append(MysteryBox.RewardType.HEALTH)
	var reward: int = rewards[randi() % rewards.size()]
	var health_after: float = collector.current_health
	if reward == MysteryBox.RewardType.HEALTH:
		health_after = minf(collector.max_health, health_after + box.health_restore)
	rpc("rpc_apply_mystery_box_reward", box_id, collector_peer_id, reward, health_after)
	var timer: SceneTreeTimer = get_tree().create_timer(box.respawn_cooldown)
	timer.timeout.connect(func():
		if is_match_active:
			rpc("rpc_respawn_mystery_box", box_id)
	)

@rpc("authority", "call_local", "reliable")
func rpc_apply_mystery_box_reward(box_id: int, collector_peer_id: int, reward: int, health_after: float) -> void:
	var box: MysteryBox = network_mystery_boxes.get(box_id) as MysteryBox
	if is_instance_valid(box):
		box.consume_online()
	var collector: PlayerCar = player_cars.get(collector_peer_id) as PlayerCar
	if not is_instance_valid(collector):
		return
	if reward == MysteryBox.RewardType.HEALTH:
		collector.current_health = health_after
		collector.health_changed.emit(collector.current_health, collector.max_health)
	else:
		collector.apply_powerup(reward)

@rpc("authority", "call_local", "reliable")
func rpc_respawn_mystery_box(box_id: int) -> void:
	var box: MysteryBox = network_mystery_boxes.get(box_id) as MysteryBox
	if is_instance_valid(box):
		box.respawn_online()
