extends Control

## Crown Rush: Arena Showdown - Main Menu

@onready var play_btn: Button = $MenuCard/ButtonsContainer/PlayButton
@onready var settings_btn: Button = $MenuCard/ButtonsContainer/SettingsButton
@onready var credits_btn: Button = $MenuCard/ButtonsContainer/CreditsButton
@onready var exit_btn: Button = $MenuCard/ButtonsContainer/ExitButton
@onready var star_count_label: Label = $TopHeader/StarsContainer/StarCountLabel

func _ready() -> void:
	play_btn.pressed.connect(_on_play_pressed)
	settings_btn.pressed.connect(_on_settings_pressed)
	credits_btn.pressed.connect(_on_credits_pressed)
	exit_btn.pressed.connect(_on_exit_pressed)
	
	star_count_label.text = str(GameState.get_total_stars()) + " / 15"

func _on_play_pressed() -> void:
	AudioManager.play_click()
	get_tree().change_scene_to_file("res://scenes/ui/ModeSelect.tscn")

func _on_settings_pressed() -> void:
	AudioManager.play_click()
	get_tree().change_scene_to_file("res://scenes/ui/Settings.tscn")

func _on_credits_pressed() -> void:
	AudioManager.play_click()
	get_tree().change_scene_to_file("res://scenes/ui/Credits.tscn")

func _on_exit_pressed() -> void:
	AudioManager.play_click()
	get_tree().quit()
