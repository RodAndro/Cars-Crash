extends Node2D

const EFFECT_DURATION: float = 1.1

var glow_texture: Texture2D
var is_playing: bool = false
var remaining_time: float = 0.0
var flash: Sprite2D
var shock_ring: Line2D
var fire_particles: CPUParticles2D
var smoke_particles: CPUParticles2D
var spark_particles: CPUParticles2D
var visual_tween: Tween

func _ready() -> void:
	z_index = 8
	visible = false
	_create_visuals()

func _create_visuals() -> void:
	flash = Sprite2D.new()
	flash.texture = glow_texture
	flash.scale = Vector2(0.35, 0.35)
	flash.modulate = Color(1.0, 0.66, 0.2, 0.92)
	add_child(flash)

	shock_ring = Line2D.new()
	shock_ring.width = 5.0
	shock_ring.default_color = Color(1.0, 0.77, 0.34, 0.86)
	shock_ring.antialiased = true
	for point_index in range(25):
		var angle: float = TAU * float(point_index) / 24.0
		shock_ring.add_point(Vector2.RIGHT.rotated(angle) * 20.0)
	add_child(shock_ring)

	fire_particles = _create_burst(8, 0.58, 110.0, 240.0, Color(1.0, 0.42, 0.12, 0.9), 0.2, 0.42, Vector3(0.0, 240.0, 0.0))
	smoke_particles = _create_burst(5, 0.82, 40.0, 95.0, Color(0.42, 0.46, 0.5, 0.58), 0.38, 0.68, Vector3(0.0, -55.0, 0.0))
	spark_particles = _create_burst(7, 0.38, 190.0, 360.0, Color(1.0, 0.82, 0.38, 0.96), 0.06, 0.16, Vector3(0.0, 300.0, 0.0))

func _create_burst(amount: int, lifetime: float, velocity_min: float, velocity_max: float, tint: Color, scale_min: float, scale_max: float, gravity: Vector3) -> CPUParticles2D:
	var particles: CPUParticles2D = CPUParticles2D.new()
	particles.amount = amount
	particles.lifetime = lifetime
	particles.one_shot = true
	particles.explosiveness = 1.0
	particles.emitting = false
	particles.local_coords = true
	particles.texture = glow_texture
	particles.modulate = tint
	particles.emission_shape = CPUParticles2D.EMISSION_SHAPE_SPHERE
	particles.emission_sphere_radius = 7.0
	particles.direction = Vector2(0.0, -1.0)
	particles.spread = 180.0
	particles.initial_velocity_min = velocity_min
	particles.initial_velocity_max = velocity_max
	particles.gravity = Vector2(gravity.x, gravity.y)
	particles.scale_amount_min = scale_min
	particles.scale_amount_max = scale_max
	add_child(particles)
	return particles

func play_at(world_position: Vector2) -> void:
	global_position = world_position
	visible = true
	is_playing = true
	remaining_time = EFFECT_DURATION
	flash.scale = Vector2(0.35, 0.35)
	flash.modulate = Color(1.0, 0.66, 0.2, 0.92)
	shock_ring.scale = Vector2.ONE
	shock_ring.modulate = Color.WHITE
	fire_particles.restart()
	smoke_particles.restart()
	spark_particles.restart()
	fire_particles.emitting = true
	smoke_particles.emitting = true
	spark_particles.emitting = true
	if visual_tween and visual_tween.is_running():
		visual_tween.kill()
	visual_tween = create_tween()
	visual_tween.set_trans(Tween.TRANS_CUBIC)
	visual_tween.set_ease(Tween.EASE_OUT)
	visual_tween.tween_property(flash, "scale", Vector2(2.2, 2.2), 0.3)
	visual_tween.parallel().tween_property(flash, "modulate:a", 0.0, 0.34)
	visual_tween.tween_property(shock_ring, "scale", Vector2(3.6, 3.6), 0.4)
	visual_tween.parallel().tween_property(shock_ring, "modulate:a", 0.0, 0.4)

func stop_effect() -> void:
	if visual_tween and visual_tween.is_running():
		visual_tween.kill()
	fire_particles.emitting = false
	smoke_particles.emitting = false
	spark_particles.emitting = false
	visible = false
	is_playing = false

func _process(delta: float) -> void:
	if not is_playing:
		return
	remaining_time -= delta
	if remaining_time <= 0.0:
		stop_effect()