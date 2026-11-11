extends VehicleController
class_name PlayerCar

## Crown Rush: Arena Showdown - Player Vehicle Script
## Handles responsive player input (Dual Keyboard and Virtual Mobile Touch Controls),
## dynamic camera tracking, and player HUD event wiring.

var joystick_vector: Vector2 = Vector2.ZERO
var touch_fire: bool = false
var touch_boost: bool = false
var name_label: Label = null

func _ready() -> void:
	super._ready()
	add_to_group("player")
	
	# Apply selected vehicle skin
	if sprite and GameState.has_method("get_player_skin_texture"):
		sprite.texture = GameState.get_player_skin_texture()
	var display_name: String = GameState.player_name
	if GameState.is_online_match and not is_multiplayer_authority():
		display_name = str(Net.player_names.get(get_multiplayer_authority(), "Player " + str(get_multiplayer_authority())))
	name_label = create_vehicle_name_label(display_name, Color(0.3, 0.9, 1.0, 1.0))

func _process(_delta: float) -> void:
	if GameState.is_online_match and not is_multiplayer_authority():
		return
	_gather_inputs()

func _physics_process(delta: float) -> void:
	if not GameState.is_online_match or is_multiplayer_authority():
		super._physics_process(delta)
	else:
		_process_powerups(delta)
		_process_visual_scaling(delta)
	if is_instance_valid(name_label):
		update_vehicle_name_label(name_label)

func _gather_inputs() -> void:
	if is_destroyed:
		input_throttle = 0.0
		input_steer = 0.0
		input_fire = false
		input_boost = false
		return
		
	# Keyboard Inputs
	var kb_throttle: float = 0.0
	var kb_steer: float = 0.0
	
	if Input.is_key_pressed(KEY_W) or Input.is_key_pressed(KEY_UP) or _action_pressed("move_up"):
		kb_throttle += 1.0
	if Input.is_key_pressed(KEY_S) or Input.is_key_pressed(KEY_DOWN) or _action_pressed("move_down"):
		kb_throttle -= 1.0
	if Input.is_key_pressed(KEY_D) or Input.is_key_pressed(KEY_RIGHT) or _action_pressed("move_right"):
		kb_steer += 1.0
	if Input.is_key_pressed(KEY_A) or Input.is_key_pressed(KEY_LEFT) or _action_pressed("move_left"):
		kb_steer -= 1.0
		
	var kb_fire: bool = Input.is_key_pressed(KEY_SPACE) or _action_pressed("fire")
	var kb_boost: bool = Input.is_key_pressed(KEY_SHIFT) or _action_pressed("boost")
	
	# Mobile Virtual Joystick Handling
	if joystick_vector.length_squared() > 0.04:
		# Intuitive arcade mobile steering: calculate angle difference between car facing and joystick
		var joy_angle: float = joystick_vector.angle()
		var current_angle: float = rotation
		var angle_diff: float = wrapf(joy_angle - current_angle, -PI, PI)
		
		# Proportional steering based on heading error
		input_steer = clampf(angle_diff * 1.8, -1.0, 1.0)
		
		# If facing roughly toward target (within ~100 deg), move forward; otherwise ease off to turn sharply
		var facing_dot: float = cos(angle_diff)
		if facing_dot > -0.2:
			input_throttle = clampf(joystick_vector.length(), 0.2, 1.0)
		else:
			# If joystick points completely behind, reverse
			input_throttle = -0.6
	else:
		input_throttle = kb_throttle
		input_steer = kb_steer
		
	input_fire = kb_fire or touch_fire
	input_boost = kb_boost or touch_boost

func _action_pressed(action_name: StringName) -> bool:
	return InputMap.has_action(action_name) and Input.is_action_pressed(action_name)

## Public hooks for Virtual Joystick and Touch Buttons
func set_joystick_input(vec: Vector2) -> void:
	joystick_vector = vec

func set_online_display_name(display_name: String) -> void:
	if is_instance_valid(name_label):
		name_label.text = display_name

func set_touch_fire(pressed: bool) -> void:
	touch_fire = pressed

func set_touch_boost(pressed: bool) -> void:
	touch_boost = pressed
