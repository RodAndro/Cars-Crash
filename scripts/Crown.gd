extends Area2D
class_name Crown

## Crown Rush: Arena Showdown - Crown Pickup Script
## Scattered around arena; collected by players and AI cars to increase crown count and bounty.

@export var crown_value: int = 1
@export var float_speed: float = 3.5
@export var float_amplitude: float = 4.0

var base_y: float = 0.0
var time_passed: float = 0.0
var scatter_velocity: Vector2 = Vector2.ZERO
var friction: float = 500.0
var is_collected: bool = false

@onready var sprite: Sprite2D = $Sprite2D

func _ready() -> void:
	body_entered.connect(_on_body_entered)
	base_y = sprite.position.y
	time_passed = randf() * TAU

func _process(delta: float) -> void:
	time_passed += delta * float_speed
	sprite.position.y = base_y + sin(time_passed) * float_amplitude
	
	# Handle scatter physics when dropped on car destruction
	if scatter_velocity.length_squared() > 10.0:
		position += scatter_velocity * delta
		scatter_velocity = scatter_velocity.move_toward(Vector2.ZERO, friction * delta)

func pop_scatter(vel: Vector2) -> void:
	scatter_velocity = vel

func _on_body_entered(body: Node2D) -> void:
	if not is_collected and body is VehicleController:
		var car: VehicleController = body as VehicleController
		if not car.is_destroyed:
			is_collected = true
			set_deferred("monitoring", false)
			set_deferred("monitorable", false)
			car.collect_crown(crown_value)
			
			# Mini collect pop effect
			var tween: Tween = create_tween()
			tween.tween_property(self, "scale", Vector2(1.4, 1.4), 0.08)
			tween.tween_property(self, "modulate:a", 0.0, 0.08)
			tween.tween_callback(queue_free)
