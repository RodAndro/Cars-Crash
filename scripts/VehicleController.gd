extends CharacterBody2D
class_name VehicleController

## Crown Rush: Arena Showdown - Vehicle Controller Base Class
## Implements responsive top-down arcade vehicle dynamics, combat stats,
## crown accumulation, visual scaling, power-ups, and crown dropping on destruction.

enum PowerUpType { NONE, NITRO, SHIELD, RAPID_FIRE }

const MAX_SKID_POINTS: int = 48
const SKID_SAMPLE_INTERVAL: float = 0.045
const MAX_CROWNS_IN_ARENA: int = 18

# Physics & Handling Parameters
@export var base_max_speed: float = 380.0
@export var base_acceleration: float = 750.0
@export var base_friction: float = 480.0
@export var base_reverse_speed: float = 190.0
@export var steer_speed: float = 3.6
@export var drift_grip: float = 0.88 # 1.0 = instant grip, <1.0 = arcade drift

# Combat Attributes
@export var max_health: float = 100.0
@export var base_fire_cooldown: float = 0.42
@export var projectile_scene: PackedScene = preload("res://scenes/actors/Projectile.tscn")
@export var crown_scene: PackedScene = preload("res://scenes/actors/Crown.tscn")

# Runtime State
var current_health: float = 100.0
var crowns_collected: int = 0
var fire_timer: float = 0.0
var is_destroyed: bool = false
var is_invulnerable: bool = false
var is_boosting: bool = false
var boost_fuel: float = 100.0
var max_boost_fuel: float = 100.0

# Power-Up State
var active_powerup: int = PowerUpType.NONE
var powerup_remaining_time: float = 0.0
var powerup_total_duration: float = 8.0

# Visual Scale Parameters (Bounty Growth)
const MIN_SCALE: float = 1.0
const MAX_SCALE: float = 1.45
const SCALE_PER_CROWN: float = 0.035
var current_visual_scale: float = 1.0
var applied_visual_scale: float = -1.0
var sprite_base_scale: Vector2 = Vector2.ONE
var tire_trail_layer: Node2D = null
var left_skid_line: Line2D = null
var right_skid_line: Line2D = null
var left_tire_smoke: CPUParticles2D = null
var right_tire_smoke: CPUParticles2D = null
var tire_smoke_texture: Texture2D = null
var skid_sample_timer: float = 0.0
var drift_idle_time: float = 0.0
var was_drifting: bool = false

# Driving Inputs (populated by PlayerCar or EnemyAI)
var input_steer: float = 0.0       # -1.0 (left) to 1.0 (right)
var input_throttle: float = 0.0    # 1.0 (forward), -1.0 (reverse)
var input_fire: bool = false
var input_boost: bool = false

# Internal references
@onready var sprite: Sprite2D = $Sprite2D
@onready var collision_shape: CollisionShape2D = $CollisionShape2D
@onready var muzzle: Marker2D = $Muzzle
@onready var shield_sprite: Sprite2D = get_node_or_null("ShieldSprite")
@onready var nitro_flame: Sprite2D = get_node_or_null("NitroFlame")

# Signals
signal health_changed(new_health: float, max_health: float)
signal crowns_changed(new_count: int, bounty: int)
signal powerup_activated(powerup_type: int, duration: float)
signal powerup_expired()
signal vehicle_destroyed(vehicle: Node, killer: Node)
signal fired_projectile(pos: Vector2, rot: float)

func create_vehicle_name_label(label_text: String, label_color: Color) -> Label:
	var label: Label = Label.new()
	label.text = label_text
	label.size = Vector2(120, 20)
	label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
	label.add_theme_font_size_override("font_size", 13)
	label.add_theme_color_override("font_color", label_color)
	label.top_level = false
	label.z_index = 10
	add_child(label)
	update_vehicle_name_label(label)
	return label

func update_vehicle_name_label(label: Label) -> void:
	if not is_instance_valid(label) or not sprite or not sprite.texture:
		return
	var half_height: float = sprite.texture.get_height() * sprite.scale.y * 0.5
	var world_position: Vector2 = global_position + Vector2(-label.size.x * 0.5, -half_height - label.size.y - 6.0)
	label.position = to_local(world_position)
	label.rotation = -rotation

func _ready() -> void:
	current_health = max_health
	if sprite:
		sprite_base_scale = sprite.scale
	_setup_drift_visuals()
	if shield_sprite:
		shield_sprite.visible = false
	if nitro_flame:
		nitro_flame.visible = false

