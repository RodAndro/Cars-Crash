extends VehicleController
class_name EnemyAI

## Crown Rush: Arena Showdown - Enemy AI Controller
## Implements top-down steering behavior: crowns hunting, combat engagement,
## wall avoidance, obstacle navigation, and dynamic respawning.

enum AIState { WANDER, HUNT_CROWN, ATTACK_PLAYER, EVADE }

@export var aggression: float = 0.5 # 0.0 (passive crown collector) to 1.0 (deadly combatant)
@export var detection_radius: float = 800.0
@export var attack_range: float = 450.0
@export var respawn_time: float = 3.2

var current_state: AIState = AIState.WANDER
var target_position: Vector2 = Vector2.ZERO
var target_node: Node2D = null
var cached_nearest_crown: Crown = null
var crown_scan_timer: float = 0.0
var wander_timer: float = 0.0
var stuck_timer: float = 0.0
var last_position: Vector2 = Vector2.ZERO
var respawn_position: Vector2 = Vector2.ZERO
var bot_name_label: Label = null

const BOT_NAMES: Array[String] = ["Rival Bot", "Viper", "Crusher", "Dusty", "Phantom"]

func _ready() -> void:
	super._ready()
	add_to_group("enemies")
	respawn_position = global_position
	last_position = global_position
	_pick_new_wander_target()
	
	bot_name_label = create_vehicle_name_label(BOT_NAMES[randi() % BOT_NAMES.size()], Color(1.0, 0.45, 0.45, 1.0))

func _physics_process(delta: float) -> void:
	if is_instance_valid(bot_name_label):
		update_vehicle_name_label(bot_name_label)
		
	if is_destroyed:
		input_throttle = 0.0
		input_steer = 0.0
		input_fire = false
		input_boost = false
		return
		
	_evaluate_ai_state(delta)
	_execute_ai_steering(delta)
	_check_stuck(delta)
	
	super._physics_process(delta)
	if is_instance_valid(bot_name_label):
		update_vehicle_name_label(bot_name_label)

## Evaluates the environment and chooses target (Crowns vs Player)
func _evaluate_ai_state(delta: float) -> void:
	wander_timer -= delta
	crown_scan_timer -= delta
	if crown_scan_timer <= 0.0:
		cached_nearest_crown = _find_nearest_crown()
		crown_scan_timer = 0.25
	
	var player: Node2D = get_tree().get_first_node_in_group("player") as Node2D
	var dist_to_player: float = INF
	var player_available: bool = is_instance_valid(player) and not (player is VehicleController and player.is_destroyed)
	if player_available:
		dist_to_player = global_position.distance_to(player.global_position)
		
	# Find nearest crown
	var nearest_crown: Crown = cached_nearest_crown if is_instance_valid(cached_nearest_crown) else null
	var dist_to_crown: float = INF
	if is_instance_valid(nearest_crown):
		dist_to_crown = global_position.distance_to(nearest_crown.global_position)
		
	# Higher aggression makes rivals commit to the player from farther away.
	var player_engage_range: float = lerpf(attack_range, detection_radius, clampf(aggression, 0.0, 1.0))
	if player_available and dist_to_player <= player_engage_range:
		current_state = AIState.ATTACK_PLAYER
		target_position = player.global_position
		target_node = player
	elif is_instance_valid(nearest_crown) and dist_to_crown < detection_radius:
		current_state = AIState.HUNT_CROWN
		target_position = nearest_crown.global_position
		target_node = nearest_crown
	else:
		if wander_timer <= 0.0:
			_pick_new_wander_target()
		current_state = AIState.WANDER

## Computes steering and throttle toward target position
func _execute_ai_steering(_delta: float) -> void:
	var to_target: Vector2 = target_position - global_position
	var target_angle: float = to_target.angle()
	var angle_diff: float = wrapf(target_angle - rotation, -PI, PI)
	
	# Steer toward target
	input_steer = clampf(angle_diff * 2.2, -1.0, 1.0)
	
	# Throttle management
	var facing_target: bool = cos(angle_diff) > 0.2
	if facing_target:
		input_throttle = 0.95
	else:
		# Slow down while turning sharp corners
		input_throttle = 0.45
		
	# Combat engagement: fire if facing player within shooting cone
	if current_state == AIState.ATTACK_PLAYER and is_instance_valid(target_node):
		var distance: float = global_position.distance_to(target_position)
		var aim_tolerance: float = 0.35 # ~20 degrees
		if absf(angle_diff) < aim_tolerance and distance < attack_range:
			input_fire = true
			if distance > 200.0 and randf() < 0.2:
				input_boost = true
			else:
				input_boost = false
		else:
			input_fire = false
			input_boost = false
	else:
		input_fire = false
		input_boost = false

## Unsticks vehicle if bumping against walls
func _check_stuck(delta: float) -> void:
	if global_position.distance_to(last_position) < 8.0:
		stuck_timer += delta
		if stuck_timer > 1.2:
			# Reverse out and steer away
			input_throttle = -0.9
			input_steer = 1.0
			if stuck_timer > 2.0:
				_pick_new_wander_target()
				stuck_timer = 0.0
	else:
		stuck_timer = 0.0
	last_position = global_position

func _find_nearest_crown() -> Crown:
	var crowns: Array = get_tree().get_nodes_in_group("crowns")
	var nearest: Crown = null
	var min_dist: float = INF
	for c in crowns:
		if is_instance_valid(c) and c is Crown:
			var d: float = global_position.distance_squared_to(c.global_position)
			if d < min_dist:
				min_dist = d
				nearest = c
	return nearest

func _pick_new_wander_target() -> void:
	wander_timer = randf_range(3.0, 6.0)
	# Random position within general arena radius
	var offset: Vector2 = Vector2.RIGHT.rotated(randf() * TAU) * randf_range(150.0, 600.0)
	target_position = global_position + offset

## Overrides destroy_vehicle to schedule respawn in arena
func destroy_vehicle(killer: Node = null) -> void:
	super.destroy_vehicle(killer)
	visible = false
	collision_shape.set_deferred("disabled", true)
	
	# Schedule respawn timer
	var timer: SceneTreeTimer = get_tree().create_timer(respawn_time)
	timer.timeout.connect(_respawn)

func _respawn() -> void:
	global_position = respawn_position + Vector2(randf_range(-60.0, 60.0), randf_range(-60.0, 60.0))
	current_health = max_health
	crowns_collected = 0
	is_destroyed = false
	active_powerup = PowerUpType.NONE
	visible = true
	collision_shape.set_deferred("disabled", false)
	_pick_new_wander_target()
	emit_signal("health_changed", current_health, max_health)
	emit_signal("crowns_changed", crowns_collected, 0)
