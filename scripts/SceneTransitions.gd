extends CanvasLayer

const FADE_OUT_TIME: float = 0.22
const FADE_IN_TIME: float = 0.3
const TRANSITION_COLOR: Color = Color(0.025, 0.04, 0.085, 1.0)

var overlay: ColorRect
var transition_tween: Tween
var is_transitioning: bool = false

func _ready() -> void:
	process_mode = Node.PROCESS_MODE_ALWAYS
	layer = 100
	overlay = ColorRect.new()
	overlay.color = TRANSITION_COLOR
	overlay.mouse_filter = Control.MOUSE_FILTER_STOP
	overlay.set_anchors_and_offsets_preset(Control.PRESET_FULL_RECT)
	add_child(overlay)
	call_deferred("_play_intro")

func _play_intro() -> void:
	await get_tree().process_frame
	await _fade_to(0.0, FADE_IN_TIME)
	if is_instance_valid(overlay):
		overlay.mouse_filter = Control.MOUSE_FILTER_IGNORE

func change_to(scene_path: String) -> void:
	if is_transitioning or scene_path.is_empty():
		return
	is_transitioning = true
	get_tree().paused = false
	overlay.mouse_filter = Control.MOUSE_FILTER_STOP
	await _fade_to(1.0, FADE_OUT_TIME)
	var error: Error = get_tree().change_scene_to_file(scene_path)
	if error != OK:
		push_error("Scene transition failed: " + scene_path + " (error " + str(error) + ")")
		await _fade_to(0.0, FADE_IN_TIME)
		overlay.mouse_filter = Control.MOUSE_FILTER_IGNORE
		is_transitioning = false
		return
	await get_tree().process_frame
	await _fade_to(0.0, FADE_IN_TIME)
	overlay.mouse_filter = Control.MOUSE_FILTER_IGNORE
	is_transitioning = false

func reload_current_scene() -> void:
	var scene: Node = get_tree().current_scene
	if scene:
		change_to(scene.scene_file_path)

func quit_game() -> void:
	if is_transitioning:
		return
	is_transitioning = true
	overlay.mouse_filter = Control.MOUSE_FILTER_STOP
	await _fade_to(1.0, FADE_OUT_TIME)
	get_tree().quit()

func _fade_to(alpha: float, duration: float) -> void:
	if not is_instance_valid(overlay):
		return
	if transition_tween and transition_tween.is_running():
		transition_tween.kill()
	transition_tween = create_tween()
	transition_tween.set_trans(Tween.TRANS_CUBIC)
	transition_tween.set_ease(Tween.EASE_IN_OUT)
	transition_tween.tween_property(overlay, "color:a", alpha, duration)
	await transition_tween.finished