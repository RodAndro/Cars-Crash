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
@onready var opponent_name_label: Label = get_node_or_null("TopBar/Row/CenterCard/CenterBox/OpponentContainer/RivalText")
@onready var opponent_crowns_label: Label = get_node_or_null("TopBar/Row/CenterCard/CenterBox/OpponentContainer/OpponentCrownsLabel")

@onready var powerup_panel: PanelContainer = $PowerUpPanel
@onready var center_card: PanelContainer = $TopBar/Row/CenterCard
@onready var powerup_icon: TextureRect = $PowerUpPanel/HBox/PowerupIcon
@onready var powerup_bar: ProgressBar = $PowerUpPanel/HBox/PowerupBar
@onready var powerup_label: Label = $PowerUpPanel/HBox/PowerupNameLabel

@onready var pause_btn: TextureButton = get_node_or_null("TopBar/Row/PauseButton")
@onready var touch_controls: Control = $TouchControls
@onready var virtual_joystick: Control = $TouchControls/VirtualJoystick
@onready var fire_btn: TextureButton = $TouchControls/FireButton
@onready var boost_btn: TextureButton = $TouchControls/BoostButton

var player_car: PlayerCar = null
var current_goal: int = 5
var current_car_goal: int = 1
var cars_destroyed_count: int = 0
var is_online: bool = false
var is_endless: bool = false
var opponent_score_labels: Dictionary = {}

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
		virtual_joystick.connect("joystick_moved", Callable(self, "_on_joystick_moved"))
		virtual_joystick.connect("joystick_released", Callable(self, "_on_joystick_released"))
	
	if powerup_panel:
		powerup_panel.visible = false
	if opponent_container:
		opponent_container.visible = false
	center_card.resized.connect(_align_powerup_panel)
	get_viewport().size_changed.connect(_align_powerup_panel)
	call_deferred("_align_powerup_panel")
	
	_apply_touch_opacity()
	GameState.settings_changed.connect(_apply_touch_opacity)

func setup_hud(car: PlayerCar, goal: int, online_mode: bool = false, endless_mode: bool = false, destroy_goal: int = 1) -> void:
	player_car = car
	current_goal = goal
	current_car_goal = destroy_goal
	cars_destroyed_count = 0
	is_online = online_mode
	is_endless = endless_mode
	
	if opponent_container:
		opponent_container.visible = online_mode
	call_deferred("_align_powerup_panel")
	if objective_label:
		if online_mode:
			objective_label.text = "Goal: Outscore Rival!"
		elif endless_mode:
			_update_endless_objective()
		else:
			objective_label.text = "Cars: 0 / " + str(destroy_goal)
			
	if crown_count_label:
		if online_mode or endless_mode:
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

func update_car_destruction(count: int) -> void:
	if is_endless:
		cars_destroyed_count = count
		_update_endless_objective()
	elif objective_label and not is_online:
		objective_label.text = "Cars: " + str(count) + " / " + str(current_car_goal)

func update_endless_high_score(crowns_score: int, cars_score: int) -> void:
	if is_endless and objective_label:
		objective_label.text = "Cars: " + str(cars_destroyed_count) + " | Best: " + str(crowns_score) + "/" + str(cars_score)

func _update_endless_objective() -> void:
	if objective_label:
		objective_label.text = "Cars: " + str(cars_destroyed_count) + " | Best: " + str(GameState.endless_high_score) + "/" + str(GameState.endless_high_cars_destroyed)

func setup_online_players(peer_ids: Array[int], local_peer_id: int, player_names: Dictionary = {}) -> void:
	if not opponent_container:
		return
	opponent_container.visible = true
	opponent_score_labels.clear()
	for child in opponent_container.get_children():
		if child.name.begins_with("GeneratedOpponent"):
			child.queue_free()

	var opponent_ids: Array[int] = []
	for peer_id in peer_ids:
		if peer_id != local_peer_id:
			opponent_ids.append(peer_id)
	opponent_ids.sort()
	if opponent_ids.is_empty():
		return

	if opponent_name_label:
		opponent_name_label.text = str(player_names.get(opponent_ids[0], "Player " + str(opponent_ids[0]))) + ":"
	if opponent_crowns_label:
		opponent_crowns_label.text = "0"
		opponent_score_labels[opponent_ids[0]] = opponent_crowns_label

	for index in range(1, opponent_ids.size()):
		var peer_id: int = opponent_ids[index]
		var separator: Label = Label.new()
		separator.name = "GeneratedOpponentSeparator" + str(peer_id)
		separator.text = "•"
		separator.add_theme_color_override("font_color", Color(0.3, 0.45, 0.65, 1))
		opponent_container.add_child(separator)

		var name_label: Label = Label.new()
		name_label.name = "GeneratedOpponentName" + str(peer_id)
		name_label.text = str(player_names.get(peer_id, "Player " + str(peer_id))) + ":"
		name_label.add_theme_font_size_override("font_size", 15)
		name_label.add_theme_color_override("font_color", Color(1, 0.45, 0.45, 1))
		opponent_container.add_child(name_label)

		var score_label: Label = Label.new()
		score_label.name = "GeneratedOpponentScore" + str(peer_id)
		score_label.text = "0"
		score_label.add_theme_font_size_override("font_size", 18)
		score_label.add_theme_color_override("font_color", Color(1, 0.85, 0.2, 1))
		opponent_container.add_child(score_label)
		opponent_score_labels[peer_id] = score_label

func _align_powerup_panel() -> void:
	if not is_instance_valid(center_card) or not is_instance_valid(powerup_panel):
		return
	var card_center_x: float = center_card.global_position.x + center_card.size.x * 0.5
	var panel_x: float = card_center_x - powerup_panel.size.x * 0.5
	var panel_y: float = center_card.global_position.y + center_card.size.y + 8.0
	powerup_panel.global_position = Vector2(panel_x, panel_y)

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
		if is_online or is_endless:
			crown_count_label.text = str(count)
		else:
			crown_count_label.text = str(count) + " / " + str(current_goal)
	if bounty_label:
		bounty_label.text = "$" + str(bounty)

func update_opponent_crowns(count: int, peer_id: int = 0) -> void:
	var score_label: Label = opponent_score_labels.get(peer_id, opponent_crowns_label) as Label
	if score_label:
		score_label.text = str(count)

func remove_online_player(peer_id: int) -> void:
	var score_label: Label = opponent_score_labels.get(peer_id) as Label
	if score_label:
		score_label.text = "OUT"

func update_timer(time_left: float) -> void:
	if not timer_label:
		return
	var total_secs: int = int(maxf(0.0, time_left))
	var mins: int = total_secs / 60
	var secs: int = total_secs % 60
	timer_label.text = "%02d:%02d" % [mins, secs]
	
	# Urgent visual pulse when under 15 seconds
	if not is_endless and time_left < 15.0 and time_left > 0.0:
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