func _physics_process(delta: float) -> void:
	if is_destroyed:
		_set_tire_smoke_emitting(false)
		_clear_skid_trails()
		return
		
	_process_powerups(delta)
	_process_driving(delta)
	_process_weapons(delta)
	_process_visual_scaling(delta)
	_update_drift_visuals(delta)

func _setup_drift_visuals() -> void:
	tire_trail_layer = get_tree().current_scene.get_node_or_null("TireTrailLayer") as Node2D
	if not tire_trail_layer:
		return
	left_skid_line = _create_skid_line("LeftSkid")
	right_skid_line = _create_skid_line("RightSkid")
	tire_smoke_texture = _create_tire_smoke_texture()
	left_tire_smoke = _create_tire_smoke("LeftTireSmoke", -19.0)
	right_tire_smoke = _create_tire_smoke("RightTireSmoke", 19.0)

func _create_skid_line(line_name: String) -> Line2D:
	var line: Line2D = Line2D.new()
	line.name = name + line_name
	line.width = 2.4
	line.default_color = Color(0.035, 0.04, 0.045, 0.34)
	line.antialiased = true
	line.begin_cap_mode = Line2D.LINE_CAP_ROUND
	line.end_cap_mode = Line2D.LINE_CAP_ROUND
	tire_trail_layer.add_child(line)
	return line

func _create_tire_smoke(emitter_name: String, y_offset: float) -> CPUParticles2D:
	var emitter: CPUParticles2D = CPUParticles2D.new()
	emitter.name = name + emitter_name
	emitter.amount = 5
	emitter.lifetime = 0.42
	emitter.emitting = false
	emitter.local_coords = false
	emitter.texture = tire_smoke_texture
	emitter.emission_shape = CPUParticles2D.EMISSION_SHAPE_SPHERE
	emitter.emission_sphere_radius = 2.0
	emitter.direction = Vector2(-1.0, 0.0)
	emitter.spread = 48.0
	emitter.initial_velocity_min = 8.0
	emitter.initial_velocity_max = 20.0
	emitter.gravity = Vector2(0.0, -4.0)
	emitter.scale_amount_min = 0.16
	emitter.scale_amount_max = 0.3
	emitter.color = Color(1.0, 1.0, 1.0, 0.66)
	emitter.position = Vector2(-27.0, y_offset)
	add_child(emitter)
	return emitter

func _create_tire_smoke_texture() -> Texture2D:
	const texture_size: int = 32
	var image: Image = Image.create(texture_size, texture_size, false, Image.FORMAT_RGBA8)
	var center: Vector2 = Vector2.ONE * (float(texture_size) - 1.0) * 0.5
	for y in range(texture_size):
		for x in range(texture_size):
			var radius: float = Vector2(float(x), float(y)).distance_to(center) / (float(texture_size) * 0.5)
			var alpha: float = pow(maxf(0.0, 1.0 - radius), 1.8) * 0.42
			image.set_pixel(x, y, Color(0.76, 0.82, 0.88, alpha))
	return ImageTexture.create_from_image(image)

func _update_drift_visuals(delta: float) -> void:
	if not tire_trail_layer or not left_skid_line or not right_skid_line:
		return
	var forward_speed: float = absf(velocity.dot(transform.x))
	var lateral_speed: float = absf(velocity.dot(transform.y))
	var is_drifting: bool = forward_speed > 105.0 and lateral_speed > 20.0 and lateral_speed / forward_speed > 0.12
	_set_tire_smoke_emitting(is_drifting)
	skid_sample_timer = maxf(0.0, skid_sample_timer - delta)
	if is_drifting:
		if not was_drifting and drift_idle_time > 0.2:
			left_skid_line.clear_points()
			right_skid_line.clear_points()
		drift_idle_time = 0.0
		if skid_sample_timer <= 0.0:
			_append_skid_point(left_skid_line, to_global(Vector2(-27.0, -19.0)))
			_append_skid_point(right_skid_line, to_global(Vector2(-27.0, 19.0)))
			skid_sample_timer = SKID_SAMPLE_INTERVAL
		left_skid_line.modulate.a = 1.0
		right_skid_line.modulate.a = 1.0
	else:
		drift_idle_time += delta
		var trail_alpha: float = clampf(1.0 - drift_idle_time / 1.8, 0.0, 1.0)
		left_skid_line.modulate.a = trail_alpha
		right_skid_line.modulate.a = trail_alpha
		if trail_alpha <= 0.0:
			left_skid_line.clear_points()
			right_skid_line.clear_points()
	was_drifting = is_drifting

