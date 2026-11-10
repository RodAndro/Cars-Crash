extends Node2D
class_name LevelManager

## Crown Rush: Arena Showdown - Level Manager
## Coordinates campaign match timer, crown/power-up spawning, AI roster,
## HUD synchronization, and win/lose resolution.

@export var level_index: int = 1
@export var arena_bounds: Rect2 = Rect2(Vector2(-1200, -800), Vector2(2400, 1600))
@export var min_crowns_in_arena: int = 12
@export var endless_mode: bool = false

var player_car: PlayerCar = null
var hud: GameHUD = null
var time_remaining: float = 90.0
var total_time: float = 90.0
var elapsed_time: float = 0.0
var crown_refresh_timer: float = 0.0
var next_endless_wave_time: float = 45.0
var crown_goal: int = 5
var car_goal: int = 1
var cars_destroyed: int = 0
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
	if not endless_mode and (level_index < 1 or level_index > GameState.LEVEL_CONFIGS.size() or level_index > GameState.unlocked_level):
		push_warning("Blocked access to locked or invalid campaign level: " + str(level_index))
		call_deferred("_return_to_level_select")
		return

	var config: Dictionary
	if endless_mode:
		GameState.is_online_match = false
		GameState.is_endless_mode = true
		crown_goal = 0
		total_time = 0.0
		time_remaining = 0.0
		config = {"enemies": 1}
	else:
		GameState.is_endless_mode = false
		config = GameState.get_level_config(level_index)
		crown_goal = config.get("goal", 5)
		car_goal = config.get("destroy_goal", 1)
		total_time = config.get("time_limit", 90.0)
		time_remaining = total_time
	var tire_trail_layer: Node2D = Node2D.new()
	tire_trail_layer.name = "TireTrailLayer"
	add_child(tire_trail_layer)
	
	_setup_player()
	_setup_hud()
	_spawn_initial_world(config)
	
	# Start background music if not playing
	AudioManager.start_music()
	
	if not endless_mode and level_index == 1 and not GameState.has_seen_tutorial:
		_show_tutorial_overlay()

func _return_to_level_select() -> void:
	SceneTransitions.change_to("res://scenes/ui/LevelSelect.tscn")

func _show_tutorial_overlay() -> void:
	var canvas: CanvasLayer = CanvasLayer.new()
	canvas.layer = 20
	add_child(canvas)
	
	var dim: ColorRect = ColorRect.new()
	dim.color = Color(0, 0, 0, 0.7)
	dim.set_anchors_preset(Control.PRESET_FULL_RECT)
	canvas.add_child(dim)
	
	var card: PanelContainer = PanelContainer.new()
	card.custom_minimum_size = Vector2(560, 360)
	card.set_anchors_preset(Control.PRESET_CENTER)
	card.position = Vector2(-280, -180)
	canvas.add_child(card)
	
	var style: StyleBoxFlat = StyleBoxFlat.new()
	style.bg_color = Color(0.08, 0.12, 0.18, 0.98)
	style.set_corner_radius_all(16)
	style.content_margin_left = 32
	style.content_margin_right = 32
	style.content_margin_top = 24
	style.content_margin_bottom = 24
	card.add_theme_stylebox_override("panel", style)
	
	var vbox: VBoxContainer = VBoxContainer.new()
	vbox.add_theme_constant_override("separation", 14)
	card.add_child(vbox)
	
	var title: Label = Label.new()
	title.text = "MISSION BRIEFING - HOW TO PLAY"
	title.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	title.add_theme_font_size_override("font_size", 22)
	title.add_theme_color_override("font_color", Color(1, 0.85, 0.2, 1))
	vbox.add_child(title)
	
	var tip1: Label = Label.new()
	tip1.text = "1. DRIVING: Use Left Virtual Joystick (or WASD / Arrow Keys) to steer & accelerate."
	tip1.add_theme_font_size_override("font_size", 15)
	tip1.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	vbox.add_child(tip1)
	
	var tip2: Label = Label.new()
	tip2.text = "2. CROWNS: Collect crowns to increase bounty. Your car expands as bounty grows!"
	tip2.add_theme_font_size_override("font_size", 15)
	tip2.add_theme_color_override("font_color", Color(1, 0.9, 0.3, 1))
	tip2.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	vbox.add_child(tip2)
	
	var tip3: Label = Label.new()
	tip3.text = "3. COMBAT: Tap FIRE (or Space) to destroy rivals. Destroyed cars drop their crowns!"
	tip3.add_theme_font_size_override("font_size", 15)
	tip3.add_theme_color_override("font_color", Color(1, 0.4, 0.4, 1))
	tip3.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	vbox.add_child(tip3)
	
	var tip4: Label = Label.new()
	tip4.text = "4. POWER-UPS: Crash into mystery boxes for Nitro Boost, Shield, or Rapid Fire."
	tip4.add_theme_font_size_override("font_size", 15)
	tip4.add_theme_color_override("font_color", Color(0.3, 0.8, 1, 1))
	tip4.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	vbox.add_child(tip4)
	
	var start_btn: Button = Button.new()
	start_btn.text = "START BATTLE!"
	start_btn.custom_minimum_size = Vector2(220, 48)
	start_btn.size_flags_horizontal = Control.SIZE_SHRINK_CENTER
	start_btn.add_theme_font_size_override("font_size", 18)
	vbox.add_child(start_btn)
	
	start_btn.pressed.connect(func():
		AudioManager.play_click()
		GameState.has_seen_tutorial = true
		GameState.save_progress()
		canvas.queue_free()
	)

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
		hud.setup_hud(player_car, crown_goal, false, endless_mode, car_goal)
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
			
		_spawn_enemy(i, spawn_pos)

