extends Control

## Crown Rush: Arena Showdown - Main Menu Controller
## Modern dashboard with interactive vehicle showcase, player stats, and battle entry.

@onready var play_btn: Button = $RightMenuCard/PlayButton
@onready var online_btn: Button = $RightMenuCard/OnlineButton
@onready var settings_btn: Button = $RightMenuCard/SmallButtons/SettingsButton
@onready var credits_btn: Button = $RightMenuCard/SmallButtons/CreditsButton
@onready var exit_btn: Button = $RightMenuCard/SmallButtons/ExitButton

@onready var player_name_label: Label = $TopHeader/PlayerPill/HBox/PlayerNameLabel
@onready var star_count_label: Label = $TopHeader/PlayerPill/HBox/StarCountLabel
@onready var car_sprite: TextureRect = $CenterShowcase/CarSprite
@onready var vehicle_name_label: Label = $CenterShowcase/VehicleNameLabel

func _ready() -> void:
	play_btn.pressed.connect(_on_play_pressed)
	online_btn.pressed.connect(_on_online_pressed)
	settings_btn.pressed.connect(_on_settings_pressed)
	credits_btn.pressed.connect(_on_credits_pressed)
	exit_btn.pressed.connect(_on_exit_pressed)
	
	_update_header()
	_update_car_showcase()
	
	# Hover animation on the showcase car
	var tween: Tween = create_tween().set_loops()
	tween.tween_property(car_sprite, "position:y", -30.0, 1.4).set_trans(Tween.TRANS_SINE)
	tween.tween_property(car_sprite, "position:y", -20.0, 1.4).set_trans(Tween.TRANS_SINE)
	
	AudioManager.start_music()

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
	get_tree().change_scene_to_file("res://scenes/ui/LevelSelect.tscn")

func _on_online_pressed() -> void:
	AudioManager.play_click()
	GameState.is_online_match = true
	get_tree().change_scene_to_file("res://scenes/ui/Lobby.tscn")

func _on_settings_pressed() -> void:
	AudioManager.play_click()
	get_tree().change_scene_to_file("res://scenes/ui/Settings.tscn")

func _on_credits_pressed() -> void:
	AudioManager.play_click()
	get_tree().change_scene_to_file("res://scenes/ui/Credits.tscn")

func _on_exit_pressed() -> void:
	AudioManager.play_click()
	get_tree().quit()
