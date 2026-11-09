extends Control

## Crown Rush: Arena Showdown - Settings Screen
## Customizes audio balances, touch control opacity, and progression reset.

@onready var music_slider: HSlider = $Card/VBox/SettingsList/MusicBox/MusicSlider
@onready var music_check: CheckBox = $Card/VBox/SettingsList/MusicBox/MusicCheckBox
@onready var sfx_slider: HSlider = $Card/VBox/SettingsList/SFXBox/SFXSlider
@onready var sfx_check: CheckBox = $Card/VBox/SettingsList/SFXBox/SFXCheckBox
@onready var opacity_slider: HSlider = $Card/VBox/SettingsList/OpacityBox/OpacitySlider
@onready var reset_btn: Button = $Card/VBox/ResetButton
@onready var back_btn: Button = $BackButton

func _ready() -> void:
	music_slider.value = GameState.music_volume * 100.0
	music_check.button_pressed = GameState.music_enabled
	sfx_slider.value = GameState.sfx_volume * 100.0
	sfx_check.button_pressed = GameState.sfx_enabled
	opacity_slider.value = GameState.touch_controls_opacity * 100.0
	
	music_slider.value_changed.connect(_on_music_slider_changed)
	music_check.toggled.connect(_on_music_toggled)
	sfx_slider.value_changed.connect(_on_sfx_slider_changed)
	sfx_check.toggled.connect(_on_sfx_toggled)
	opacity_slider.value_changed.connect(_on_opacity_slider_changed)
	reset_btn.pressed.connect(_on_reset_pressed)
	back_btn.pressed.connect(_on_back_pressed)

func _on_music_slider_changed(val: float) -> void:
	GameState.music_volume = val / 100.0
	GameState.apply_settings()

func _on_music_toggled(toggled_on: bool) -> void:
	AudioManager.play_click()
	GameState.music_enabled = toggled_on
	GameState.apply_settings()

func _on_sfx_slider_changed(val: float) -> void:
	GameState.sfx_volume = val / 100.0
	GameState.apply_settings()

func _on_sfx_toggled(toggled_on: bool) -> void:
	AudioManager.play_click()
	GameState.sfx_enabled = toggled_on
	GameState.apply_settings()

func _on_opacity_slider_changed(val: float) -> void:
	GameState.touch_controls_opacity = val / 100.0
	GameState.apply_settings()

func _on_reset_pressed() -> void:
	AudioManager.play_click()
	GameState.reset_progression_data()
	reset_btn.text = "Progression Reset Completed!"
	reset_btn.disabled = true

func _on_back_pressed() -> void:
	AudioManager.play_click()
	GameState.save_progress()
	get_tree().change_scene_to_file("res://scenes/ui/MainMenu.tscn")
