extends Control

## Crown Rush: Arena Showdown - Mode Selection

@onready var offline_btn: Button = $ModeContainer/OfflineCard/VBox/OfflineButton
@onready var online_btn: Button = $ModeContainer/OnlineCard/VBox/OnlineButton
@onready var back_btn: Button = $BackButton

func _ready() -> void:
	offline_btn.pressed.connect(_on_offline_pressed)
	online_btn.pressed.connect(_on_online_pressed)
	back_btn.pressed.connect(_on_back_pressed)

func _on_offline_pressed() -> void:
	AudioManager.play_click()
	GameState.is_online_match = false
	GameState.menu_return_scene = "res://scenes/ui/ModeSelect.tscn"
	SceneTransitions.change_to("res://scenes/ui/LevelSelect.tscn")

func _on_online_pressed() -> void:
	AudioManager.play_click()
	GameState.is_online_match = true
	GameState.menu_return_scene = "res://scenes/ui/ModeSelect.tscn"
	SceneTransitions.change_to("res://scenes/ui/Lobby.tscn")

func _on_back_pressed() -> void:
	AudioManager.play_click()
	SceneTransitions.change_to("res://scenes/ui/MainMenu.tscn")
