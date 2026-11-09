extends Control

## Crown Rush: Arena Showdown - Title Screen Controller

@onready var play_btn: Button = $ButtonContainer/PlayButton
@onready var car_sprite: TextureRect = $ShowcasePodium/CarSprite

func _ready() -> void:
	play_btn.pressed.connect(_on_play_pressed)
	
	# Gentle hovering animation for showcase vehicle
	var car_tween: Tween = create_tween().set_loops()
	car_tween.tween_property(car_sprite, "position:y", 0.0, 1.2).set_trans(Tween.TRANS_SINE)
	car_tween.tween_property(car_sprite, "position:y", 10.0, 1.2).set_trans(Tween.TRANS_SINE)
	
	# Pulsing play button scale
	play_btn.pivot_offset = play_btn.size * 0.5
	var btn_tween: Tween = create_tween().set_loops()
	btn_tween.tween_property(play_btn, "scale", Vector2(1.04, 1.04), 0.7).set_trans(Tween.TRANS_SINE)
	btn_tween.tween_property(play_btn, "scale", Vector2(1.0, 1.0), 0.7).set_trans(Tween.TRANS_SINE)
	
	AudioManager.start_music()

func _on_play_pressed() -> void:
	AudioManager.play_click()
	get_tree().change_scene_to_file("res://scenes/ui/MainMenu.tscn")
