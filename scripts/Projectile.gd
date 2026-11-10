extends Area2D
class_name Projectile

## Crown Rush: Arena Showdown - Projectile Script
## Moves forward, damages enemy vehicles on contact, and despawns upon obstacle collision.

@export var speed: float = 850.0
@export var damage: float = 25.0
@export var lifetime: float = 1.8

var shooter: Node = null
var shooter_peer_id: int = 0
var online_match: bool = false
var current_lifetime: float = 0.0

func _ready() -> void:
	body_entered.connect(_on_body_entered)
	area_entered.connect(_on_area_entered)

func _physics_process(delta: float) -> void:
	current_lifetime += delta
	if current_lifetime >= lifetime:
		if online_match:
			if multiplayer.is_server():
				_despawn_online_projectile()
		else:
			queue_free()
		return
		
	# Move forward in local rotated direction
	var forward: Vector2 = Vector2.RIGHT.rotated(rotation)
	position += forward * speed * delta

func _on_body_entered(body: Node2D) -> void:
	if online_match and not multiplayer.is_server():
		return
	# Ignore shooter
	if body == shooter:
		return
		
	if body is VehicleController:
		var target_vehicle: VehicleController = body as VehicleController
		if online_match:
			var arena: OnlineArena = get_tree().current_scene as OnlineArena
			if arena and target_vehicle is PlayerCar:
				arena.handle_online_projectile_hit(shooter_peer_id, target_vehicle as PlayerCar, damage)
			_despawn_online_projectile()
		else:
			target_vehicle.take_damage(damage, shooter)
			queue_free()
	elif body is TileMap or body is StaticBody2D:
		# Hit arena wall or obstacle
		if online_match:
			_despawn_online_projectile()
		else:
			queue_free()

func _despawn_online_projectile() -> void:
	if not is_queued_for_deletion():
		rpc("rpc_despawn_online_projectile")

@rpc("authority", "call_local", "reliable")
func rpc_despawn_online_projectile() -> void:
	queue_free()

func _on_area_entered(area: Area2D) -> void:
	if online_match:
		return
	if area == self or (shooter != null and area == shooter):
		return
	# Ignore other projectiles or crown pickups
	if area is Projectile:
		return
