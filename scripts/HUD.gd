extends CanvasLayer
class_name GameHUD

## Crown Rush: Arena Showdown - Gameplay HUD Script
## Displays crown counters, bounty, player health, match timer, active power-ups,
## multiplayer opponent score, pause controls, and on-screen mobile touch buttons.

signal pause_requested

@onready var crown_count_label: Label = get_node_or_null("TopBar/Row/CenterCard/CenterBox/CrownContainer/CrownCountLabel")
@onready var bounty_label: Label = get_node_or_null("TopBar/Row/CenterCard/CenterBox/BountyContainer/BountyLabel")
@onready var health_bar: ProgressBar = get_node_or_null("TopBar/Row/HealthCard/HealthContainer/HealthBar")
@onready var timer_label: Label = get_node_or_null("TopBar/Row/TimerCard/TimerContainer/TimerLabel")
@onready var objective_label: Label = get_node_or_null("TopBar/Row/CenterCard/CenterBox/ObjectiveLabel")
@onready var opponent_container: HBoxContainer = get_node_or_null("TopBar/Row/CenterCard/CenterBox/OpponentContainer")
@onready var opponent_crowns_label: Label = get_node_or_null("TopBar/Row/CenterCard/CenterBox/OpponentContainer/OpponentCrownsLabel")

@onready var powerup_panel: PanelContainer = $PowerUpPanel
@onready var powerup_icon: TextureRect = $PowerUpPanel/HBox/PowerupIcon
@onready var powerup_bar: ProgressBar = $PowerUpPanel/HBox/PowerupBar
@onready var powerup_label: Label = $PowerUpPanel/HBox/PowerupNameLabel

@onready var pause_btn: TextureButton = get_node_or_null("TopBar/Row/PauseButton")
@onready var touch_controls: Control = $TouchControls
@onready var virtual_joystick: VirtualJoystick = $TouchControls/VirtualJoystick
@onready var fire_btn: TextureButton = $TouchControls/FireButton
@onready var boost_btn: TextureButton = $TouchControls/BoostButton

var player_car: PlayerCar = null
var current_goal: int = 5
var is_online: bool = false

# Preloaded Powerup Icons
var icon_nitro: Texture2D = preload("res://assets/icons/icon_nitro.svg")
var icon_shield: Texture2D = preload("res://assets/icons/icon_shield.svg")
var icon_rapid: Texture2D = preload("res://assets/icons/icon_rapid.svg")

func _ready() -> void:
	if pause_btn:
		pause_btn.pressed.connect(_on_pause_pressed)
	
	# Wire Touch buttons to PlayerCar
	if fire_btn:
		fire_btn.button_down.connect(func(): _on_touch_fire(true))
		fire_btn.button_up.connect(func(): _on_touch_fire(false))
	if boost_btn:
		boost_btn.button_down.connect(func(): _on_touch_boost(true))
		boost_btn.button_up.connect(func(): _on_touch_boost(false))
	
	if virtual_joystick:
		virtual_joystick.joystick_moved.connect(_on_joystick_moved)
		virtual_joystick.joystick_released.connect(_on_joystick_released)
	
	if powerup_panel:
		powerup_panel.visible = false
	if opponent_container:
		opponent_container.visible = false
	
	_apply_touch_opacity()
	GameState.settings_changed.connect(_apply_touch_opacity)

func setup_hud(car: PlayerCar, goal: int, online_mode: bool = false) -> void:
	player_car = car
	current_goal = goal
	is_online = online_mode
	
	if opponent_container:
		opponent_container.visible = online_mode
	if objective_label:
		if online_mode:
			objective_label.text = "Goal: Outscore Rival!"
		else:
			objective_label.text = "Goal: " + str(goal)
			
	if crown_count_label:
		if online_mode:
			crown_count_label.text = "0"
		else:
			crown_count_label.text = "0 / " + str(goal)
			
	if opponent_crowns_label:
		opponent_crowns_label.text = "0"
	if bounty_label:
		bounty_label.text = "$0"
	
	if player_car:
		player_car.health_changed.connect(update_health)
		player_car.crowns_changed.connect(update_crowns)
		player_car.powerup_activated.connect(_on_powerup_activated)
		player_car.powerup_expired.connect(_on_powerup_expired)
		update_health(player_car.current_health, player_car.max_health)

func update_health(current: float, max_val: float) -> void:
	if health_bar:
		health_bar.max_value = max_val
		health_bar.value = current
		# Dynamic health color: green -> amber -> red
		var ratio: float = current / max_val if max_val > 0 else 0.0
		if ratio > 0.5:
			health_bar.modulate = Color(1.0, 1.0, 1.0, 1.0)
		elif ratio > 0.25:
			health_bar.modulate = Color(1.2, 0.9, 0.3, 1.0)
		else:
			health_bar.modulate = Color(1.4, 0.3, 0.3, 1.0)

func update_crowns(count: int, bounty: int) -> void:
	if crown_count_label:
		if is_online:
			crown_count_label.text = str(count)
		else:
			crown_count_label.text = str(count) + " / " + str(current_goal)
	if bounty_label:
		bounty_label.text = "$" + str(bounty)

func update_opponent_crowns(count: int) -> void:
	if opponent_crowns_label:
		opponent_crowns_label.text = str(count)

func update_timer(time_left: float) -> void:
	if not timer_label:
		return
	var total_secs: int = int(maxf(0.0, time_left))
	var mins: int = total_secs / 60
	var secs: int = total_secs % 60
	timer_label.text = "%02d:%02d" % [mins, secs]
	
	# Urgent visual pulse when under 15 seconds
	if time_left < 15.0 and time_left > 0.0:
		timer_label.modulate = Color(1.4, 0.3, 0.3, 1.0)
	else:
		timer_label.modulate = Color.WHITE

func _process(_delta: float) -> void:
	if player_car and player_car.active_powerup != VehicleController.PowerUpType.NONE and powerup_bar:
		powerup_bar.value = player_car.powerup_remaining_time

func _on_powerup_activated(type: int, duration: float) -> void:
	if not powerup_panel:
		return
	powerup_panel.visible = true
	if powerup_bar:
		powerup_bar.max_value = duration
		powerup_bar.value = duration
	
	match type:
		VehicleController.PowerUpType.NITRO:
			powerup_icon.texture = icon_nitro
			powerup_label.text = "NITRO BOOST"
		VehicleController.PowerUpType.SHIELD:
			powerup_icon.texture = icon_shield
			powerup_label.text = "SHIELD"
		VehicleController.PowerUpType.RAPID_FIRE:
			powerup_icon.texture = icon_rapid
			powerup_label.text = "RAPID FIRE"

func _on_powerup_expired() -> void:
	if powerup_panel:
		powerup_panel.visible = false

func _on_touch_fire(pressed: bool) -> void:
	if player_car:
		player_car.set_touch_fire(pressed)

func _on_touch_boost(pressed: bool) -> void:
	if player_car:
		player_car.set_touch_boost(pressed)

func _on_joystick_moved(vec: Vector2) -> void:
	if player_car:
		player_car.set_joystick_input(vec)

func _on_joystick_released() -> void:
	if player_car:
		player_car.set_joystick_input(Vector2.ZERO)

func _on_pause_pressed() -> void:
	AudioManager.play_click()
	emit_signal("pause_requested")

func _apply_touch_opacity() -> void:
	if touch_controls:
		touch_controls.modulate.a = GameState.touch_controls_opacity