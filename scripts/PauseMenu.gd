extends CanvasLayer

## Crown Rush: Arena Showdown - Pause Menu Modal

@onready var resume_btn: Button = $CenterCard/VBox/ResumeButton
@onready var restart_btn: Button = $CenterCard/VBox/RestartButton
@onready var sound_toggle_btn: CheckButton = $CenterCard/VBox/SoundToggle
@onready var return_lobby_btn: Button = $CenterCard/VBox/ReturnLobbyButton
@onready var menu_btn: Button = $CenterCard/VBox/MainMenuButton

func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	get_tree().paused = true
	
	resume_btn.pressed.connect(_on_resume_pressed)
	restart_btn.pressed.connect(_on_restart_pressed)
	sound_toggle_btn.toggled.connect(_on_sound_toggled)
	return_lobby_btn.pressed.connect(_on_return_to_lobby_pressed)
	menu_btn.pressed.connect(_on_menu_pressed)
	var session_active: bool = GameState.is_online_match and Net.peer != null
	return_lobby_btn.visible = session_active
	menu_btn.text = "LEAVE LOBBY" if session_active else "MAIN MENU"
	
	sound_toggle_btn.button_pressed = GameState.sfx_enabled

func _on_resume_pressed() -> void:
	AudioManager.play_click()
	get_tree().paused = false
	queue_free()

func _on_restart_pressed() -> void:
	AudioManager.play_click()
	get_tree().paused = false
	SceneTransitions.reload_current_scene()
	queue_free()

func _on_sound_toggled(toggled_on: bool) -> void:
	AudioManager.play_click()
	GameState.sfx_enabled = toggled_on
	GameState.music_enabled = toggled_on
	GameState.save_progress()
	GameState.apply_settings()

func _on_menu_pressed() -> void:
	AudioManager.play_click()
	get_tree().paused = false
	Net.disconnect_match()
	GameState.is_online_match = false
	SceneTransitions.change_to("res://scenes/ui/MainMenu.tscn")
	queue_free()

func _on_return_to_lobby_pressed() -> void:
	AudioManager.play_click()
	get_tree().paused = false
	var current_scene: Node = get_tree().current_scene
	if current_scene and current_scene.has_method("request_return_to_lobby"):
		current_scene.call("request_return_to_lobby")
	queue_free()
