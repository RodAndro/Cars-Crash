extends Node2D

const POOL_SIZE: int = 5
const EXPLOSION_SCENE: PackedScene = preload("res://scenes/effects/Explosion.tscn")

var explosion_pool: Array[Node2D] = []
var next_index: int = 0

func _ready() -> void:
	var shared_glow: Texture2D = _make_radial_texture(48)
	for pool_index in range(POOL_SIZE):
		var effect: Node2D = EXPLOSION_SCENE.instantiate() as Node2D
		effect.name = "ExplosionEffect" + str(pool_index)
		effect.set("glow_texture", shared_glow)
		add_child(effect)
		effect.visible = false
		explosion_pool.append(effect)

func play_explosion(world_position: Vector2) -> void:
	for pool_offset in range(explosion_pool.size()):
		var pool_index: int = (next_index + pool_offset) % explosion_pool.size()
		var effect: Node2D = explosion_pool[pool_index]
		if not bool(effect.get("is_playing")):
			next_index = (pool_index + 1) % explosion_pool.size()
			effect.call("play_at", world_position)
			return
	var recycled_effect: Node2D = explosion_pool[next_index]
	recycled_effect.call("stop_effect")
	recycled_effect.call("play_at", world_position)
	next_index = (next_index + 1) % explosion_pool.size()

func _make_radial_texture(size: int) -> Texture2D:
	var image: Image = Image.create(size, size, false, Image.FORMAT_RGBA8)
	var center: Vector2 = Vector2.ONE * (float(size) - 1.0) * 0.5
	for y in range(size):
		for x in range(size):
			var radius: float = Vector2(float(x), float(y)).distance_to(center) / (float(size) * 0.5)
			var alpha: float = pow(maxf(0.0, 1.0 - radius), 2.0)
			image.set_pixel(x, y, Color(1.0, 1.0, 1.0, alpha))
	return ImageTexture.create_from_image(image)