func _spawn_enemy(enemy_index: int, spawn_pos: Vector2) -> void:
	var enemy: EnemyAI = enemy_scene.instantiate() as EnemyAI
	enemy.global_position = spawn_pos
	enemy.vehicle_destroyed.connect(_on_enemy_destroyed)
	if endless_mode:
		enemy.aggression = clampf(0.35 + elapsed_time * 0.002, 0.35, 0.95)
		enemy.base_max_speed = 340.0 + minf(elapsed_time * 0.25, 90.0)
	else:
		enemy.aggression = clampf(0.25 + float(level_index) * 0.15, 0.25, 0.95)
		enemy.base_max_speed = 340.0 + float(level_index) * 15.0
	var skin_index: int = enemy_index % enemy_textures.size()
	var enemy_sprite: Sprite2D = enemy.get_node_or_null("Sprite2D")
	if enemy_sprite:
		enemy_sprite.texture = enemy_textures[skin_index]
	add_child(enemy)

func _process(delta: float) -> void:
	if is_game_over:
		return

	if endless_mode:
		elapsed_time += delta
		time_remaining = elapsed_time
		if hud:
			hud.update_timer(elapsed_time)
		_update_endless_waves()
	else:
		time_remaining -= delta
		if hud:
			hud.update_timer(time_remaining)
		if time_remaining <= 0.0:
			_end_level(false, "Time Expired!")
			return
		
	# Refresh crown population periodically to avoid rebuilding the group list each frame.
	crown_refresh_timer -= delta
	if crown_refresh_timer <= 0.0:
		crown_refresh_timer = 0.25
		var active_crowns: int = get_tree().get_nodes_in_group("crowns").size()
		if active_crowns < min_crowns_in_arena:
			_spawn_random_crown()

func _update_endless_waves() -> void:
	if not endless_mode or elapsed_time < next_endless_wave_time:
		return
	next_endless_wave_time += 45.0
	var enemies: Array[Node] = get_tree().get_nodes_in_group("enemies")
	if enemies.size() >= 4:
		return
	var spawn_position: Vector2 = Vector2(
		randf_range(arena_bounds.position.x + 180.0, arena_bounds.end.x - 180.0),
		randf_range(arena_bounds.position.y + 180.0, arena_bounds.end.y - 180.0)
	)
	_spawn_enemy(enemies.size(), spawn_position)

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
	if endless_mode:
		GameState.update_endless_high_score(new_count, cars_destroyed)
		if hud:
			hud.update_endless_high_score(GameState.endless_high_score, GameState.endless_high_cars_destroyed)
		return
	_check_campaign_objectives(new_count)

func _on_enemy_destroyed(_enemy: Node, killer: Node) -> void:
	if is_game_over or killer != player_car:
		return
	cars_destroyed += 1
	if hud:
		hud.update_car_destruction(cars_destroyed)
	if endless_mode:
		GameState.update_endless_high_score(player_car.crowns_collected, cars_destroyed)
		if hud:
			hud.update_endless_high_score(GameState.endless_high_score, GameState.endless_high_cars_destroyed)
		return
	_check_campaign_objectives(player_car.crowns_collected)

func _check_campaign_objectives(crowns: int) -> void:
	if not endless_mode and crowns >= crown_goal and cars_destroyed >= car_goal:
		_end_level(true, "Both Objectives Complete!")

func _on_player_destroyed(_car: Node, _killer: Node) -> void:
	if is_game_over:
		return
	_end_level(false, "Vehicle Destroyed!")

func _end_level(won: bool, reason: String, is_draw: bool = false) -> void:
	if is_game_over:
		return
	if endless_mode:
		is_game_over = true
		var endless_crowns: int = player_car.crowns_collected if is_instance_valid(player_car) else 0
		GameState.record_endless_result(endless_crowns, cars_destroyed, elapsed_time, reason, won, is_draw)
		var endless_timer: SceneTreeTimer = get_tree().create_timer(1.2)
		endless_timer.timeout.connect(func():
			SceneTransitions.change_to("res://scenes/ui/Result.tscn")
		)
		return
	is_game_over = true
	
	var crowns: int = player_car.crowns_collected if is_instance_valid(player_car) else 0
	GameState.record_campaign_result(level_index, won, crowns, cars_destroyed, car_goal, maxf(0.0, time_remaining), total_time, reason)
		
	# Brief delay before transitioning to result screen
	var timer: SceneTreeTimer = get_tree().create_timer(1.2)
	timer.timeout.connect(func():
		SceneTransitions.change_to("res://scenes/ui/Result.tscn")
	)

func _on_pause_requested() -> void:
	var pause_menu: Node = pause_menu_scene.instantiate()
	add_child(pause_menu)
