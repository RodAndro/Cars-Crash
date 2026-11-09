extends Node2D
class_name LevelManager

## Crown Rush: Arena Showdown - Level Manager
## Coordinates campaign match timer, crown/power-up spawning, AI roster,
## HUD synchronization, and win/lose resolution.

@export var level_index: int = 1
@export var arena_bounds: Rect2 = Rect2(Vector2(-1200, -800), Vector2(2400, 1600))
@export var min_crowns_in_arena: int = 12

var player_car: PlayerCar = null
var hud: GameHUD = null
var time_remaining: float = 90.0
var total_time: float = 90.0
var crown_goal: int = 5
var is_game_over: bool = false

# Preloaded scenes
var crown_scene: PackedScene = preload("res://scenes/actors/Crown.tscn")
var mystery_box_scene: PackedScene = preload("res://scenes/actors/MysteryBox.tscn")
var enemy_scene: PackedScene = preload("res://scenes/actors/EnemyCar.tscn")
var player_scene: PackedScene = preload("res://scenes/actors/PlayerCar.tscn")
var pause_menu_scene: PackedScene = preload("res://scenes/ui/PauseMenu.tscn")

# Enemy visual skins
var enemy_textures: Array[Texture2D] = [
	preload("res://assets/art/enemy_car_red.svg"),
	preload("res://assets/art/enemy_car_green.svg"),
	preload("res://assets/art/enemy_car_orange.svg"),
	preload("res://assets/art/enemy_car_purple.svg")
]

func _ready() -> void:
	var config: Dictionary = GameState.get_level_config(level_index)
	crown_goal = config.get("goal", 5)
	total_time = config.get("time_limit", 90.0)
	time_remaining = total_time
	
	_setup_player()
	_setup_hud()
	_spawn_initial_world(config)
	
	# Start background music if not playing
	AudioManager.start_music()

func _setup_player() -> void:
	var spawn_pos: Vector2 = Vector2.ZERO
	var spawn_node: Node2D = get_node_or_null("PlayerSpawn")
	if spawn_node:
		spawn_pos = spawn_node.global_position
		
	player_car = player_scene.instantiate() as PlayerCar
	player_car.global_position = spawn_pos
	add_child(player_car)
	
	player_car.vehicle_destroyed.connect(_on_player_destroyed)
	player_car.crowns_changed.connect(_on_player_crowns_changed)

func _setup_hud() -> void:
	hud = $HUD as GameHUD
	if hud:
		hud.setup_hud(player_car, crown_goal, false)
		hud.pause_requested.connect(_on_pause_requested)

func _spawn_initial_world(config: Dictionary) -> void:
	# Spawn crowns
	for i in range(min_crowns_in_arena):
		_spawn_random_crown()
		
	# Spawn mystery boxes
	var mbox_markers: Array = get_tree().get_nodes_in_group("mystery_box_spawns")
	if not mbox_markers.is_empty():
		for m in mbox_markers:
			var mb: MysteryBox = mystery_box_scene.instantiate() as MysteryBox
			mb.global_position = m.global_position
			add_child(mb)
	else:
		# Fallback: spawn 4 mystery boxes at four quadrants
		var box_positions: Array[Vector2] = [
			Vector2(-400, -300), Vector2(400, -300),
			Vector2(-400, 300), Vector2(400, 300)
		]
		for pos in box_positions:
			var mb: MysteryBox = mystery_box_scene.instantiate() as MysteryBox
			mb.global_position = pos
			add_child(mb)
			
	# Spawn AI opponents
	var num_enemies: int = config.get("enemies", 1)
	var enemy_spawns: Array = get_tree().get_nodes_in_group("enemy_spawns")
	
	for i in range(num_enemies):
		var e: EnemyAI = enemy_scene.instantiate() as EnemyAI
		var spawn_pos: Vector2 = Vector2(randf_range(-600, 600), randf_range(-400, 400))
		if i < enemy_spawns.size():
			spawn_pos = enemy_spawns[i].global_position
			
		e.global_position = spawn_pos
		# Tune aggression and difficulty per level
		e.aggression = clampf(0.25 + float(level_index) * 0.15, 0.25, 0.95)
		e.base_max_speed = 340.0 + float(level_index) * 15.0
		
		# Assign varied car texture
		var skin_idx: int = i % enemy_textures.size()
		var spr: Sprite2D = e.get_node_or_null("Sprite2D")
		if spr:
			spr.texture = enemy_textures[skin_idx]
			
		add_child(e)

func _process(delta: float) -> void:
	if is_game_over:
		return
		
	time_remaining -= delta
	if hud:
		hud.update_timer(time_remaining)
		
	# Check time out lose condition
	if time_remaining <= 0.0:
		_end_level(false, "Time Expired!")
		return
		
	# Keep arena populated with crowns
	var active_crowns: int = get_tree().get_nodes_in_group("crowns").size()
	if active_crowns < min_crowns_in_arena:
		_spawn_random_crown()

func _spawn_random_crown() -> void:
	var c: Crown = crown_scene.instantiate() as Crown
	var random_pos: Vector2 = Vector2(
		randf_range(arena_bounds.position.x + 100, arena_bounds.end.x - 100),
		randf_range(arena_bounds.position.y + 100, arena_bounds.end.y - 100)
	)
	c.global_position = random_pos
	add_child(c)

func _on_player_crowns_changed(new_count: int, _bounty: int) -> void:
	if is_game_over:
		return
	if new_count >= crown_goal:
		_end_level(true, "Goal Reached!")

func _on_player_destroyed(_car: Node) -> void:
	if is_game_over:
		return
	_end_level(false, "Vehicle Destroyed!")

func _end_level(won: bool, reason: String) -> void:
	if is_game_over:
		return
	is_game_over = true
	
	var crowns: int = player_car.crowns_collected if is_instance_valid(player_car) else 0
	GameState.record_campaign_result(level_index, won, crowns, maxf(0.0, time_remaining), total_time, reason)
	
	if won:
		AudioManager.play_victory()
	else:
		AudioManager.play_defeat()
		
	# Brief delay before transitioning to result screen
	var timer: SceneTreeTimer = get_tree().create_timer(1.2)
	timer.timeout.connect(func():
		get_tree().change_scene_to_file("res://scenes/ui/Result.tscn")
	)

func _on_pause_requested() -> void:
	var pause_menu: Node = pause_menu_scene.instantiate()
	add_child(pause_menu)
