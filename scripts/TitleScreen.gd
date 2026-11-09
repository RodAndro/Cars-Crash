extends Control

## Crown Rush: Arena Showdown - Title Screen

@onready var play_btn: Button = $VBoxContainer/PlayButton
@onready var title_label: Label = $VBoxContainer/TitleLabel
@onready var crown_icon: TextureRect = $VBoxContainer/CrownIcon

func _ready() -> void:
	play_btn.pressed.connect(_on_play_pressed)
	
	# Gentle pulsing animation for play button and crown
	var tween: Tween = create_tween().set_loops()
	tween.tween_property(crown_icon, "scale", Vector2(1.08, 1.08), 0.8).set_trans(Tween.TRANS_SINE)
	tween.tween_property(crown_icon, "scale", Vector2(0.95, 0.95), 0.8).set_trans(Tween.TRANS_SINE)
	
	AudioManager.start_music()

func _on_play_pressed() -> void:
	AudioManager.play_click()
	get_tree().change_scene_to_file("res://scenes/ui/MainMenu.tscn")
