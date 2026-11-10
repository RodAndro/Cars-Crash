extends Control

@onready var star_particles: GPUParticles2D = $StarParticles
@onready var crown_particles: GPUParticles2D = $CrownParticles

func _ready() -> void:
	_sync_to_viewport()
	get_viewport().size_changed.connect(_sync_to_viewport)

func _sync_to_viewport() -> void:
	var viewport_size: Vector2 = get_viewport_rect().size
	var center: Vector2 = viewport_size * 0.5
	star_particles.position = center
	crown_particles.position = center
	var star_material: ParticleProcessMaterial = star_particles.process_material as ParticleProcessMaterial
	var crown_material: ParticleProcessMaterial = crown_particles.process_material as ParticleProcessMaterial
	if star_material:
		star_material.emission_box_extents = Vector3(center.x, center.y, 1.0)
	if crown_material:
		crown_material.emission_box_extents = Vector3(center.x, center.y, 1.0)