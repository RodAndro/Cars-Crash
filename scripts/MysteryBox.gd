extends Area2D
class_name MysteryBox

## Crown Rush: Arena Showdown - Mystery Box Power-Up
## Grants temporary Nitro Boost, Shield, or Rapid Fire to colliding vehicles.

@export var respawn_cooldown: float = 12.0
@export var powerup_duration: float = 8.0

var is_available: bool = true
var time_passed: float = 0.0

@onready var sprite: Sprite2D = $Sprite2D
@onready var collision_shape: CollisionShape2D = $CollisionShape2D

func _ready() -> void:
	body_entered.connect(_on_body_entered)
	add_to_group("mystery_boxes")

func _process(delta: float) -> void:
	if not is_available:
		return
	time_passed += delta * 3.0
	# Pulsing scale and floating bob
	sprite.scale = Vector2.ONE * (1.0 + sin(time_passed) * 0.08)

func _on_body_entered(body: Node2D) -> void:
	if not is_available:
		return
		
	if body is VehicleController:
		var car: VehicleController = body as VehicleController
		if not car.is_destroyed:
			_grant_powerup(car)

func _grant_powerup(car: VehicleController) -> void:
	is_available = false
	visible = false
	collision_shape.set_deferred("disabled", true)
	
	# Random roll from the 3 powerups (1=Nitro, 2=Shield, 3=Rapid Fire)
	var possible_powerups: Array[int] = [
		VehicleController.PowerUpType.NITRO,
		VehicleController.PowerUpType.SHIELD,
		VehicleController.PowerUpType.RAPID_FIRE
	]
	var chosen: int = possible_powerups[randi() % possible_powerups.size()]
	car.apply_powerup(chosen, powerup_duration)
	
	# Schedule respawn
	var timer: SceneTreeTimer = get_tree().create_timer(respawn_cooldown)
	timer.timeout.connect(_respawn_box)

func _respawn_box() -> void:
	is_available = true
	visible = true
	collision_shape.set_deferred("disabled", false)
	sprite.scale = Vector2.ZERO
	var tween: Tween = create_tween()
	tween.tween_property(sprite, "scale", Vector2.ONE, 0.25).set_trans(Tween.TRANS_BACK).set_ease(Tween.EASE_OUT)
