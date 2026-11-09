extends Area2D
class_name HazardLaser

## Crown Rush: Arena Showdown - Environmental Hazard Script
## Can rotate or oscillate back and forth, inflicting damage to vehicles on contact.

@export var damage_per_sec: float = 40.0
@export var rotate_speed: float = 0.0 # Radians/sec (0 for non-rotating)
@export var oscillate_speed: float = 0.0 # Cycles/sec
@export var oscillate_distance: float = 0.0 # Pixels
@export var oscillate_axis: Vector2 = Vector2.UP

var initial_position: Vector2 = Vector2.ZERO
var time_passed: float = 0.0

func _ready() -> void:
	initial_position = position
	body_entered.connect(_on_body_entered)

func _physics_process(delta: float) -> void:
	time_passed += delta
	
	if rotate_speed != 0.0:
		rotation += rotate_speed * delta
		
	if oscillate_speed != 0.0:
		position = initial_position + oscillate_axis * sin(time_passed * oscillate_speed * TAU) * oscillate_distance
		
	# Continuous damage to overlapping vehicles
	for body in get_overlapping_bodies():
		if body is VehicleController:
			var car: VehicleController = body as VehicleController
			car.take_damage(damage_per_sec * delta, self)

func _on_body_entered(body: Node2D) -> void:
	if body is VehicleController:
		var car: VehicleController = body as VehicleController
		car.take_damage(20.0, self)
