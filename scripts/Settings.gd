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
	
	_setup_bonus_settings()

func _setup_bonus_settings() -> void:
	var list: VBoxContainer = $Card/VBox/SettingsList
	
	# Vehicle Design Selector
	var skin_box: HBoxContainer = HBoxContainer.new()
	skin_box.add_theme_constant_override("separation", 16)
	var skin_label: Label = Label.new()
	skin_label.text = "Vehicle Design:"
	skin_label.custom_minimum_size = Vector2(140, 0)
	skin_label.add_theme_font_size_override("font_size", 18)
	skin_box.add_child(skin_label)
	
	var skin_btn: OptionButton = OptionButton.new()
	for s_name in GameState.VEHICLE_SKIN_NAMES:
		skin_btn.add_item(s_name)
	skin_btn.selected = GameState.selected_vehicle_skin
	skin_btn.item_selected.connect(func(idx: int):
		AudioManager.play_click()
		GameState.selected_vehicle_skin = idx
		GameState.save_progress()
	)
	skin_box.add_child(skin_btn)
	list.add_child(skin_box)
	
	# Player Name Input
	var name_box: HBoxContainer = HBoxContainer.new()
	name_box.add_theme_constant_override("separation", 16)
	var name_label: Label = Label.new()
	name_label.text = "Player Name:"
	name_label.custom_minimum_size = Vector2(140, 0)
	name_label.add_theme_font_size_override("font_size", 18)
	name_box.add_child(name_label)
	
	var name_edit: LineEdit = LineEdit.new()
	name_edit.text = GameState.player_name
	name_edit.custom_minimum_size = Vector2(180, 36)
	name_edit.max_length = 16
	name_edit.text_changed.connect(func(new_text: String):
		GameState.player_name = new_text.strip_edges()
	)
	name_edit.focus_exited.connect(func():
		if GameState.player_name.is_empty():
			GameState.player_name = "Player 1"
			name_edit.text = GameState.player_name
		GameState.save_progress()
	)
	name_box.add_child(name_edit)
	list.add_child(name_box)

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
	SceneTransitions.change_to("res://scenes/ui/MainMenu.tscn")
