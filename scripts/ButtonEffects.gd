extends Node

func _ready() -> void:
	get_tree().node_added.connect(_on_node_added)
	_apply_to_tree(get_tree().root)

func _on_node_added(node: Node) -> void:
	if node is BaseButton:
		_apply_to_button(node as BaseButton)

func _apply_to_tree(node: Node) -> void:
	if node is BaseButton:
		_apply_to_button(node as BaseButton)
	for child in node.get_children():
		_apply_to_tree(child)

func _apply_to_button(button: BaseButton) -> void:
	if button.has_meta("button_effects_attached"):
		return
	var minimum_size: Vector2 = button.custom_minimum_size
	minimum_size.y = maxf(minimum_size.y, button.get_combined_minimum_size().y) + 6.0
	button.custom_minimum_size = minimum_size
	button.set_meta("button_effects_attached", true)
	button.set_meta("button_effects_base_modulate", button.modulate)
	button.set_meta("button_effects_hovered", false)
	button.set_meta("button_effects_pressed", false)
	button.mouse_default_cursor_shape = Control.CURSOR_POINTING_HAND
	button.focus_mode = Control.FOCUS_ALL
	button.mouse_filter = Control.MOUSE_FILTER_STOP
	call_deferred("_apply_button_styles", button)

func _apply_button_styles(button: BaseButton) -> void:
	if not is_instance_valid(button):
		return
	var normal_style: StyleBox = button.get_theme_stylebox("normal")
	if normal_style is StyleBoxFlat:
		var flat_style: StyleBoxFlat = normal_style as StyleBoxFlat
		button.add_theme_stylebox_override("hover", _make_state_style(flat_style, 0.06))
		button.add_theme_stylebox_override("pressed", _make_state_style(flat_style, 0.14))
		button.add_theme_stylebox_override("hover_pressed", _make_state_style(flat_style, 0.14))
		button.add_theme_stylebox_override("disabled", _make_state_style(flat_style, 0.2))
		button.add_theme_stylebox_override("focus", flat_style.duplicate() as StyleBoxFlat)
		return
	button.mouse_entered.connect(_on_button_hovered.bind(button))
	button.mouse_exited.connect(_on_button_unhovered.bind(button))
	button.focus_entered.connect(_on_button_hovered.bind(button))
	button.focus_exited.connect(_on_button_unhovered.bind(button))
	button.button_down.connect(_on_button_down.bind(button))
	button.button_up.connect(_on_button_up.bind(button))

func _make_state_style(source: StyleBoxFlat, darkness: float) -> StyleBoxFlat:
	var state_style: StyleBoxFlat = source.duplicate() as StyleBoxFlat
	state_style.bg_color = source.bg_color.darkened(darkness)
	return state_style

func _on_button_hovered(button: BaseButton) -> void:
	button.set_meta("button_effects_hovered", true)
	_update_button_appearance(button)

func _on_button_unhovered(button: BaseButton) -> void:
	button.set_meta("button_effects_hovered", false)
	_update_button_appearance(button)

func _on_button_down(button: BaseButton) -> void:
	button.set_meta("button_effects_pressed", true)
	_update_button_appearance(button)

func _on_button_up(button: BaseButton) -> void:
	button.set_meta("button_effects_pressed", false)
	_update_button_appearance(button)

func _update_button_appearance(button: BaseButton) -> void:
	if not is_instance_valid(button):
		return
	var base_modulate: Color = button.get_meta("button_effects_base_modulate")
	var is_pressed: bool = button.get_meta("button_effects_pressed")
	var is_hovered: bool = button.get_meta("button_effects_hovered") or button.has_focus()
	var target_modulate: Color = base_modulate
	if is_pressed:
		target_modulate = base_modulate.darkened(0.14)
	elif is_hovered:
		target_modulate = base_modulate.darkened(0.06)
	
	var active_tween: Variant = button.get_meta("button_effects_tween", null)
	if active_tween is Tween and active_tween.is_running():
		active_tween.kill()
	var tween: Tween = button.create_tween()
	button.set_meta("button_effects_tween", tween)
	tween.set_trans(Tween.TRANS_QUAD)
	tween.set_ease(Tween.EASE_OUT)
	tween.tween_property(button, "modulate", target_modulate, 0.1)