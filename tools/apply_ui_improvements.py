import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UI_DIR = os.path.join(BASE_DIR, "scenes", "ui")
LEVELS_DIR = os.path.join(BASE_DIR, "scenes", "levels")
SCRIPTS_DIR = os.path.join(BASE_DIR, "scripts")

def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip())
    print("Wrote:", os.path.relpath(path, BASE_DIR))

# ==============================================================================
# 1. Resilient, Container-Based HUD.tscn
# ==============================================================================
hud_tscn = """[gd_scene load_steps=15 format=3]

[ext_resource type="Script" path="res://scripts/HUD.gd" id="1_hud"]
[ext_resource type="Texture2D" path="res://assets/icons/icon_heart.svg" id="2_heart"]
[ext_resource type="Texture2D" path="res://assets/icons/icon_crown.svg" id="3_crown"]
[ext_resource type="Texture2D" path="res://assets/icons/icon_pause.svg" id="4_pause"]
[ext_resource type="PackedScene" path="res://scenes/controls/VirtualJoystick.tscn" id="5_joy"]
[ext_resource type="Texture2D" path="res://assets/icons/btn_boost.svg" id="6_boost"]
[ext_resource type="Texture2D" path="res://assets/icons/btn_fire.svg" id="7_fire"]
[ext_resource type="Texture2D" path="res://assets/icons/icon_nitro.svg" id="8_nitro"]

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_glass_pill"]
bg_color = Color(0.06, 0.09, 0.16, 0.88)
border_width_left = 1
border_width_top = 1
border_width_right = 1
border_width_bottom = 2
border_color = Color(0.25, 0.4, 0.6, 0.6)
corner_radius_top_left = 16
corner_radius_top_right = 16
corner_radius_bottom_right = 16
corner_radius_bottom_left = 16
content_margin_left = 14.0
content_margin_top = 6.0
content_margin_right = 14.0
content_margin_bottom = 6.0
shadow_color = Color(0, 0, 0, 0.35)
shadow_size = 6
shadow_offset = Vector2(0, 2)

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_health_bg"]
bg_color = Color(0.1, 0.14, 0.2, 0.95)
border_width_left = 1
border_width_top = 1
border_width_right = 1
border_width_bottom = 1
border_color = Color(0.2, 0.3, 0.45, 0.8)
corner_radius_top_left = 8
corner_radius_top_right = 8
corner_radius_bottom_right = 8
corner_radius_bottom_left = 8

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_health_fill"]
bg_color = Color(0.18, 0.8, 0.38, 1)
border_width_left = 1
border_width_top = 1
border_width_right = 1
border_width_bottom = 1
border_color = Color(0.4, 0.95, 0.55, 1)
corner_radius_top_left = 8
corner_radius_top_right = 8
corner_radius_bottom_right = 8
corner_radius_bottom_left = 8

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_gold_pill"]
bg_color = Color(0.08, 0.11, 0.18, 0.9)
border_width_left = 1
border_width_top = 1
border_width_right = 1
border_width_bottom = 2
border_color = Color(0.9, 0.7, 0.2, 0.8)
corner_radius_top_left = 16
corner_radius_top_right = 16
corner_radius_bottom_right = 16
corner_radius_bottom_left = 16
content_margin_left = 18.0
content_margin_top = 6.0
content_margin_right = 18.0
content_margin_bottom = 6.0
shadow_color = Color(0, 0, 0, 0.4)
shadow_size = 6
shadow_offset = Vector2(0, 2)

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_powerup"]
bg_color = Color(0.08, 0.12, 0.2, 0.92)
border_width_left = 2
border_width_top = 2
border_width_right = 2
border_width_bottom = 2
border_color = Color(0.95, 0.65, 0.15, 0.9)
corner_radius_top_left = 14
corner_radius_top_right = 14
corner_radius_bottom_right = 14
corner_radius_bottom_left = 14
content_margin_left = 14.0
content_margin_top = 6.0
content_margin_right = 14.0
content_margin_bottom = 6.0
shadow_color = Color(0, 0, 0, 0.4)
shadow_size = 8

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_powerup_bar"]
bg_color = Color(0.95, 0.65, 0.15, 1)
corner_radius_top_left = 4
corner_radius_top_right = 4
corner_radius_bottom_right = 4
corner_radius_bottom_left = 4

[node name="HUD" type="CanvasLayer"]
script = ExtResource("1_hud")

[node name="TopBar" type="MarginContainer" parent="."]
anchors_preset = 10
anchor_right = 1.0
offset_bottom = 76.0
grow_horizontal = 2
theme_override_constants/margin_left = 20
theme_override_constants/margin_top = 14
theme_override_constants/margin_right = 20
theme_override_constants/margin_bottom = 8

[node name="Row" type="HBoxContainer" parent="TopBar"]
layout_mode = 2
theme_override_constants/separation = 12

[node name="HealthCard" type="PanelContainer" parent="TopBar/Row"]
layout_mode = 2
size_flags_vertical = 4
theme_override_styles/panel = SubResource("StyleBoxFlat_glass_pill")

[node name="HealthContainer" type="HBoxContainer" parent="TopBar/Row/HealthCard"]
layout_mode = 2
theme_override_constants/separation = 10

[node name="HeartIcon" type="TextureRect" parent="TopBar/Row/HealthCard/HealthContainer"]
custom_minimum_size = Vector2(28, 28)
layout_mode = 2
size_flags_vertical = 4
texture = ExtResource("2_heart")
expand_mode = 1

[node name="HealthBar" type="ProgressBar" parent="TopBar/Row/HealthCard/HealthContainer"]
custom_minimum_size = Vector2(140, 20)
layout_mode = 2
size_flags_vertical = 4
theme_override_styles/background = SubResource("StyleBoxFlat_health_bg")
theme_override_styles/fill = SubResource("StyleBoxFlat_health_fill")
value = 100.0
show_percentage = false

[node name="LeftSpacer" type="Control" parent="TopBar/Row"]
layout_mode = 2
size_flags_horizontal = 3

[node name="CenterCard" type="PanelContainer" parent="TopBar/Row"]
layout_mode = 2
size_flags_vertical = 4
theme_override_styles/panel = SubResource("StyleBoxFlat_gold_pill")

[node name="CenterBox" type="HBoxContainer" parent="TopBar/Row/CenterCard"]
layout_mode = 2
theme_override_constants/separation = 14

[node name="ObjectiveLabel" type="Label" parent="TopBar/Row/CenterCard/CenterBox"]
layout_mode = 2
theme_override_colors/font_color = Color(0.65, 0.8, 1, 1)
theme_override_font_sizes/font_size = 15
text = "Goal: 5"
vertical_alignment = 1

[node name="Div1" type="Label" parent="TopBar/Row/CenterCard/CenterBox"]
layout_mode = 2
theme_override_colors/font_color = Color(0.3, 0.45, 0.65, 1)
text = "•"
vertical_alignment = 1

[node name="CrownContainer" type="HBoxContainer" parent="TopBar/Row/CenterCard/CenterBox"]
layout_mode = 2
theme_override_constants/separation = 6

[node name="CrownIcon" type="TextureRect" parent="TopBar/Row/CenterCard/CenterBox/CrownContainer"]
custom_minimum_size = Vector2(28, 28)
layout_mode = 2
size_flags_vertical = 4
texture = ExtResource("3_crown")
expand_mode = 1

[node name="CrownCountLabel" type="Label" parent="TopBar/Row/CenterCard/CenterBox/CrownContainer"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 0.9, 0.25, 1)
theme_override_font_sizes/font_size = 22
text = "0 / 5"
vertical_alignment = 1

[node name="Div2" type="Label" parent="TopBar/Row/CenterCard/CenterBox"]
layout_mode = 2
theme_override_colors/font_color = Color(0.3, 0.45, 0.65, 1)
text = "•"
vertical_alignment = 1

[node name="BountyContainer" type="HBoxContainer" parent="TopBar/Row/CenterCard/CenterBox"]
layout_mode = 2

[node name="BountyLabel" type="Label" parent="TopBar/Row/CenterCard/CenterBox/BountyContainer"]
layout_mode = 2
theme_override_colors/font_color = Color(0.35, 0.95, 0.5, 1)
theme_override_font_sizes/font_size = 18
text = "$0"
vertical_alignment = 1

[node name="OpponentContainer" type="HBoxContainer" parent="TopBar/Row/CenterCard/CenterBox"]
visible = false
layout_mode = 2
theme_override_constants/separation = 6

[node name="Div3" type="Label" parent="TopBar/Row/CenterCard/CenterBox/OpponentContainer"]
layout_mode = 2
theme_override_colors/font_color = Color(0.3, 0.45, 0.65, 1)
text = "•"

[node name="RivalText" type="Label" parent="TopBar/Row/CenterCard/CenterBox/OpponentContainer"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 0.45, 0.45, 1)
theme_override_font_sizes/font_size = 15
text = "Rival:"

[node name="OpponentCrownsLabel" type="Label" parent="TopBar/Row/CenterCard/CenterBox/OpponentContainer"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 0.85, 0.2, 1)
theme_override_font_sizes/font_size = 18
text = "0"

[node name="RightSpacer" type="Control" parent="TopBar/Row"]
layout_mode = 2
size_flags_horizontal = 3

[node name="TimerCard" type="PanelContainer" parent="TopBar/Row"]
layout_mode = 2
size_flags_vertical = 4
theme_override_styles/panel = SubResource("StyleBoxFlat_glass_pill")

[node name="TimerContainer" type="HBoxContainer" parent="TopBar/Row/TimerCard"]
layout_mode = 2
theme_override_constants/separation = 8

[node name="TimerLabel" type="Label" parent="TopBar/Row/TimerCard/TimerContainer"]
custom_minimum_size = Vector2(74, 0)
layout_mode = 2
theme_override_colors/font_color = Color(1, 1, 1, 1)
theme_override_font_sizes/font_size = 22
text = "01:30"
horizontal_alignment = 1
vertical_alignment = 1

[node name="PauseButton" type="TextureButton" parent="TopBar/Row"]
custom_minimum_size = Vector2(44, 44)
layout_mode = 2
size_flags_vertical = 4
texture_normal = ExtResource("4_pause")
ignore_texture_size = true
stretch_mode = 5

[node name="PowerUpPanel" type="PanelContainer" parent="."]
visible = false
anchors_preset = 5
anchor_left = 0.5
anchor_right = 0.5
offset_left = -110.0
offset_top = 80.0
offset_right = 110.0
offset_bottom = 120.0
grow_horizontal = 2
theme_override_styles/panel = SubResource("StyleBoxFlat_powerup")

[node name="HBox" type="HBoxContainer" parent="PowerUpPanel"]
layout_mode = 2
theme_override_constants/separation = 10

[node name="PowerupIcon" type="TextureRect" parent="PowerUpPanel/HBox"]
custom_minimum_size = Vector2(26, 26)
layout_mode = 2
size_flags_vertical = 4
texture = ExtResource("8_nitro")
expand_mode = 1

[node name="PowerupNameLabel" type="Label" parent="PowerUpPanel/HBox"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 0.9, 0.4, 1)
theme_override_font_sizes/font_size = 14
text = "NITRO BOOST"

[node name="PowerupBar" type="ProgressBar" parent="PowerUpPanel/HBox"]
custom_minimum_size = Vector2(60, 12)
layout_mode = 2
size_flags_vertical = 4
theme_override_styles/fill = SubResource("StyleBoxFlat_powerup_bar")
max_value = 8.0
value = 8.0
show_percentage = false

[node name="TouchControls" type="Control" parent="."]
layout_mode = 3
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
mouse_filter = 2

[node name="VirtualJoystick" parent="TouchControls" instance=ExtResource("5_joy")]
layout_mode = 1
anchors_preset = 2
anchor_top = 1.0
anchor_bottom = 1.0
offset_left = 36.0
offset_top = -216.0
offset_right = 216.0
offset_bottom = -36.0
grow_vertical = 0

[node name="ActionControls" type="Control" parent="TouchControls"]
layout_mode = 1
anchors_preset = 3
anchor_left = 1.0
anchor_top = 1.0
anchor_right = 1.0
anchor_bottom = 1.0
offset_left = -260.0
offset_top = -220.0
offset_right = -20.0
offset_bottom = -20.0
grow_horizontal = 0
grow_vertical = 0
mouse_filter = 2

[node name="BoostButton" type="TextureButton" parent="TouchControls"]
layout_mode = 1
anchors_preset = 3
anchor_left = 1.0
anchor_top = 1.0
anchor_right = 1.0
anchor_bottom = 1.0
offset_left = -230.0
offset_top = -140.0
offset_right = -140.0
offset_bottom = -50.0
grow_horizontal = 0
grow_vertical = 0
texture_normal = ExtResource("6_boost")
ignore_texture_size = true
stretch_mode = 5

[node name="FireButton" type="TextureButton" parent="TouchControls"]
layout_mode = 1
anchors_preset = 3
anchor_left = 1.0
anchor_top = 1.0
anchor_right = 1.0
anchor_bottom = 1.0
offset_left = -125.0
offset_top = -185.0
offset_right = -25.0
offset_bottom = -85.0
grow_horizontal = 0
grow_vertical = 0
texture_normal = ExtResource("7_fire")
ignore_texture_size = true
stretch_mode = 5
"""

