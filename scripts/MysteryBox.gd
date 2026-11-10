extends Area2D
class_name MysteryBox

## Crown Rush: Arena Showdown - Mystery Box Power-Up
## Grants a random power-up or health refill to colliding vehicles.

enum RewardType { NITRO = 1, SHIELD = 2, RAPID_FIRE = 3, HEALTH = 4 }

@export var respawn_cooldown: float = 12.0
@export var powerup_duration: float = 8.0
@export var health_restore: float = 35.0

var is_available: bool = true
var time_passed: float = 0.0
var sprite_base_scale: Vector2 = Vector2.ONE
var network_id: int = 0

@onready var sprite: Sprite2D = $Sprite2D
@onready var collision_shape: CollisionShape2D = $CollisionShape2D

func _ready() -> void:
	body_entered.connect(_on_body_entered)
	add_to_group("mystery_boxes")
	sprite_base_scale = sprite.scale

func _process(delta: float) -> void:
	if not is_available:
		return
	time_passed += delta * 3.0
	# Pulsing scale and floating bob
	sprite.scale = sprite_base_scale * (1.0 + sin(time_passed) * 0.035)

func _on_body_entered(body: Node2D) -> void:
	if not is_available:
		return
		
	if body is VehicleController:
		var car: VehicleController = body as VehicleController
		if car.is_destroyed:
			return
		if GameState.is_online_match:
			var arena: OnlineArena = get_tree().current_scene as OnlineArena
			if arena and car == arena.local_car:
				arena.request_online_mystery_box(network_id)
			return
		_grant_random_reward(car)

func _grant_random_reward(car: VehicleController) -> void:
	is_available = false
	visible = false
	collision_shape.set_deferred("disabled", true)
	var chosen: int = randi_range(RewardType.NITRO, RewardType.HEALTH)
	if chosen == RewardType.HEALTH:
		car.heal(health_restore)
	else:
		car.apply_powerup(chosen, powerup_duration)
	
	# Schedule respawn
	var timer: SceneTreeTimer = get_tree().create_timer(respawn_cooldown)
	timer.timeout.connect(_respawn_box)

func consume_online() -> void:
	is_available = false
	visible = false
	collision_shape.set_deferred("disabled", true)

func respawn_online() -> void:
	_respawn_box()

func _respawn_box() -> void:
	is_available = true
	visible = true
	collision_shape.set_deferred("disabled", false)
	sprite.scale = Vector2.ZERO
	var tween: Tween = create_tween()
	tween.tween_property(sprite, "scale", sprite_base_scale, 0.25).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
