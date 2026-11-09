extends CharacterBody2D
class_name VehicleController

## Crown Rush: Arena Showdown - Vehicle Controller Base Class
## Implements responsive top-down arcade vehicle dynamics, combat stats,
## crown accumulation, visual scaling, power-ups, and crown dropping on destruction.

enum PowerUpType { NONE, NITRO, SHIELD, RAPID_FIRE }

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
@export var explosion_scene: PackedScene = preload("res://scenes/effects/Explosion.tscn")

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
signal vehicle_destroyed(vehicle: Node)
signal fired_projectile(pos: Vector2, rot: float)

func _ready() -> void:
	current_health = max_health
	if shield_sprite:
		shield_sprite.visible = false
	if nitro_flame:
		nitro_flame.visible = false

func _physics_process(delta: float) -> void:
	if is_destroyed:
		return
		
	_process_powerups(delta)
	_process_driving(delta)
	_process_weapons(delta)
	_process_visual_scaling(delta)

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
	
	# Trigger explosion effect
	if explosion_scene != null:
		var exp_node: Node2D = explosion_scene.instantiate() as Node2D
		exp_node.global_position = global_position
		get_tree().current_scene.add_child(exp_node)
		
	AudioManager.play_explosion()
	
	# Drop collected crowns into arena
	_drop_crowns_on_death()
	
	emit_signal("vehicle_destroyed", self)

## Drops crowns around destruction location for rivals to steal
func _drop_crowns_on_death() -> void:
	if crown_scene == null:
		return
		
	# Always drop at least 2 crowns if destroyed, plus up to 8 collected crowns
	var drop_count: int = clampi(crowns_collected + 2, 2, 10)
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
	current_visual_scale = lerpf(current_visual_scale, target_scale, 4.0 * delta)
	if sprite:
		sprite.scale = Vector2.ONE * current_visual_scale
	if collision_shape:
		collision_shape.scale = Vector2.ONE * current_visual_scale
	if shield_sprite:
		shield_sprite.scale = Vector2.ONE * (current_visual_scale * 1.05)

## Heals the vehicle
func heal(amount: float) -> void:
	current_health = minf(max_health, current_health + amount)
	emit_signal("health_changed", current_health, max_health)