func _append_skid_point(line: Line2D, world_position: Vector2) -> void:
	var point: Vector2 = tire_trail_layer.to_local(world_position)
	var point_count: int = line.get_point_count()
	if point_count > 0 and line.get_point_position(point_count - 1).distance_squared_to(point) < 9.0:
		return
	line.add_point(point)
	if line.get_point_count() > MAX_SKID_POINTS:
		line.remove_point(0)

func _set_tire_smoke_emitting(should_emit: bool) -> void:
	if left_tire_smoke:
		left_tire_smoke.emitting = should_emit
	if right_tire_smoke:
		right_tire_smoke.emitting = should_emit

func _clear_skid_trails() -> void:
	if left_skid_line:
		left_skid_line.clear_points()
	if right_skid_line:
		right_skid_line.clear_points()

## Handles vehicle steering, throttle, arcade drift, and collision
func _process_driving(delta: float) -> void:
	# Calculate dynamic max speed and acceleration based on boosts
	var current_max_speed: float = base_max_speed
	var current_accel: float = base_acceleration
	
	# Nitro Power-up / Manual Boost
	var boost_active: bool = (active_powerup == PowerUpType.NITRO) or (input_boost and boost_fuel > 5.0)
	if boost_active:
		current_max_speed *= 1.55
		current_accel *= 1.8
		if nitro_flame:
			nitro_flame.visible = true
		if input_boost and active_powerup != PowerUpType.NITRO:
			boost_fuel = maxf(0.0, boost_fuel - 35.0 * delta)
	else:
		if nitro_flame:
			nitro_flame.visible = false
		boost_fuel = minf(max_boost_fuel, boost_fuel + 15.0 * delta)
		
	# Steering (only turns effectively when in motion)
	var forward_motion: float = velocity.dot(transform.x)
	var speed_ratio: float = clampf(absf(forward_motion) / (base_max_speed * 0.5), 0.1, 1.0)
	var turn_direction: float = input_steer
	if forward_motion < -10.0:
		turn_direction = -turn_direction # Natural reverse steering
	rotation += turn_direction * steer_speed * speed_ratio * delta
	
	# Target Forward Velocity
	var target_speed: float = 0.0
	if input_throttle > 0.05:
		target_speed = input_throttle * current_max_speed
	elif input_throttle < -0.05:
		target_speed = input_throttle * base_reverse_speed
		
	var forward_dir: Vector2 = Vector2.RIGHT.rotated(rotation)
	var right_dir: Vector2 = Vector2.DOWN.rotated(rotation)
	
	# Decompose velocity into forward and lateral components
	var current_forward_speed: float = velocity.dot(forward_dir)
	var current_lateral_speed: float = velocity.dot(right_dir)
	
	# Accelerate / Decelerate along forward axis
	if absf(target_speed) > 0.01:
		current_forward_speed = move_toward(current_forward_speed, target_speed, current_accel * delta)
	else:
		current_forward_speed = move_toward(current_forward_speed, 0.0, base_friction * delta)
		
	# Apply arcade lateral drift grip
	current_lateral_speed = move_toward(current_lateral_speed, 0.0, current_accel * drift_grip * delta)
	
	# Recombine and execute physics motion
	velocity = forward_dir * current_forward_speed + right_dir * current_lateral_speed
	move_and_slide()

## Handles weapon firing and cooldowns
func _process_weapons(delta: float) -> void:
	if fire_timer > 0.0:
		fire_timer -= delta
		
	var cooldown: float = base_fire_cooldown
	if active_powerup == PowerUpType.RAPID_FIRE:
		cooldown *= 0.40 # 2.5x firing speed
		
	if input_fire and fire_timer <= 0.0:
		fire_timer = cooldown
		shoot()

## Fires a projectile from muzzle
func shoot() -> void:
	if projectile_scene == null or muzzle == null:
		return
	if GameState.is_online_match:
		var online_arena: OnlineArena = get_tree().current_scene as OnlineArena
		if online_arena:
			online_arena.request_online_projectile(multiplayer.get_unique_id())
			emit_signal("fired_projectile", muzzle.global_position, rotation)
			if is_in_group("player"):
				AudioManager.play_shoot()
			return
		
	var proj: Projectile = projectile_scene.instantiate() as Projectile
	if proj == null:
		return
		
	proj.global_position = muzzle.global_position
	proj.rotation = rotation
	proj.shooter = self
	
	# Add to level tree
	var arena: Node = get_tree().current_scene
	arena.add_child(proj)
	
	emit_signal("fired_projectile", muzzle.global_position, rotation)
	if is_in_group("player"):
		AudioManager.play_shoot()

