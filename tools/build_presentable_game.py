import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UI_DIR = os.path.join(BASE_DIR, "scenes", "ui")
ACTORS_DIR = os.path.join(BASE_DIR, "scenes", "actors")
LEVELS_DIR = os.path.join(BASE_DIR, "scenes", "levels")

def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip())
    print("Wrote:", os.path.relpath(path, BASE_DIR))

# ==============================================================================
# 1. TitleScreen.tscn (Rebuilt with proper layout, logo, podium showcase & arcade button)
# ==============================================================================
title_screen_tscn = """[gd_scene load_steps=8 format=3]

[ext_resource type="Script" path="res://scripts/TitleScreen.gd" id="1_title"]
[ext_resource type="Texture2D" path="res://assets/art/logo_title.svg" id="2_logo"]
[ext_resource type="Texture2D" path="res://assets/art/podium_glow.svg" id="3_podium"]
[ext_resource type="Texture2D" path="res://assets/art/car_shadow.svg" id="4_shadow"]
[ext_resource type="Texture2D" path="res://assets/art/player_car.svg" id="5_car"]

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_btn_normal"]
bg_color = Color(0.08, 0.48, 0.88, 1)
border_width_left = 3
border_width_top = 3
border_width_right = 3
border_width_bottom = 5
border_color = Color(0.4, 0.8, 1, 1)
corner_radius_top_left = 22
corner_radius_top_right = 22
corner_radius_bottom_right = 22
corner_radius_bottom_left = 22
shadow_color = Color(0, 0, 0, 0.5)
shadow_size = 10
shadow_offset = Vector2(0, 5)

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_badge"]
bg_color = Color(0.08, 0.12, 0.2, 0.85)
border_width_left = 1
border_width_top = 1
border_width_right = 1
border_width_bottom = 1
border_color = Color(0.2, 0.3, 0.45, 0.8)
corner_radius_top_left = 12
corner_radius_top_right = 12
corner_radius_bottom_right = 12
corner_radius_bottom_left = 12
content_margin_left = 18.0
content_margin_top = 6.0
content_margin_right = 18.0
content_margin_bottom = 6.0

[node name="TitleScreen" type="Control"]
layout_mode = 3
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
script = ExtResource("1_title")

[node name="Background" type="ColorRect" parent="."]
layout_mode = 1
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
color = Color(0.05, 0.07, 0.13, 1)

[node name="LogoContainer" type="Control" parent="."]
layout_mode = 1
anchors_preset = 5
anchor_left = 0.5
anchor_right = 0.5
offset_left = -280.0
offset_top = 28.0
offset_right = 280.0
offset_bottom = 208.0
grow_horizontal = 2

[node name="LogoTexture" type="TextureRect" parent="LogoContainer"]
layout_mode = 1
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
texture = ExtResource("2_logo")
expand_mode = 1
stretch_mode = 5

[node name="ShowcasePodium" type="Control" parent="."]
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -200.0
offset_top = -20.0
offset_right = 200.0
offset_bottom = 180.0
grow_horizontal = 2
grow_vertical = 2

[node name="PodiumLight" type="TextureRect" parent="ShowcasePodium"]
layout_mode = 1
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
offset_top = 20.0
grow_horizontal = 2
grow_vertical = 2
texture = ExtResource("3_podium")
expand_mode = 1
stretch_mode = 5

[node name="Shadow" type="TextureRect" parent="ShowcasePodium"]
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -75.0
offset_top = 22.0
offset_right = 75.0
offset_bottom = 78.0
grow_horizontal = 2
grow_vertical = 2
texture = ExtResource("4_shadow")
expand_mode = 1
stretch_mode = 5

[node name="CarSprite" type="TextureRect" parent="ShowcasePodium"]
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -70.0
offset_top = 5.0
offset_right = 70.0
offset_bottom = 65.0
grow_horizontal = 2
grow_vertical = 2
pivot_offset = Vector2(70, 30)
texture = ExtResource("5_car")
expand_mode = 1
stretch_mode = 5

[node name="ButtonContainer" type="VBoxContainer" parent="."]
layout_mode = 1
anchors_preset = 7
anchor_left = 0.5
anchor_top = 1.0
anchor_right = 0.5
anchor_bottom = 1.0
offset_left = -160.0
offset_top = -155.0
offset_right = 160.0
offset_bottom = -75.0
grow_horizontal = 2
grow_vertical = 0
alignment = 1

[node name="PlayButton" type="Button" parent="ButtonContainer"]
custom_minimum_size = Vector2(300, 64)
layout_mode = 2
size_flags_horizontal = 4
theme_override_colors/font_color = Color(1, 1, 1, 1)
theme_override_colors/font_outline_color = Color(0.05, 0.2, 0.4, 1)
theme_override_constants/outline_size = 4
theme_override_font_sizes/font_size = 28
theme_override_styles/normal = SubResource("StyleBoxFlat_btn_normal")
text = "TAP TO PLAY"

[node name="CourseBadge" type="PanelContainer" parent="."]
layout_mode = 1
anchors_preset = 7
anchor_left = 0.5
anchor_top = 1.0
anchor_right = 0.5
anchor_bottom = 1.0
offset_left = -180.0
offset_top = -52.0
offset_right = 180.0
offset_bottom = -18.0
grow_horizontal = 2
grow_vertical = 0
theme_override_styles/panel = SubResource("StyleBoxFlat_badge")

[node name="CourseLabel" type="Label" parent="CourseBadge"]
layout_mode = 2
theme_override_colors/font_color = Color(0.6, 0.75, 0.9, 1)
theme_override_font_sizes/font_size = 14
text = "GAME • ROD ANDRO CUTILLAR"
horizontal_alignment = 1
"""

