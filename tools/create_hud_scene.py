import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

hud_tscn = """[gd_scene load_steps=12 format=3]

[ext_resource type="Script" path="res://scripts/HUD.gd" id="1_hud"]
[ext_resource type="Texture2D" path="res://assets/icons/icon_heart.svg" id="2_heart"]
[ext_resource type="Texture2D" path="res://assets/icons/icon_crown.svg" id="3_crown"]
[ext_resource type="Texture2D" path="res://assets/icons/icon_pause.svg" id="4_pause"]
[ext_resource type="PackedScene" path="res://scenes/controls/VirtualJoystick.tscn" id="5_joy"]
[ext_resource type="Texture2D" path="res://assets/icons/btn_boost.svg" id="6_boost"]
[ext_resource type="Texture2D" path="res://assets/icons/btn_fire.svg" id="7_fire"]
[ext_resource type="Texture2D" path="res://assets/icons/icon_nitro.svg" id="8_nitro"]

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_health_bg"]
bg_color = Color(0.12, 0.16, 0.22, 0.85)
corner_radius_top_left = 6
corner_radius_top_right = 6
corner_radius_bottom_right = 6
corner_radius_bottom_left = 6

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_health_fill"]
bg_color = Color(0.2, 0.8, 0.35, 1)
corner_radius_top_left = 6
corner_radius_top_right = 6
corner_radius_bottom_right = 6
corner_radius_bottom_left = 6

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_panel"]
bg_color = Color(0.08, 0.11, 0.17, 0.8)
corner_radius_top_left = 8
corner_radius_top_right = 8
corner_radius_bottom_right = 8
corner_radius_bottom_left = 8
content_margin_left = 12.0
content_margin_top = 6.0
content_margin_right = 12.0
content_margin_bottom = 6.0

[node name="HUD" type="CanvasLayer"]
script = ExtResource("1_hud")

[node name="TopBar" type="Control" parent="."]
layout_mode = 3
anchors_preset = 10
anchor_right = 1.0
offset_bottom = 70.0
grow_horizontal = 2

[node name="HealthContainer" type="HBoxContainer" parent="TopBar"]
layout_mode = 1
offset_left = 24.0
offset_top = 18.0
offset_right = 260.0
offset_bottom = 54.0
theme_override_constants/separation = 8

[node name="HeartIcon" type="TextureRect" parent="TopBar/HealthContainer"]
custom_minimum_size = Vector2(32, 32)
layout_mode = 2
texture = ExtResource("2_heart")
expand_mode = 1

[node name="HealthBar" type="ProgressBar" parent="TopBar/HealthContainer"]
custom_minimum_size = Vector2(170, 24)
layout_mode = 2
size_flags_vertical = 4
theme_override_styles/background = SubResource("StyleBoxFlat_health_bg")
theme_override_styles/fill = SubResource("StyleBoxFlat_health_fill")
value = 100.0
show_percentage = false

[node name="ObjectiveLabel" type="Label" parent="TopBar"]
layout_mode = 1
anchors_preset = 5
anchor_left = 0.5
anchor_right = 0.5
offset_left = -300.0
offset_top = 12.0
offset_right = -80.0
offset_bottom = 36.0
grow_horizontal = 2
theme_override_font_sizes/font_size = 16
theme_override_colors/font_color = Color(0.7, 0.8, 0.95, 1)
text = "Goal: 5 Crowns"
vertical_alignment = 1

[node name="CrownContainer" type="HBoxContainer" parent="TopBar"]
layout_mode = 1
anchors_preset = 5
anchor_left = 0.5
anchor_right = 0.5
offset_left = -60.0
offset_top = 10.0
offset_right = 80.0
offset_bottom = 54.0
grow_horizontal = 2
theme_override_constants/separation = 8

[node name="CrownIcon" type="TextureRect" parent="TopBar/CrownContainer"]
custom_minimum_size = Vector2(36, 36)
layout_mode = 2
texture = ExtResource("3_crown")
expand_mode = 1

[node name="CrownCountLabel" type="Label" parent="TopBar/CrownContainer"]
layout_mode = 2
theme_override_font_sizes/font_size = 26
theme_override_colors/font_color = Color(1, 0.9, 0.2, 1)
text = "0 / 5"
vertical_alignment = 1

[node name="BountyContainer" type="HBoxContainer" parent="TopBar"]
layout_mode = 1
anchors_preset = 5
anchor_left = 0.5
anchor_right = 0.5
offset_left = 100.0
offset_top = 16.0
offset_right = 260.0
offset_bottom = 50.0
grow_horizontal = 2

[node name="BountyLabel" type="Label" parent="TopBar/BountyContainer"]
layout_mode = 2
theme_override_font_sizes/font_size = 20
theme_override_colors/font_color = Color(0.3, 0.9, 0.4, 1)
text = "Bounty: $0"
vertical_alignment = 1

[node name="TimerContainer" type="HBoxContainer" parent="TopBar"]
layout_mode = 1
anchors_preset = 1
anchor_left = 1.0
anchor_right = 1.0
offset_left = -250.0
offset_top = 14.0
offset_right = -110.0
offset_bottom = 54.0
grow_horizontal = 0
alignment = 2

[node name="TimerLabel" type="Label" parent="TopBar/TimerContainer"]
layout_mode = 2
theme_override_font_sizes/font_size = 28
theme_override_colors/font_color = Color(1, 1, 1, 1)
text = "01:30"
horizontal_alignment = 2
vertical_alignment = 1

[node name="OpponentContainer" type="HBoxContainer" parent="TopBar"]
visible = false
layout_mode = 1
anchors_preset = 5
anchor_left = 0.5
anchor_right = 0.5
offset_left = 280.0
offset_top = 16.0
offset_right = 430.0
offset_bottom = 50.0
grow_horizontal = 2

[node name="RivalText" type="Label" parent="TopBar/OpponentContainer"]
layout_mode = 2
theme_override_colors/font_color = Color(0.9, 0.3, 0.3, 1)
theme_override_font_sizes/font_size = 18
text = "Rival:"

[node name="OpponentCrownsLabel" type="Label" parent="TopBar/OpponentContainer"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 0.8, 0.2, 1)
theme_override_font_sizes/font_size = 22
text = "0"

[node name="PauseButton" type="TextureButton" parent="TopBar"]
layout_mode = 1
anchors_preset = 1
anchor_left = 1.0
anchor_right = 1.0
offset_left = -78.0
offset_top = 12.0
offset_right = -26.0
offset_bottom = 60.0
grow_horizontal = 0
texture_normal = ExtResource("4_pause")
ignore_texture_size = true
stretch_mode = 5

[node name="PowerUpPanel" type="PanelContainer" parent="."]
anchors_preset = 5
anchor_left = 0.5
anchor_right = 0.5
offset_left = -110.0
offset_top = 74.0
offset_right = 110.0
offset_bottom = 114.0
grow_horizontal = 2
theme_override_styles/panel = SubResource("StyleBoxFlat_panel")

[node name="HBox" type="HBoxContainer" parent="PowerUpPanel"]
layout_mode = 2
theme_override_constants/separation = 10

[node name="PowerupIcon" type="TextureRect" parent="PowerUpPanel/HBox"]
custom_minimum_size = Vector2(28, 28)
layout_mode = 2
texture = ExtResource("8_nitro")
expand_mode = 1

[node name="PowerupNameLabel" type="Label" parent="PowerUpPanel/HBox"]
layout_mode = 2
theme_override_font_sizes/font_size = 14
theme_override_colors/font_color = Color(1, 0.9, 0.4, 1)
text = "NITRO BOOST"

[node name="PowerupBar" type="ProgressBar" parent="PowerUpPanel/HBox"]
custom_minimum_size = Vector2(70, 14)
layout_mode = 2
size_flags_vertical = 4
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
offset_left = 40.0
offset_top = -220.0
offset_right = 220.0
offset_bottom = -40.0
grow_vertical = 0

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
offset_left = -120.0
offset_top = -180.0
offset_right = -20.0
offset_bottom = -80.0
grow_horizontal = 0
grow_vertical = 0
texture_normal = ExtResource("7_fire")
ignore_texture_size = true
stretch_mode = 5
"""

with open(os.path.join(BASE_DIR, "scenes", "ui", "HUD.tscn"), "w", encoding="utf-8") as f:
    f.write(hud_tscn.strip())
print("Wrote scenes/ui/HUD.tscn")
