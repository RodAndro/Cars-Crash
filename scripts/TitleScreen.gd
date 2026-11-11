extends Control

## Crown Rush: Arena Showdown - Title Screen Controller

@onready var play_btn: Button = $ButtonContainer/PlayButton
@onready var car_sprite: TextureRect = $ShowcasePodium/CarSprite
@onready var star_particles: GPUParticles2D = $ParticleLayer/StarParticles
@onready var crown_particles: GPUParticles2D = $ParticleLayer/CrownParticles

func _ready() -> void:
	play_btn.pressed.connect(_on_play_pressed)
	if GameState.has_method("get_player_skin_texture"):
		car_sprite.texture = GameState.get_player_skin_texture()
	_sync_particle_bounds()
	get_viewport().size_changed.connect(_sync_particle_bounds)
	
	# Gentle hovering animation for showcase vehicle
	var car_rest_y: float = car_sprite.position.y
	var car_tween: Tween = create_tween().set_loops()
	car_tween.tween_property(car_sprite, "position:y", car_rest_y - 30.0, 1.5).set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_IN_OUT)
	car_tween.tween_property(car_sprite, "position:y", car_rest_y - 20.0, 1.5).set_trans(Tween.TRANS_SINE).set_ease(Tween.EASE_IN_OUT)
	
	AudioManager.start_music()

func _sync_particle_bounds() -> void:
	var viewport_size: Vector2 = get_viewport_rect().size
	var particle_center: Vector2 = viewport_size * 0.5
	star_particles.position = particle_center
	crown_particles.position = particle_center
	var star_material: ParticleProcessMaterial = star_particles.process_material as ParticleProcessMaterial
	var crown_material: ParticleProcessMaterial = crown_particles.process_material as ParticleProcessMaterial
	if star_material:
		star_material.emission_box_extents = Vector3(viewport_size.x * 0.5, viewport_size.y * 0.5, 1.0)
	if crown_material:
		crown_material.emission_box_extents = Vector3(viewport_size.x * 0.5, viewport_size.y * 0.5, 1.0)

func _on_play_pressed() -> void:
	AudioManager.play_click()
	SceneTransitions.change_to("res://scenes/ui/MainMenu.tscn")