# ==============================================================================
# 2. MainMenu.tscn (Modern mobile dashboard with garage selector and star pill)
# ==============================================================================
main_menu_tscn = """[gd_scene load_steps=10 format=3]

[ext_resource type="Script" path="res://scripts/MainMenu.gd" id="1_menu"]
[ext_resource type="Texture2D" path="res://assets/icons/icon_star_filled.svg" id="2_star"]
[ext_resource type="Texture2D" path="res://assets/art/podium_glow.svg" id="3_podium"]
[ext_resource type="Texture2D" path="res://assets/art/car_shadow.svg" id="4_shadow"]
[ext_resource type="Texture2D" path="res://assets/art/player_car.svg" id="5_car"]

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_pill"]
bg_color = Color(0.08, 0.12, 0.2, 0.9)
border_width_left = 1
border_width_top = 1
border_width_right = 1
border_width_bottom = 1
border_color = Color(0.2, 0.4, 0.6, 0.6)
corner_radius_top_left = 16
corner_radius_top_right = 16
corner_radius_bottom_right = 16
corner_radius_bottom_left = 16
content_margin_left = 16.0
content_margin_top = 8.0
content_margin_right = 16.0
content_margin_bottom = 8.0

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_play_btn"]
bg_color = Color(0.12, 0.65, 0.32, 1)
border_width_left = 3
border_width_top = 3
border_width_right = 3
border_width_bottom = 5
border_color = Color(0.4, 0.95, 0.55, 1)
corner_radius_top_left = 16
corner_radius_top_right = 16
corner_radius_bottom_right = 16
corner_radius_bottom_left = 16
shadow_color = Color(0, 0, 0, 0.5)
shadow_size = 8
shadow_offset = Vector2(0, 4)

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_online_btn"]
bg_color = Color(0.08, 0.48, 0.88, 1)
border_width_left = 3
border_width_top = 3
border_width_right = 3
border_width_bottom = 5
border_color = Color(0.4, 0.8, 1, 1)
corner_radius_top_left = 16
corner_radius_top_right = 16
corner_radius_bottom_right = 16
corner_radius_bottom_left = 16
shadow_color = Color(0, 0, 0, 0.5)
shadow_size = 8
shadow_offset = Vector2(0, 4)

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_btn_secondary"]
bg_color = Color(0.12, 0.18, 0.28, 0.95)
border_width_left = 1
border_width_top = 1
border_width_right = 1
border_width_bottom = 3
border_color = Color(0.25, 0.35, 0.5, 0.8)
corner_radius_top_left = 12
corner_radius_top_right = 12
corner_radius_bottom_right = 12
corner_radius_bottom_left = 12

[node name="MainMenu" type="Control"]
layout_mode = 3
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
script = ExtResource("1_menu")

[node name="Background" type="ColorRect" parent="."]
layout_mode = 1
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
color = Color(0.05, 0.07, 0.13, 1)

[node name="TopHeader" type="HBoxContainer" parent="."]
layout_mode = 1
anchors_preset = 10
anchor_right = 1.0
offset_left = 36.0
offset_top = 22.0
offset_right = -36.0
offset_bottom = 76.0
grow_horizontal = 2

[node name="TitleBox" type="HBoxContainer" parent="TopHeader"]
layout_mode = 2
size_flags_horizontal = 3
theme_override_constants/separation = 10

[node name="Title" type="Label" parent="TopHeader/TitleBox"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 0.88, 0.25, 1)
theme_override_colors/font_outline_color = Color(0.4, 0.25, 0.05, 1)
theme_override_constants/outline_size = 3
theme_override_font_sizes/font_size = 30
text = "👑 CROWN RUSH"

[node name="SubTitle" type="Label" parent="TopHeader/TitleBox"]
layout_mode = 2
theme_override_colors/font_color = Color(0.4, 0.8, 1, 1)
theme_override_font_sizes/font_size = 18
text = "ARENA"
vertical_alignment = 2

[node name="PlayerPill" type="PanelContainer" parent="TopHeader"]
layout_mode = 2
theme_override_styles/panel = SubResource("StyleBoxFlat_pill")

[node name="HBox" type="HBoxContainer" parent="TopHeader/PlayerPill"]
layout_mode = 2
theme_override_constants/separation = 10

[node name="PlayerNameLabel" type="Label" parent="TopHeader/PlayerPill/HBox"]
layout_mode = 2
theme_override_colors/font_color = Color(0.85, 0.92, 1, 1)
theme_override_font_sizes/font_size = 16
text = "Player 1"

[node name="Divider" type="Label" parent="TopHeader/PlayerPill/HBox"]
layout_mode = 2
theme_override_colors/font_color = Color(0.35, 0.45, 0.6, 1)
text = "•"

[node name="StarIcon" type="TextureRect" parent="TopHeader/PlayerPill/HBox"]
custom_minimum_size = Vector2(24, 24)
layout_mode = 2
texture = ExtResource("2_star")
expand_mode = 1

[node name="StarCountLabel" type="Label" parent="TopHeader/PlayerPill/HBox"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 0.9, 0.3, 1)
theme_override_font_sizes/font_size = 18
text = "0 / 15"

[node name="CenterShowcase" type="Control" parent="."]
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -380.0
offset_top = -140.0
offset_right = 80.0
offset_bottom = 180.0
grow_horizontal = 2
grow_vertical = 2

[node name="Podium" type="TextureRect" parent="CenterShowcase"]
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -170.0
offset_top = -40.0
offset_right = 170.0
offset_bottom = 120.0
grow_horizontal = 2
grow_vertical = 2
texture = ExtResource("3_podium")
expand_mode = 1
stretch_mode = 5

[node name="Shadow" type="TextureRect" parent="CenterShowcase"]
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -75.0
offset_top = -5.0
offset_right = 75.0
offset_bottom = 50.0
grow_horizontal = 2
grow_vertical = 2
texture = ExtResource("4_shadow")
expand_mode = 1
stretch_mode = 5

[node name="CarSprite" type="TextureRect" parent="CenterShowcase"]
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -75.0
offset_top = -25.0
offset_right = 75.0
offset_bottom = 40.0
grow_horizontal = 2
grow_vertical = 2
texture = ExtResource("5_car")
expand_mode = 1
stretch_mode = 5

[node name="VehicleNameLabel" type="Label" parent="CenterShowcase"]
layout_mode = 1
anchors_preset = 7
anchor_left = 0.5
anchor_top = 1.0
anchor_right = 0.5
anchor_bottom = 1.0
offset_left = -120.0
offset_top = -45.0
offset_right = 120.0
offset_bottom = -15.0
grow_horizontal = 2
grow_vertical = 0
theme_override_colors/font_color = Color(0.4, 0.85, 1, 1)
theme_override_font_sizes/font_size = 18
text = "Cyan Comet"
horizontal_alignment = 1

[node name="RightMenuCard" type="VBoxContainer" parent="."]
layout_mode = 1
anchors_preset = 6
anchor_left = 1.0
anchor_top = 0.5
anchor_right = 1.0
anchor_bottom = 0.5
offset_left = -440.0
offset_top = -180.0
offset_right = -60.0
offset_bottom = 200.0
grow_horizontal = 0
grow_vertical = 2
theme_override_constants/separation = 14
alignment = 1

[node name="PlayButton" type="Button" parent="RightMenuCard"]
custom_minimum_size = Vector2(0, 68)
layout_mode = 2
theme_override_colors/font_color = Color(1, 1, 1, 1)
theme_override_colors/font_outline_color = Color(0.05, 0.3, 0.15, 1)
theme_override_constants/outline_size = 3
theme_override_font_sizes/font_size = 26
theme_override_styles/normal = SubResource("StyleBoxFlat_play_btn")
text = "▶  CAMPAIGN BATTLE"

[node name="OnlineButton" type="Button" parent="RightMenuCard"]
custom_minimum_size = Vector2(0, 60)
layout_mode = 2
theme_override_colors/font_color = Color(1, 1, 1, 1)
theme_override_colors/font_outline_color = Color(0.05, 0.2, 0.4, 1)
theme_override_constants/outline_size = 3
theme_override_font_sizes/font_size = 22
theme_override_styles/normal = SubResource("StyleBoxFlat_online_btn")
text = "⚡  WI-FI MULTIPLAYER"

[node name="SmallButtons" type="HBoxContainer" parent="RightMenuCard"]
layout_mode = 2
theme_override_constants/separation = 12

[node name="SettingsButton" type="Button" parent="RightMenuCard/SmallButtons"]
custom_minimum_size = Vector2(0, 50)
layout_mode = 2
size_flags_horizontal = 3
theme_override_font_sizes/font_size = 18
theme_override_styles/normal = SubResource("StyleBoxFlat_btn_secondary")
text = "SETTINGS"

[node name="CreditsButton" type="Button" parent="RightMenuCard/SmallButtons"]
custom_minimum_size = Vector2(0, 50)
layout_mode = 2
size_flags_horizontal = 3
theme_override_font_sizes/font_size = 18
theme_override_styles/normal = SubResource("StyleBoxFlat_btn_secondary")
text = "CREDITS"

[node name="ExitButton" type="Button" parent="RightMenuCard/SmallButtons"]
custom_minimum_size = Vector2(80, 50)
layout_mode = 2
theme_override_colors/font_color = Color(1, 0.45, 0.45, 1)
theme_override_font_sizes/font_size = 18
theme_override_styles/normal = SubResource("StyleBoxFlat_btn_secondary")
text = "EXIT"
"""

