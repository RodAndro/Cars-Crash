extends Control

## Crown Rush: Arena Showdown - Credits Screen

@onready var back_btn: Button = $BackButton

func _ready() -> void:
	back_btn.pressed.connect(_on_back_pressed)

func _on_back_pressed() -> void:
	AudioManager.play_click()
	SceneTransitions.change_to("res://scenes/ui/MainMenu.tscn")
