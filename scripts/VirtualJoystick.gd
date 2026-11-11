extends Control
class_name GameVirtualJoystick

## Crown Rush: Arena Showdown - Virtual Joystick
## High-performance, multi-touch virtual analog stick designed for mobile landscape gaming.

@export var max_radius: float = 108.0
@export var deadzone: float = 0.12

var output_vector: Vector2 = Vector2.ZERO
var touch_index: int = -1
var is_active: bool = false

@onready var base: TextureRect = $Base
@onready var knob: TextureRect = $Base/Knob

signal joystick_moved(vector: Vector2)
signal joystick_released

func _ready() -> void:
	_center_knob()
	modulate.a = GameState.touch_controls_opacity
	GameState.settings_changed.connect(_on_settings_changed)

func _on_settings_changed() -> void:
	modulate.a = GameState.touch_controls_opacity

func _gui_input(event: InputEvent) -> void:
	if event is InputEventScreenTouch:
		var touch: InputEventScreenTouch = event as InputEventScreenTouch
		if touch.pressed:
			if touch_index == -1:
				touch_index = touch.index
				is_active = true
				_update_knob_position(touch.position)
		elif touch.index == touch_index:
			_reset_joystick()
			
	elif event is InputEventScreenDrag:
		var drag: InputEventScreenDrag = event as InputEventScreenDrag
		if drag.index == touch_index:
			_update_knob_position(drag.position)
			
	# Desktop mouse fallback for testing
	elif event is InputEventMouseButton:
		var mb: InputEventMouseButton = event as InputEventMouseButton
		if mb.button_index == MOUSE_BUTTON_LEFT:
			if mb.pressed:
				is_active = true
				touch_index = 99
				_update_knob_position(mb.position)
			else:
				_reset_joystick()
	elif event is InputEventMouseMotion and is_active:
		var mm: InputEventMouseMotion = event as InputEventMouseMotion
		_update_knob_position(mm.position)

func _update_knob_position(local_pos: Vector2) -> void:
	var base_center: Vector2 = base.size * 0.5
	var diff: Vector2 = local_pos - base_center
	var distance: float = diff.length()
	
	if distance > max_radius:
		diff = diff.normalized() * max_radius
		
	knob.position = base_center + diff - (knob.size * 0.5)
	
	var raw_vector: Vector2 = diff / max_radius
	if raw_vector.length() < deadzone:
		output_vector = Vector2.ZERO
	else:
		output_vector = raw_vector
		
	emit_signal("joystick_moved", output_vector)

func _reset_joystick() -> void:
	touch_index = -1
	is_active = false
	output_vector = Vector2.ZERO
	_center_knob()
	emit_signal("joystick_released")

func _center_knob() -> void:
	if base and knob:
		var base_center: Vector2 = base.size * 0.5
		knob.position = base_center - (knob.size * 0.5)