# ==============================================================================
# 3. PlayerCar.tscn & EnemyCar.tscn (Add car ground shadows for depth)
# ==============================================================================
player_car_tscn = """[gd_scene load_steps=7 format=3]

[ext_resource type="Script" path="res://scripts/PlayerCar.gd" id="1_car"]
[ext_resource type="Texture2D" path="res://assets/art/car_shadow.svg" id="2_shadow"]
[ext_resource type="Texture2D" path="res://assets/art/player_car.svg" id="3_body"]
[ext_resource type="Texture2D" path="res://assets/art/shield_bubble.svg" id="4_shield"]
[ext_resource type="Texture2D" path="res://assets/art/nitro_flame.svg" id="5_nitro"]

[sub_resource type="CapsuleShape2D" id="CapsuleShape2D_car"]
radius = 20.0
height = 80.0

[node name="PlayerCar" type="CharacterBody2D" groups=["player"]]
collision_layer = 1
collision_mask = 3
script = ExtResource("1_car")

[node name="GroundShadow" type="Sprite2D" parent="."]
position = Vector2(0, 4)
scale = Vector2(0.9, 0.9)
texture = ExtResource("2_shadow")

[node name="Sprite2D" type="Sprite2D" parent="."]
texture = ExtResource("3_body")

[node name="CollisionShape2D" type="CollisionShape2D" parent="."]
rotation = 1.5708
shape = SubResource("CapsuleShape2D_car")

[node name="Muzzle" type="Marker2D" parent="."]
position = Vector2(46, 0)

[node name="ShieldSprite" type="Sprite2D" parent="."]
visible = false
scale = Vector2(0.85, 0.85)
texture = ExtResource("4_shield")

[node name="NitroFlame" type="Sprite2D" parent="."]
visible = false
position = Vector2(-48, 0)
rotation = 3.14159
scale = Vector2(0.8, 0.8)
texture = ExtResource("5_nitro")

[node name="Camera2D" type="Camera2D" parent="."]
position_smoothing_enabled = true
position_smoothing_speed = 6.0
"""