# ==============================================================================
# 2. Resilient scripts/HUD.gd (Connecting safely to the improved container hierarchy)
# ==============================================================================
hud_gd = """extends CanvasLayer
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
"""

# ==============================================================================
# 3. Fixed and Beautified ModeSelect.tscn
# ==============================================================================
mode_select_tscn = """[gd_scene load_steps=7 format=3]

[ext_resource type="Script" path="res://scripts/ModeSelect.gd" id="1_mode"]

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_card_offline"]
bg_color = Color(0.08, 0.12, 0.2, 0.94)
border_width_left = 2
border_width_top = 2
border_width_right = 2
border_width_bottom = 4
border_color = Color(0.14, 0.55, 0.95, 0.7)
corner_radius_top_left = 20
corner_radius_top_right = 20
corner_radius_bottom_right = 20
corner_radius_bottom_left = 20
content_margin_left = 28.0
content_margin_top = 26.0
content_margin_right = 28.0
content_margin_bottom = 26.0
shadow_color = Color(0, 0, 0, 0.45)
shadow_size = 12
shadow_offset = Vector2(0, 4)

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_card_online"]
bg_color = Color(0.08, 0.12, 0.2, 0.94)
border_width_left = 2
border_width_top = 2
border_width_right = 2
border_width_bottom = 4
border_color = Color(0.95, 0.6, 0.15, 0.7)
corner_radius_top_left = 20
corner_radius_top_right = 20
corner_radius_bottom_right = 20
corner_radius_bottom_left = 20
content_margin_left = 28.0
content_margin_top = 26.0
content_margin_right = 28.0
content_margin_bottom = 26.0
shadow_color = Color(0, 0, 0, 0.45)
shadow_size = 12
shadow_offset = Vector2(0, 4)

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_btn_blue"]
bg_color = Color(0.08, 0.48, 0.88, 1)
border_width_left = 2
border_width_top = 2
border_width_right = 2
border_width_bottom = 4
border_color = Color(0.4, 0.8, 1, 1)
corner_radius_top_left = 12
corner_radius_top_right = 12
corner_radius_bottom_right = 12
corner_radius_bottom_left = 12

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_btn_gold"]
bg_color = Color(0.85, 0.5, 0.1, 1)
border_width_left = 2
border_width_top = 2
border_width_right = 2
border_width_bottom = 4
border_color = Color(1, 0.8, 0.3, 1)
corner_radius_top_left = 12
corner_radius_top_right = 12
corner_radius_bottom_right = 12
corner_radius_bottom_left = 12

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_back"]
bg_color = Color(0.1, 0.15, 0.24, 0.9)
border_width_left = 1
border_width_top = 1
border_width_right = 1
border_width_bottom = 3
border_color = Color(0.25, 0.35, 0.5, 0.8)
corner_radius_top_left = 12
corner_radius_top_right = 12
corner_radius_bottom_right = 12
corner_radius_bottom_left = 12

[node name="ModeSelect" type="Control"]
layout_mode = 3
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
script = ExtResource("1_mode")

[node name="Background" type="ColorRect" parent="."]
layout_mode = 1
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
color = Color(0.05, 0.07, 0.13, 1)

[node name="HeaderBox" type="VBoxContainer" parent="."]
layout_mode = 1
anchors_preset = 5
anchor_left = 0.5
anchor_right = 0.5
offset_left = -300.0
offset_top = 34.0
offset_right = 300.0
offset_bottom = 90.0
grow_horizontal = 2
theme_override_constants/separation = 4

[node name="HeaderLabel" type="Label" parent="HeaderBox"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 0.88, 0.25, 1)
theme_override_colors/font_outline_color = Color(0.35, 0.2, 0.05, 1)
theme_override_constants/outline_size = 3
theme_override_font_sizes/font_size = 34
text = "SELECT BATTLE MODE"
horizontal_alignment = 1

[node name="ModeContainer" type="HBoxContainer" parent="."]
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -460.0
offset_top = -140.0
offset_right = 460.0
offset_bottom = 170.0
grow_horizontal = 2
grow_vertical = 2
theme_override_constants/separation = 36
alignment = 1

[node name="OfflineCard" type="PanelContainer" parent="ModeContainer"]
custom_minimum_size = Vector2(420, 0)
layout_mode = 2
theme_override_styles/panel = SubResource("StyleBoxFlat_card_offline")

[node name="VBox" type="VBoxContainer" parent="ModeContainer/OfflineCard"]
layout_mode = 2
theme_override_constants/separation = 16

[node name="Tag" type="Label" parent="ModeContainer/OfflineCard/VBox"]
layout_mode = 2
theme_override_colors/font_color = Color(0.4, 0.8, 1, 1)
theme_override_font_sizes/font_size = 14
text = "SINGLE PLAYER • OFFLINE"

[node name="Title" type="Label" parent="ModeContainer/OfflineCard/VBox"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 1, 1, 1)
theme_override_font_sizes/font_size = 26
text = "CAMPAIGN SHOWDOWN"

[node name="Desc" type="Label" parent="ModeContainer/OfflineCard/VBox"]
layout_mode = 2
size_flags_vertical = 3
theme_override_colors/font_color = Color(0.7, 0.8, 0.92, 1)
theme_override_font_sizes/font_size = 15
text = "Conquer 5 progressively challenging arenas against AI combatants. Earn up to 15 Stars!

Works 100% offline in Airplane Mode."
autowrap_mode = 3

[node name="OfflineButton" type="Button" parent="ModeContainer/OfflineCard/VBox"]
custom_minimum_size = Vector2(0, 56)
layout_mode = 2
theme_override_font_sizes/font_size = 20
theme_override_styles/normal = SubResource("StyleBoxFlat_btn_blue")
text = "ENTER CAMPAIGN"

[node name="OnlineCard" type="PanelContainer" parent="ModeContainer"]
custom_minimum_size = Vector2(420, 0)
layout_mode = 2
theme_override_styles/panel = SubResource("StyleBoxFlat_card_online")

[node name="VBox" type="VBoxContainer" parent="ModeContainer/OnlineCard"]
layout_mode = 2
theme_override_constants/separation = 16

[node name="Tag" type="Label" parent="ModeContainer/OnlineCard/VBox"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 0.7, 0.3, 1)
theme_override_font_sizes/font_size = 14
text = "LOCAL 2-PLAYER • WI-FI"

[node name="Title" type="Label" parent="ModeContainer/OnlineCard/VBox"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 1, 1, 1)
theme_override_font_sizes/font_size = 26
text = "WI-FI MULTIPLAYER"

[node name="Desc" type="Label" parent="ModeContainer/OnlineCard/VBox"]
layout_mode = 2
size_flags_vertical = 3
theme_override_colors/font_color = Color(0.7, 0.8, 0.92, 1)
theme_override_font_sizes/font_size = 15
text = "Compete real-time against a rival phone connected to the same Wi-Fi.

Synchronized 90-second crown rush arena match!"
autowrap_mode = 3

[node name="OnlineButton" type="Button" parent="ModeContainer/OnlineCard/VBox"]
custom_minimum_size = Vector2(0, 56)
layout_mode = 2
theme_override_font_sizes/font_size = 20
theme_override_styles/normal = SubResource("StyleBoxFlat_btn_gold")
text = "OPEN WI-FI LOBBY"

[node name="BackButton" type="Button" parent="."]
custom_minimum_size = Vector2(130, 46)
layout_mode = 1
anchors_preset = 2
anchor_top = 1.0
anchor_bottom = 1.0
offset_left = 36.0
offset_top = -74.0
offset_right = 166.0
offset_bottom = -28.0
grow_vertical = 0
theme_override_font_sizes/font_size = 17
theme_override_styles/normal = SubResource("StyleBoxFlat_back")
text = "◀  BACK"
"""

