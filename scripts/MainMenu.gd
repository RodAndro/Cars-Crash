extends Control

## Crown Rush: Arena Showdown - Main Menu Controller
## Modern dashboard with interactive vehicle showcase, player stats, and battle entry.

@onready var play_btn: Button = $RightMenuCard/PlayButton
@onready var endless_btn: Button = $RightMenuCard/EndlessButton
@onready var online_btn: Button = $RightMenuCard/OnlineButton
@onready var settings_btn: Button = $RightMenuCard/SmallButtons/SettingsButton
@onready var credits_btn: Button = $RightMenuCard/SmallButtons/CreditsButton
@onready var exit_btn: Button = $RightMenuCard/SmallButtons/ExitButton

@onready var player_name_label: Label = $TopHeader/PlayerPill/HBox/PlayerNameLabel
@onready var star_count_label: Label = $TopHeader/PlayerPill/HBox/StarCountLabel
@onready var car_sprite: TextureRect = $CenterShowcase/CarSprite
@onready var vehicle_name_label: Label = $CenterShowcase/VehicleNameLabel
@onready var star_particles: GPUParticles2D = $ParticleLayer/StarParticles
@onready var crown_particles: GPUParticles2D = $ParticleLayer/CrownParticles

func _ready() -> void:
	endless_btn.pressed.connect(_on_endless_pressed)
	play_btn.pressed.connect(_on_play_pressed)
	online_btn.pressed.connect(_on_online_pressed)
	settings_btn.pressed.connect(_on_settings_pressed)
	credits_btn.pressed.connect(_on_credits_pressed)
	exit_btn.pressed.connect(_on_exit_pressed)
	
	_update_header()
	_update_car_showcase()
	_sync_particle_bounds()
	get_viewport().size_changed.connect(_sync_particle_bounds)
	
	# Hover animation on the showcase car
	var car_rest_y: float = car_sprite.position.y
	var tween: Tween = create_tween().set_loops()
	tween.tween_property(car_sprite, "position:y", car_rest_y - 18.0, 1.4).set_trans(Tween.TRANS_SINE)
	tween.tween_property(car_sprite, "position:y", car_rest_y - 8.0, 1.4).set_trans(Tween.TRANS_SINE)
	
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

func _update_header() -> void:
	player_name_label.text = GameState.player_name
	star_count_label.text = str(GameState.get_total_stars()) + " / 15"

func _update_car_showcase() -> void:
	if GameState.has_method("get_player_skin_texture"):
		car_sprite.texture = GameState.get_player_skin_texture()
	var skin_idx: int = clampi(GameState.selected_vehicle_skin, 0, GameState.VEHICLE_SKIN_NAMES.size() - 1)
	vehicle_name_label.text = GameState.VEHICLE_SKIN_NAMES[skin_idx]

func _on_play_pressed() -> void:
	AudioManager.play_click()
	GameState.is_online_match = false
	GameState.is_endless_mode = false
	GameState.menu_return_scene = "res://scenes/ui/MainMenu.tscn"
	SceneTransitions.change_to("res://scenes/ui/LevelSelect.tscn")

func _on_endless_pressed() -> void:
	AudioManager.play_click()
	GameState.is_online_match = false
	GameState.is_endless_mode = true
	GameState.menu_return_scene = "res://scenes/ui/MainMenu.tscn"
	SceneTransitions.change_to("res://scenes/levels/EndlessArena.tscn")

func _on_online_pressed() -> void:
	AudioManager.play_click()
	GameState.is_online_match = true
	GameState.is_endless_mode = false
	GameState.menu_return_scene = "res://scenes/ui/MainMenu.tscn"
	SceneTransitions.change_to("res://scenes/ui/Lobby.tscn")

func _on_settings_pressed() -> void:
	AudioManager.play_click()
	SceneTransitions.change_to("res://scenes/ui/Settings.tscn")

func _on_credits_pressed() -> void:
	AudioManager.play_click()
	SceneTransitions.change_to("res://scenes/ui/Credits.tscn")

func _on_exit_pressed() -> void:
	AudioManager.play_click()
	SceneTransitions.quit_game()