enemy_car_tscn = """[gd_scene load_steps=7 format=3]

[ext_resource type="Script" path="res://scripts/EnemyAI.gd" id="1_enemy"]
[ext_resource type="Texture2D" path="res://assets/art/car_shadow.svg" id="2_shadow"]
[ext_resource type="Texture2D" path="res://assets/art/enemy_car_red.svg" id="3_body"]
[ext_resource type="Texture2D" path="res://assets/art/shield_bubble.svg" id="4_shield"]
[ext_resource type="Texture2D" path="res://assets/art/nitro_flame.svg" id="5_nitro"]

[sub_resource type="CapsuleShape2D" id="CapsuleShape2D_ecar"]
radius = 20.0
height = 80.0

[node name="EnemyCar" type="CharacterBody2D" groups=["enemies"]]
collision_layer = 1
collision_mask = 3
script = ExtResource("1_enemy")

[node name="GroundShadow" type="Sprite2D" parent="."]
position = Vector2(0, 4)
scale = Vector2(0.9, 0.9)
texture = ExtResource("2_shadow")

[node name="Sprite2D" type="Sprite2D" parent="."]
texture = ExtResource("3_body")

[node name="CollisionShape2D" type="CollisionShape2D" parent="."]
rotation = 1.5708
shape = SubResource("CapsuleShape2D_ecar")

[node name="Muzzle" type="Marker2D" parent="."]
position = Vector2(46, 0)

[node name="ShieldSprite" type="Sprite2D" parent="."]
visible = false
scale = Vector2(0.85, 0.85)
texture = ExtResource("4_shield")

[node name="NitroFlame" type="Sprite2D" parent="."]
visible = false
position = Vector2(-48, 0)
rotation = 3.14159
scale = Vector2(0.8, 0.8)
texture = ExtResource("5_nitro")
"""

write_file(os.path.join(UI_DIR, "TitleScreen.tscn"), title_screen_tscn)
write_file(os.path.join(UI_DIR, "MainMenu.tscn"), main_menu_tscn)
write_file(os.path.join(ACTORS_DIR, "PlayerCar.tscn"), player_car_tscn)
write_file(os.path.join(ACTORS_DIR, "EnemyCar.tscn"), enemy_car_tscn)

print("TitleScreen, MainMenu, and Car scenes upgraded with presentable aesthetics!")