# ==============================================================================
# 4. Fixed and Beautiful LevelSelect.tscn
# ==============================================================================
level_select_tscn = """[gd_scene load_steps=10 format=3]

[ext_resource type="Script" path="res://scripts/LevelSelect.gd" id="1_lselect"]
[ext_resource type="Texture2D" path="res://assets/icons/icon_star_filled.svg" id="2_sfill"]
[ext_resource type="Texture2D" path="res://assets/icons/icon_star_empty.svg" id="3_sempty"]
[ext_resource type="Texture2D" path="res://assets/icons/icon_lock.svg" id="4_lock"]

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_card_normal"]
bg_color = Color(0.08, 0.12, 0.2, 0.92)
border_width_left = 2
border_width_top = 2
border_width_right = 2
border_width_bottom = 4
border_color = Color(0.2, 0.35, 0.55, 0.7)
corner_radius_top_left = 16
corner_radius_top_right = 16
corner_radius_bottom_right = 16
corner_radius_bottom_left = 16
shadow_color = Color(0, 0, 0, 0.4)
shadow_size = 6

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_panel_info"]
bg_color = Color(0.07, 0.1, 0.17, 0.96)
border_width_left = 2
border_width_top = 2
border_width_right = 2
border_width_bottom = 3
border_color = Color(0.14, 0.55, 0.95, 0.6)
corner_radius_top_left = 18
corner_radius_top_right = 18
corner_radius_bottom_right = 18
corner_radius_bottom_left = 18
content_margin_left = 26.0
content_margin_top = 20.0
content_margin_right = 26.0
content_margin_bottom = 20.0
shadow_color = Color(0, 0, 0, 0.45)
shadow_size = 10

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_start_btn"]
bg_color = Color(0.12, 0.65, 0.32, 1)
border_width_left = 2
border_width_top = 2
border_width_right = 2
border_width_bottom = 4
border_color = Color(0.4, 0.95, 0.55, 1)
corner_radius_top_left = 14
corner_radius_top_right = 14
corner_radius_bottom_right = 14
corner_radius_bottom_left = 14
shadow_color = Color(0, 0, 0, 0.4)
shadow_size = 8
shadow_offset = Vector2(0, 3)

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_back"]
bg_color = Color(0.1, 0.15, 0.24, 0.9)
border_width_left = 1
border_width_top = 1
border_width_right = 1
border_width_bottom = 3
border_color = Color(0.25, 0.35, 0.5, 0.8)
corner_radius_top_left = 12
corner_radius_top_right = 12
corner_radius_bottom_right = 12
corner_radius_bottom_left = 12

[node name="LevelSelect" type="Control"]
layout_mode = 3
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
script = ExtResource("1_lselect")

[node name="Background" type="ColorRect" parent="."]
layout_mode = 1
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
color = Color(0.05, 0.07, 0.13, 1)

[node name="HeaderLabel" type="Label" parent="."]
layout_mode = 1
anchors_preset = 5
anchor_left = 0.5
anchor_right = 0.5
offset_left = -250.0
offset_top = 20.0
offset_right = 250.0
offset_bottom = 60.0
grow_horizontal = 2
theme_override_colors/font_color = Color(1, 0.88, 0.25, 1)
theme_override_colors/font_outline_color = Color(0.35, 0.2, 0.05, 1)
theme_override_constants/outline_size = 3
theme_override_font_sizes/font_size = 32
text = "CAMPAIGN ARENAS"
horizontal_alignment = 1

[node name="LevelCardsScroll" type="ScrollContainer" parent="."]
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -580.0
offset_top = -260.0
offset_right = 580.0
offset_bottom = -90.0
grow_horizontal = 2
grow_vertical = 2
vertical_scroll_mode = 0

[node name="LevelCardsContainer" type="HBoxContainer" parent="LevelCardsScroll"]
layout_mode = 2
size_flags_horizontal = 3
theme_override_constants/separation = 16
alignment = 1

[node name="LevelCard1" type="Button" parent="LevelCardsScroll/LevelCardsContainer"]
custom_minimum_size = Vector2(215, 150)
layout_mode = 2
theme_override_styles/normal = SubResource("StyleBoxFlat_card_normal")
text = "LEVEL 1\nTraining Arena"

[node name="LockIcon" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard1"]
visible = false
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -22.0
offset_top = -22.0
offset_right = 22.0
offset_bottom = 22.0
grow_horizontal = 2
grow_vertical = 2
texture = ExtResource("4_lock")
expand_mode = 1

[node name="StarsBox" type="HBoxContainer" parent="LevelCardsScroll/LevelCardsContainer/LevelCard1"]
layout_mode = 1
anchors_preset = 7
anchor_left = 0.5
anchor_top = 1.0
anchor_right = 0.5
anchor_bottom = 1.0
offset_left = -46.0
offset_top = -30.0
offset_right = 46.0
offset_bottom = -8.0
grow_horizontal = 2
grow_vertical = 0
alignment = 1

[node name="Star1" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard1/StarsBox"]
custom_minimum_size = Vector2(22, 22)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="Star2" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard1/StarsBox"]
custom_minimum_size = Vector2(22, 22)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="Star3" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard1/StarsBox"]
custom_minimum_size = Vector2(22, 22)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="LevelCard2" type="Button" parent="LevelCardsScroll/LevelCardsContainer"]
custom_minimum_size = Vector2(215, 150)
layout_mode = 2
theme_override_styles/normal = SubResource("StyleBoxFlat_card_normal")
text = "LEVEL 2\nDesert Clash"

[node name="LockIcon" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard2"]
visible = false
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -22.0
offset_top = -22.0
offset_right = 22.0
offset_bottom = 22.0
grow_horizontal = 2
grow_vertical = 2
texture = ExtResource("4_lock")
expand_mode = 1

[node name="StarsBox" type="HBoxContainer" parent="LevelCardsScroll/LevelCardsContainer/LevelCard2"]
layout_mode = 1
anchors_preset = 7
anchor_left = 0.5
anchor_top = 1.0
anchor_right = 0.5
anchor_bottom = 1.0
offset_left = -46.0
offset_top = -30.0
offset_right = 46.0
offset_bottom = -8.0
grow_horizontal = 2
grow_vertical = 0
alignment = 1

[node name="Star1" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard2/StarsBox"]
custom_minimum_size = Vector2(22, 22)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="Star2" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard2/StarsBox"]
custom_minimum_size = Vector2(22, 22)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="Star3" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard2/StarsBox"]
custom_minimum_size = Vector2(22, 22)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="LevelCard3" type="Button" parent="LevelCardsScroll/LevelCardsContainer"]
custom_minimum_size = Vector2(215, 150)
layout_mode = 2
theme_override_styles/normal = SubResource("StyleBoxFlat_card_normal")
text = "LEVEL 3\nNeon Streets"

[node name="LockIcon" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard3"]
visible = false
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -22.0
offset_top = -22.0
offset_right = 22.0
offset_bottom = 22.0
grow_horizontal = 2
grow_vertical = 2
texture = ExtResource("4_lock")
expand_mode = 1

[node name="StarsBox" type="HBoxContainer" parent="LevelCardsScroll/LevelCardsContainer/LevelCard3"]
layout_mode = 1
anchors_preset = 7
anchor_left = 0.5
anchor_top = 1.0
anchor_right = 0.5
anchor_bottom = 1.0
offset_left = -46.0
offset_top = -30.0
offset_right = 46.0
offset_bottom = -8.0
grow_horizontal = 2
grow_vertical = 0
alignment = 1

[node name="Star1" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard3/StarsBox"]
custom_minimum_size = Vector2(22, 22)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="Star2" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard3/StarsBox"]
custom_minimum_size = Vector2(22, 22)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="Star3" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard3/StarsBox"]
custom_minimum_size = Vector2(22, 22)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="LevelCard4" type="Button" parent="LevelCardsScroll/LevelCardsContainer"]
custom_minimum_size = Vector2(215, 150)
layout_mode = 2
theme_override_styles/normal = SubResource("StyleBoxFlat_card_normal")
text = "LEVEL 4\nJunkyard Battle"

[node name="LockIcon" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard4"]
visible = false
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -22.0
offset_top = -22.0
offset_right = 22.0
offset_bottom = 22.0
grow_horizontal = 2
grow_vertical = 2
texture = ExtResource("4_lock")
expand_mode = 1

[node name="StarsBox" type="HBoxContainer" parent="LevelCardsScroll/LevelCardsContainer/LevelCard4"]
layout_mode = 1
anchors_preset = 7
anchor_left = 0.5
anchor_top = 1.0
anchor_right = 0.5
anchor_bottom = 1.0
offset_left = -46.0
offset_top = -30.0
offset_right = 46.0
offset_bottom = -8.0
grow_horizontal = 2
grow_vertical = 0
alignment = 1

[node name="Star1" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard4/StarsBox"]
custom_minimum_size = Vector2(22, 22)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="Star2" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard4/StarsBox"]
custom_minimum_size = Vector2(22, 22)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="Star3" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard4/StarsBox"]
custom_minimum_size = Vector2(22, 22)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="LevelCard5" type="Button" parent="LevelCardsScroll/LevelCardsContainer"]
custom_minimum_size = Vector2(215, 150)
layout_mode = 2
theme_override_styles/normal = SubResource("StyleBoxFlat_card_normal")
text = "LEVEL 5\nChampion Arena"

[node name="LockIcon" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard5"]
visible = false
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -22.0
offset_top = -22.0
offset_right = 22.0
offset_bottom = 22.0
grow_horizontal = 2
grow_vertical = 2
texture = ExtResource("4_lock")
expand_mode = 1

[node name="StarsBox" type="HBoxContainer" parent="LevelCardsScroll/LevelCardsContainer/LevelCard5"]
layout_mode = 1
anchors_preset = 7
anchor_left = 0.5
anchor_top = 1.0
anchor_right = 0.5
anchor_bottom = 1.0
offset_left = -46.0
offset_top = -30.0
offset_right = 46.0
offset_bottom = -8.0
grow_horizontal = 2
grow_vertical = 0
alignment = 1

[node name="Star1" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard5/StarsBox"]
custom_minimum_size = Vector2(22, 22)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="Star2" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard5/StarsBox"]
custom_minimum_size = Vector2(22, 22)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="Star3" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard5/StarsBox"]
custom_minimum_size = Vector2(22, 22)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="InfoPanel" type="PanelContainer" parent="."]
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -460.0
offset_top = -70.0
offset_right = 460.0
offset_bottom = 240.0
grow_horizontal = 2
grow_vertical = 2
theme_override_styles/panel = SubResource("StyleBoxFlat_panel_info")

[node name="VBox" type="VBoxContainer" parent="InfoPanel"]
layout_mode = 2
theme_override_constants/separation = 14

[node name="HeaderRow" type="HBoxContainer" parent="InfoPanel/VBox"]
layout_mode = 2

[node name="LevelTitle" type="Label" parent="InfoPanel/VBox/HeaderRow"]
layout_mode = 2
size_flags_horizontal = 3
theme_override_colors/font_color = Color(1, 0.88, 0.25, 1)
theme_override_font_sizes/font_size = 24
text = "LEVEL 1: Training Arena"

[node name="DiffValue" type="Label" parent="InfoPanel/VBox/HeaderRow"]
layout_mode = 2
theme_override_colors/font_color = Color(0.35, 0.95, 0.5, 1)
theme_override_font_sizes/font_size = 18
text = "Difficulty: Easy"

[node name="LevelDesc" type="Label" parent="InfoPanel/VBox"]
layout_mode = 2
theme_override_colors/font_color = Color(0.8, 0.88, 0.98, 1)
theme_override_font_sizes/font_size = 15
text = "Master basic controls, collect 5 crowns, and take down rival cars."
autowrap_mode = 3

[node name="StatsGrid" type="GridContainer" parent="InfoPanel/VBox"]
layout_mode = 2
theme_override_constants/h_separation = 24
theme_override_constants/v_separation = 6
columns = 4

[node name="GoalTitle" type="Label" parent="InfoPanel/VBox/StatsGrid"]
layout_mode = 2
theme_override_colors/font_color = Color(0.5, 0.65, 0.8, 1)
text = "Crown Goal:"

[node name="GoalValue" type="Label" parent="InfoPanel/VBox/StatsGrid"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 0.9, 0.3, 1)
text = "5 Crowns"

[node name="TimeTitle" type="Label" parent="InfoPanel/VBox/StatsGrid"]
layout_mode = 2
theme_override_colors/font_color = Color(0.5, 0.65, 0.8, 1)
text = "Time Limit:"

[node name="TimeValue" type="Label" parent="InfoPanel/VBox/StatsGrid"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 1, 1, 1)
text = "90 Seconds"

[node name="EnemiesTitle" type="Label" parent="InfoPanel/VBox/StatsGrid"]
layout_mode = 2
theme_override_colors/font_color = Color(0.5, 0.65, 0.8, 1)
text = "Rivals:"

[node name="EnemiesValue" type="Label" parent="InfoPanel/VBox/StatsGrid"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 0.45, 0.45, 1)
text = "1 Vehicle"

[node name="DiffTitle" type="Label" parent="InfoPanel/VBox/StatsGrid"]
layout_mode = 2
theme_override_colors/font_color = Color(0.5, 0.65, 0.8, 1)
text = "Hazard:"

[node name="HazardValue" type="Label" parent="InfoPanel/VBox/StatsGrid"]
layout_mode = 2
theme_override_colors/font_color = Color(0.4, 0.8, 1, 1)
text = "None"

[node name="Spacer" type="Control" parent="InfoPanel/VBox"]
layout_mode = 2
size_flags_vertical = 3

[node name="StartBattleButton" type="Button" parent="InfoPanel/VBox"]
custom_minimum_size = Vector2(280, 54)
layout_mode = 2
size_flags_horizontal = 4
theme_override_colors/font_color = Color(1, 1, 1, 1)
theme_override_font_sizes/font_size = 22
theme_override_styles/normal = SubResource("StyleBoxFlat_start_btn")
text = "▶  START BATTLE"

[node name="BackButton" type="Button" parent="."]
custom_minimum_size = Vector2(130, 46)
layout_mode = 1
anchors_preset = 2
anchor_top = 1.0
anchor_bottom = 1.0
offset_left = 36.0
offset_top = -74.0
offset_right = 166.0
offset_bottom = -28.0
grow_vertical = 0
theme_override_font_sizes/font_size = 17
theme_override_styles/normal = SubResource("StyleBoxFlat_back")
text = "◀  BACK"
"""

write_file(os.path.join(UI_DIR, "HUD.tscn"), hud_tscn)
write_file(os.path.join(SCRIPTS_DIR, "HUD.gd"), hud_gd)
write_file(os.path.join(UI_DIR, "ModeSelect.tscn"), mode_select_tscn)
write_file(os.path.join(UI_DIR, "LevelSelect.tscn"), level_select_tscn)

print("HUD, ModeSelect, and LevelSelect successfully rebuilt with responsive containers!")