## Takes damage from projectiles or hazards
func take_damage(amount: float, source: Node = null) -> void:
	if is_destroyed or is_invulnerable:
		return
		
	# Shield power-up blocks damage
	if active_powerup == PowerUpType.SHIELD:
		AudioManager.play_hit()
		return
		
	current_health = maxf(0.0, current_health - amount)
	emit_signal("health_changed", current_health, max_health)
	
	# Visual hurt flash
	if sprite:
		var tween: Tween = create_tween()
		tween.tween_property(sprite, "modulate", Color(2.5, 0.4, 0.4, 1.0), 0.06)
		tween.tween_property(sprite, "modulate", Color.WHITE, 0.12)
		
	AudioManager.play_hit()
	
	if current_health <= 0.0:
		destroy_vehicle(source)

## Called when vehicle health reaches 0
func destroy_vehicle(_killer: Node = null) -> void:
	if is_destroyed:
		return
	is_destroyed = true
	
	EffectPool.play_explosion(global_position)
		
	AudioManager.play_explosion()
	
	# Drop collected crowns into arena
	_drop_crowns_on_death()
	
	emit_signal("vehicle_destroyed", self, _killer)

## Drops crowns around destruction location for rivals to steal
func _drop_crowns_on_death() -> void:
	if crown_scene == null:
		return
		
	# Bound world pickups so repeated deaths cannot grow per-frame crown processing indefinitely.
	var current_crown_count: int = get_tree().get_nodes_in_group("crowns").size()
	var remaining_capacity: int = maxi(0, MAX_CROWNS_IN_ARENA - current_crown_count)
	var drop_count: int = mini(clampi(crowns_collected + 2, 2, 10), remaining_capacity)
	crowns_collected = 0
	emit_signal("crowns_changed", crowns_collected, get_bounty())
	
	var arena: Node = get_tree().current_scene
	for i in range(drop_count):
		var c: Crown = crown_scene.instantiate() as Crown
		if c:
			var offset: Vector2 = Vector2.RIGHT.rotated(randf() * TAU) * randf_range(30.0, 95.0)
			c.global_position = global_position + offset
			arena.add_child(c)
			# Small scatter pop animation
			c.pop_scatter(offset.normalized() * randf_range(120.0, 240.0))

## Collects a crown from the arena
func collect_crown(crown_value: int = 1) -> void:
	if is_destroyed:
		return
	crowns_collected += crown_value
	emit_signal("crowns_changed", crowns_collected, get_bounty())
	
	if is_in_group("player"):
		AudioManager.play_collect()

## Returns current bounty score based on collected crowns
func get_bounty() -> int:
	return crowns_collected * 100

## Activates a temporary power-up
func apply_powerup(type: int, duration: float = 8.0) -> void:
	active_powerup = type
	powerup_remaining_time = duration
	powerup_total_duration = duration
	
	if shield_sprite:
		shield_sprite.visible = (type == PowerUpType.SHIELD)
	if nitro_flame:
		nitro_flame.visible = (type == PowerUpType.NITRO)
		
	emit_signal("powerup_activated", type, duration)
	if is_in_group("player"):
		AudioManager.play_powerup()

## Ticks down power-up timer
func _process_powerups(delta: float) -> void:
	if active_powerup == PowerUpType.NONE:
		return
		
	powerup_remaining_time -= delta
	if powerup_remaining_time <= 0.0:
		active_powerup = PowerUpType.NONE
		powerup_remaining_time = 0.0
		if shield_sprite:
			shield_sprite.visible = false
		if nitro_flame:
			nitro_flame.visible = false
		emit_signal("powerup_expired")

## Smoothly updates vehicle scale according to crown accumulation
func _process_visual_scaling(delta: float) -> void:
	var target_scale: float = clampf(MIN_SCALE + float(crowns_collected) * SCALE_PER_CROWN, MIN_SCALE, MAX_SCALE)
	if is_equal_approx(current_visual_scale, target_scale):
		if is_equal_approx(applied_visual_scale, target_scale):
			return
		current_visual_scale = target_scale
	else:
		current_visual_scale = lerpf(current_visual_scale, target_scale, 4.0 * delta)
		if is_equal_approx(current_visual_scale, target_scale):
			current_visual_scale = target_scale
	if sprite:
		sprite.scale = sprite_base_scale * current_visual_scale
	if collision_shape:
		collision_shape.scale = Vector2.ONE * current_visual_scale
	if shield_sprite:
		shield_sprite.scale = Vector2.ONE * (current_visual_scale * 1.05)
	applied_visual_scale = current_visual_scale

## Heals the vehicle
func heal(amount: float) -> void:
	current_health = minf(max_health, current_health + amount)
	emit_signal("health_changed", current_health, max_health)
