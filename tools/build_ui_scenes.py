import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UI_DIR = os.path.join(BASE_DIR, "scenes", "ui")
os.makedirs(UI_DIR, exist_ok=True)

def write_ui_file(name, content):
    p = os.path.join(UI_DIR, name)
    with open(p, "w", encoding="utf-8") as f:
        f.write(content.strip())
    print("Wrote UI scene:", name)

# 1. TitleScreen.tscn
title_screen_tscn = """[gd_scene load_steps=5 format=3]

[ext_resource type="Script" path="res://scripts/TitleScreen.gd" id="1_title"]
[ext_resource type="Texture2D" path="res://assets/art/crown.svg" id="2_crown"]
[ext_resource type="Texture2D" path="res://assets/art/player_car.svg" id="3_car"]

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_btn"]
bg_color = Color(0.14, 0.55, 0.95, 1)
corner_radius_top_left = 14
corner_radius_top_right = 14
corner_radius_bottom_right = 14
corner_radius_bottom_left = 14
expand_margin_top = 4.0
expand_margin_bottom = 4.0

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
color = Color(0.06, 0.09, 0.16, 1)

[node name="CarIllustration" type="TextureRect" parent="."]
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -110.0
offset_top = -60.0
offset_right = 110.0
offset_bottom = 60.0
grow_horizontal = 2
grow_vertical = 2
texture = ExtResource("3_car")
expand_mode = 1

[node name="VBoxContainer" type="VBoxContainer" parent="."]
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -320.0
offset_top = -240.0
offset_right = 320.0
offset_bottom = 260.0
grow_horizontal = 2
grow_vertical = 2
theme_override_constants/separation = 20
alignment = 1

[node name="CrownIcon" type="TextureRect" parent="VBoxContainer"]
custom_minimum_size = Vector2(96, 96)
layout_mode = 2
size_flags_horizontal = 4
pivot_offset = Vector2(48, 48)
texture = ExtResource("2_crown")
expand_mode = 1

[node name="TitleLabel" type="Label" parent="VBoxContainer"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 0.85, 0.2, 1)
theme_override_font_sizes/font_size = 54
text = "CROWN RUSH"
horizontal_alignment = 1

[node name="SubtitleLabel" type="Label" parent="VBoxContainer"]
layout_mode = 2
theme_override_colors/font_color = Color(0.4, 0.8, 1, 1)
theme_override_font_sizes/font_size = 24
text = "ARENA SHOWDOWN"
horizontal_alignment = 1

[node name="Spacer" type="Control" parent="VBoxContainer"]
custom_minimum_size = Vector2(0, 40)
layout_mode = 2

[node name="PlayButton" type="Button" parent="VBoxContainer"]
custom_minimum_size = Vector2(260, 64)
layout_mode = 2
size_flags_horizontal = 4
theme_override_colors/font_color = Color(1, 1, 1, 1)
theme_override_font_sizes/font_size = 28
theme_override_styles/normal = SubResource("StyleBoxFlat_btn")
text = "TAP TO PLAY"

[node name="CourseBadge" type="Label" parent="."]
layout_mode = 1
anchors_preset = 7
anchor_left = 0.5
anchor_top = 1.0
anchor_right = 0.5
anchor_bottom = 1.0
offset_left = -300.0
offset_top = -42.0
offset_right = 300.0
offset_bottom = -16.0
grow_horizontal = 2
grow_vertical = 0
theme_override_colors/font_color = Color(0.4, 0.5, 0.65, 1)
theme_override_font_sizes/font_size = 14
text = "GAME BY: ROD ANDRO CUTILLAR"
horizontal_alignment = 1
"""

# 2. MainMenu.tscn
main_menu_tscn = """[gd_scene load_steps=5 format=3]

[ext_resource type="Script" path="res://scripts/MainMenu.gd" id="1_menu"]
[ext_resource type="Texture2D" path="res://assets/icons/icon_star_filled.svg" id="2_star"]

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_card"]
bg_color = Color(0.1, 0.14, 0.22, 0.95)
corner_radius_top_left = 18
corner_radius_top_right = 18
corner_radius_bottom_right = 18
corner_radius_bottom_left = 18
content_margin_left = 36.0
content_margin_top = 28.0
content_margin_right = 36.0
content_margin_bottom = 28.0

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_btn"]
bg_color = Color(0.18, 0.24, 0.35, 1)
corner_radius_top_left = 10
corner_radius_top_right = 10
corner_radius_bottom_right = 10
corner_radius_bottom_left = 10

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
color = Color(0.06, 0.09, 0.16, 1)

[node name="TopHeader" type="HBoxContainer" parent="."]
layout_mode = 1
anchors_preset = 10
anchor_right = 1.0
offset_left = 40.0
offset_top = 24.0
offset_right = -40.0
offset_bottom = 74.0
grow_horizontal = 2

[node name="Title" type="Label" parent="TopHeader"]
layout_mode = 2
size_flags_horizontal = 3
theme_override_colors/font_color = Color(1, 0.85, 0.2, 1)
theme_override_font_sizes/font_size = 32
text = "CROWN RUSH"

[node name="StarsContainer" type="HBoxContainer" parent="TopHeader"]
layout_mode = 2
theme_override_constants/separation = 8

[node name="StarIcon" type="TextureRect" parent="TopHeader/StarsContainer"]
custom_minimum_size = Vector2(36, 36)
layout_mode = 2
texture = ExtResource("2_star")
expand_mode = 1

[node name="StarCountLabel" type="Label" parent="TopHeader/StarsContainer"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 0.9, 0.3, 1)
theme_override_font_sizes/font_size = 24
text = "0 / 15"
vertical_alignment = 1

[node name="MenuCard" type="PanelContainer" parent="."]
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -200.0
offset_top = -170.0
offset_right = 200.0
offset_bottom = 210.0
grow_horizontal = 2
grow_vertical = 2
theme_override_styles/panel = SubResource("StyleBoxFlat_card")

[node name="ButtonsContainer" type="VBoxContainer" parent="MenuCard"]
layout_mode = 2
theme_override_constants/separation = 16
alignment = 1

[node name="PlayButton" type="Button" parent="MenuCard/ButtonsContainer"]
custom_minimum_size = Vector2(0, 56)
layout_mode = 2
theme_override_font_sizes/font_size = 24
text = "PLAY"

[node name="SettingsButton" type="Button" parent="MenuCard/ButtonsContainer"]
custom_minimum_size = Vector2(0, 52)
layout_mode = 2
theme_override_font_sizes/font_size = 20
theme_override_styles/normal = SubResource("StyleBoxFlat_btn")
text = "SETTINGS"

[node name="CreditsButton" type="Button" parent="MenuCard/ButtonsContainer"]
custom_minimum_size = Vector2(0, 52)
layout_mode = 2
theme_override_font_sizes/font_size = 20
theme_override_styles/normal = SubResource("StyleBoxFlat_btn")
text = "CREDITS"

[node name="ExitButton" type="Button" parent="MenuCard/ButtonsContainer"]
custom_minimum_size = Vector2(0, 48)
layout_mode = 2
theme_override_colors/font_color = Color(0.9, 0.4, 0.4, 1)
theme_override_font_sizes/font_size = 18
theme_override_styles/normal = SubResource("StyleBoxFlat_btn")
text = "EXIT"
"""

# 3. ModeSelect.tscn
mode_select_tscn = """[gd_scene load_steps=4 format=3]

[ext_resource type="Script" path="res://scripts/ModeSelect.gd" id="1_mode"]

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_card"]
bg_color = Color(0.1, 0.14, 0.22, 0.95)
corner_radius_top_left = 18
corner_radius_top_right = 18
corner_radius_bottom_right = 18
corner_radius_bottom_left = 18
content_margin_left = 32.0
content_margin_top = 28.0
content_margin_right = 32.0
content_margin_bottom = 28.0

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_btn_blue"]
bg_color = Color(0.14, 0.55, 0.95, 1)
corner_radius_top_left = 10
corner_radius_top_right = 10
corner_radius_bottom_right = 10
corner_radius_bottom_left = 10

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
color = Color(0.06, 0.09, 0.16, 1)

[node name="HeaderLabel" type="Label" parent="."]
layout_mode = 1
anchors_preset = 5
anchor_left = 0.5
anchor_right = 0.5
offset_left = -250.0
offset_top = 40.0
offset_right = 250.0
offset_bottom = 80.0
grow_horizontal = 2
theme_override_colors/font_color = Color(1, 0.85, 0.2, 1)
theme_override_font_sizes/font_size = 32
text = "SELECT GAME MODE"
horizontal_alignment = 1

[node name="ModeContainer" type="HBoxContainer" parent="."]
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -440.0
offset_top = -140.0
offset_right = 440.0
offset_bottom = 150.0
grow_horizontal = 2
grow_vertical = 2
theme_override_constants/separation = 40

[node name="OfflineCard" type="PanelContainer" parent="ModeContainer"]
custom_minimum_size = Vector2(380, 0)
layout_mode = 2
theme_override_styles/panel = SubResource("StyleBoxFlat_card")

[node name="VBox" type="VBoxContainer" parent="ModeContainer/OfflineCard"]
layout_mode = 2
theme_override_constants/separation = 14

[node name="Title" type="Label" parent="ModeContainer/OfflineCard/VBox"]
layout_mode = 2
theme_override_colors/font_color = Color(0.3, 0.8, 1, 1)
theme_override_font_sizes/font_size = 24
text = "OFFLINE CAMPAIGN"
horizontal_alignment = 1

[node name="Desc" type="Label" parent="ModeContainer/OfflineCard/VBox"]
layout_mode = 2
size_flags_vertical = 3
theme_override_colors/font_color = Color(0.7, 0.8, 0.9, 1)
theme_override_font_sizes/font_size = 15
text = "Play 5 progressively challenging levels against computer AI rivals.
No internet or Wi-Fi required! Works in airplane mode."
autowrap_mode = 3

[node name="OfflineButton" type="Button" parent="ModeContainer/OfflineCard"]
custom_minimum_size = Vector2(0, 52)
layout_mode = 2
size_flags_vertical = 8
theme_override_font_sizes/font_size = 20
theme_override_styles/normal = SubResource("StyleBoxFlat_btn_blue")
text = "ENTER CAMPAIGN"

[node name="OnlineCard" type="PanelContainer" parent="ModeContainer"]
custom_minimum_size = Vector2(380, 0)
layout_mode = 2
theme_override_styles/panel = SubResource("StyleBoxFlat_card")

[node name="VBox" type="VBoxContainer" parent="ModeContainer/OnlineCard"]
layout_mode = 2
theme_override_constants/separation = 14

[node name="Title" type="Label" parent="ModeContainer/OnlineCard/VBox"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 0.5, 0.2, 1)
theme_override_font_sizes/font_size = 24
text = "ONLINE MULTIPLAYER"
horizontal_alignment = 1

[node name="Desc" type="Label" parent="ModeContainer/OnlineCard/VBox"]
layout_mode = 2
size_flags_vertical = 3
theme_override_colors/font_color = Color(0.7, 0.8, 0.9, 1)
theme_override_font_sizes/font_size = 15
text = "Real-time 2-player local arena match using high-level ENet networking over the same Wi-Fi network."
autowrap_mode = 3

[node name="OnlineButton" type="Button" parent="ModeContainer/OnlineCard"]
custom_minimum_size = Vector2(0, 52)
layout_mode = 2
size_flags_vertical = 8
theme_override_font_sizes/font_size = 20
text = "LOCAL WI-FI LOBBY"

[node name="BackButton" type="Button" parent="."]
layout_mode = 1
anchors_preset = 2
anchor_top = 1.0
anchor_bottom = 1.0
offset_left = 40.0
offset_top = -80.0
offset_right = 160.0
offset_bottom = -30.0
grow_vertical = 0
theme_override_font_sizes/font_size = 18
text = "< BACK"
"""

# 4. LevelSelect.tscn
level_select_tscn = """[gd_scene load_steps=6 format=3]

[ext_resource type="Script" path="res://scripts/LevelSelect.gd" id="1_lselect"]
[ext_resource type="Texture2D" path="res://assets/icons/icon_star_filled.svg" id="2_sfill"]
[ext_resource type="Texture2D" path="res://assets/icons/icon_star_empty.svg" id="3_sempty"]
[ext_resource type="Texture2D" path="res://assets/icons/icon_lock.svg" id="4_lock"]

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_panel"]
bg_color = Color(0.1, 0.14, 0.22, 0.95)
corner_radius_top_left = 16
corner_radius_top_right = 16
corner_radius_bottom_right = 16
corner_radius_bottom_left = 16
content_margin_left = 24.0
content_margin_top = 20.0
content_margin_right = 24.0
content_margin_bottom = 20.0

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
color = Color(0.06, 0.09, 0.16, 1)

[node name="HeaderLabel" type="Label" parent="."]
layout_mode = 1
anchors_preset = 5
anchor_left = 0.5
anchor_right = 0.5
offset_left = -250.0
offset_top = 24.0
offset_right = 250.0
offset_bottom = 64.0
grow_horizontal = 2
theme_override_colors/font_color = Color(1, 0.85, 0.2, 1)
theme_override_font_sizes/font_size = 30
text = "CAMPAIGN MISSIONS"
horizontal_alignment = 1

[node name="LevelCardsScroll" type="ScrollContainer" parent="."]
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -560.0
offset_top = -240.0
offset_right = 560.0
offset_bottom = -60.0
grow_horizontal = 2
grow_vertical = 2
vertical_scroll_mode = 0

[node name="LevelCardsContainer" type="HBoxContainer" parent="LevelCardsScroll"]
layout_mode = 2
size_flags_horizontal = 3
theme_override_constants/separation = 18

[node name="LevelCard1" type="Button" parent="LevelCardsScroll/LevelCardsContainer"]
custom_minimum_size = Vector2(195, 160)
layout_mode = 2
text = "LEVEL 1\\nTraining Arena"

[node name="LockIcon" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard1"]
visible = false
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -24.0
offset_top = -24.0
offset_right = 24.0
offset_bottom = 24.0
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
offset_left = -48.0
offset_top = -32.0
offset_right = 48.0
offset_bottom = -8.0
grow_horizontal = 2
grow_vertical = 0
alignment = 1

[node name="Star1" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard1/StarsBox"]
custom_minimum_size = Vector2(24, 24)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="Star2" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard1/StarsBox"]
custom_minimum_size = Vector2(24, 24)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="Star3" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard1/StarsBox"]
custom_minimum_size = Vector2(24, 24)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="LevelCard2" type="Button" parent="LevelCardsScroll/LevelCardsContainer"]
custom_minimum_size = Vector2(195, 160)
layout_mode = 2
text = "LEVEL 2\\nDesert Clash"

[node name="LockIcon" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard2"]
visible = false
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -24.0
offset_top = -24.0
offset_right = 24.0
offset_bottom = 24.0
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
offset_left = -48.0
offset_top = -32.0
offset_right = 48.0
offset_bottom = -8.0
grow_horizontal = 2
grow_vertical = 0
alignment = 1

[node name="Star1" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard2/StarsBox"]
custom_minimum_size = Vector2(24, 24)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="Star2" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard2/StarsBox"]
custom_minimum_size = Vector2(24, 24)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="Star3" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard2/StarsBox"]
custom_minimum_size = Vector2(24, 24)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="LevelCard3" type="Button" parent="LevelCardsScroll/LevelCardsContainer"]
custom_minimum_size = Vector2(195, 160)
layout_mode = 2
text = "LEVEL 3\\nNeon Streets"

[node name="LockIcon" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard3"]
visible = false
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -24.0
offset_top = -24.0
offset_right = 24.0
offset_bottom = 24.0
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
offset_left = -48.0
offset_top = -32.0
offset_right = 48.0
offset_bottom = -8.0
grow_horizontal = 2
grow_vertical = 0
alignment = 1

[node name="Star1" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard3/StarsBox"]
custom_minimum_size = Vector2(24, 24)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="Star2" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard3/StarsBox"]
custom_minimum_size = Vector2(24, 24)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="Star3" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard3/StarsBox"]
custom_minimum_size = Vector2(24, 24)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="LevelCard4" type="Button" parent="LevelCardsScroll/LevelCardsContainer"]
custom_minimum_size = Vector2(195, 160)
layout_mode = 2
text = "LEVEL 4\\nJunkyard"

[node name="LockIcon" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard4"]
visible = false
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -24.0
offset_top = -24.0
offset_right = 24.0
offset_bottom = 24.0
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
offset_left = -48.0
offset_top = -32.0
offset_right = 48.0
offset_bottom = -8.0
grow_horizontal = 2
grow_vertical = 0
alignment = 1

[node name="Star1" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard4/StarsBox"]
custom_minimum_size = Vector2(24, 24)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="Star2" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard4/StarsBox"]
custom_minimum_size = Vector2(24, 24)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="Star3" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard4/StarsBox"]
custom_minimum_size = Vector2(24, 24)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="LevelCard5" type="Button" parent="LevelCardsScroll/LevelCardsContainer"]
custom_minimum_size = Vector2(195, 160)
layout_mode = 2
text = "LEVEL 5\\nChampion"

[node name="LockIcon" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard5"]
visible = false
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -24.0
offset_top = -24.0
offset_right = 24.0
offset_bottom = 24.0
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
offset_left = -48.0
offset_top = -32.0
offset_right = 48.0
offset_bottom = -8.0
grow_horizontal = 2
grow_vertical = 0
alignment = 1

[node name="Star1" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard5/StarsBox"]
custom_minimum_size = Vector2(24, 24)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="Star2" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard5/StarsBox"]
custom_minimum_size = Vector2(24, 24)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="Star3" type="TextureRect" parent="LevelCardsScroll/LevelCardsContainer/LevelCard5/StarsBox"]
custom_minimum_size = Vector2(24, 24)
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
offset_left = -440.0
offset_top = -40.0
offset_right = 440.0
offset_bottom = 240.0
grow_horizontal = 2
grow_vertical = 2
theme_override_styles/panel = SubResource("StyleBoxFlat_panel")

[node name="VBox" type="VBoxContainer" parent="InfoPanel"]
layout_mode = 2
theme_override_constants/separation = 12

[node name="LevelTitle" type="Label" parent="InfoPanel/VBox"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 0.85, 0.2, 1)
theme_override_font_sizes/font_size = 22
text = "LEVEL 1: Training Arena"

[node name="LevelDesc" type="Label" parent="InfoPanel/VBox"]
layout_mode = 2
theme_override_colors/font_color = Color(0.8, 0.85, 0.95, 1)
theme_override_font_sizes/font_size = 15
text = "Master basic controls, collect 5 crowns, and take down rival cars."
autowrap_mode = 3

[node name="StatsGrid" type="GridContainer" parent="InfoPanel/VBox"]
layout_mode = 2
theme_override_constants/h_separation = 30
theme_override_constants/v_separation = 6
columns = 4

[node name="GoalTitle" type="Label" parent="InfoPanel/VBox/StatsGrid"]
layout_mode = 2
theme_override_colors/font_color = Color(0.5, 0.6, 0.75, 1)
text = "Crown Goal:"

[node name="GoalValue" type="Label" parent="InfoPanel/VBox/StatsGrid"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 0.9, 0.3, 1)
text = "5 Crowns"

[node name="TimeTitle" type="Label" parent="InfoPanel/VBox/StatsGrid"]
layout_mode = 2
theme_override_colors/font_color = Color(0.5, 0.6, 0.75, 1)
text = "Time Limit:"

[node name="TimeValue" type="Label" parent="InfoPanel/VBox/StatsGrid"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 1, 1, 1)
text = "90 Seconds"

[node name="EnemiesTitle" type="Label" parent="InfoPanel/VBox/StatsGrid"]
layout_mode = 2
theme_override_colors/font_color = Color(0.5, 0.6, 0.75, 1)
text = "Rivals:"

[node name="EnemiesValue" type="Label" parent="InfoPanel/VBox/StatsGrid"]
layout_mode = 2
theme_override_colors/font_color = Color(0.9, 0.4, 0.4, 1)
text = "1 Vehicle"

[node name="DiffTitle" type="Label" parent="InfoPanel/VBox/StatsGrid"]
layout_mode = 2
theme_override_colors/font_color = Color(0.5, 0.6, 0.75, 1)
text = "Difficulty:"

[node name="DiffValue" type="Label" parent="InfoPanel/VBox/StatsGrid"]
layout_mode = 2
theme_override_colors/font_color = Color(0.3, 0.9, 0.4, 1)
text = "Easy"

[node name="StartBattleButton" type="Button" parent="InfoPanel"]
custom_minimum_size = Vector2(240, 52)
layout_mode = 2
size_flags_horizontal = 4
size_flags_vertical = 8
theme_override_font_sizes/font_size = 22
text = "START BATTLE"

[node name="BackButton" type="Button" parent="."]
layout_mode = 1
anchors_preset = 2
anchor_top = 1.0
anchor_bottom = 1.0
offset_left = 40.0
offset_top = -80.0
offset_right = 160.0
offset_bottom = -30.0
grow_vertical = 0
theme_override_font_sizes/font_size = 18
text = "< BACK"
"""

# 5. Lobby.tscn
lobby_tscn = """[gd_scene load_steps=3 format=3]

[ext_resource type="Script" path="res://scripts/Lobby.gd" id="1_lobby"]

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_card"]
bg_color = Color(0.1, 0.14, 0.22, 0.95)
corner_radius_top_left = 16
corner_radius_top_right = 16
corner_radius_bottom_right = 16
corner_radius_bottom_left = 16
content_margin_left = 32.0
content_margin_top = 24.0
content_margin_right = 32.0
content_margin_bottom = 24.0

[node name="Lobby" type="Control"]
layout_mode = 3
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
script = ExtResource("1_lobby")

[node name="Background" type="ColorRect" parent="."]
layout_mode = 1
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
color = Color(0.06, 0.09, 0.16, 1)

[node name="HeaderLabel" type="Label" parent="."]
layout_mode = 1
anchors_preset = 5
anchor_left = 0.5
anchor_right = 0.5
offset_left = -250.0
offset_top = 30.0
offset_right = 250.0
offset_bottom = 70.0
grow_horizontal = 2
theme_override_colors/font_color = Color(1, 0.85, 0.2, 1)
theme_override_font_sizes/font_size = 32
text = "LOCAL WI-FI MULTIPLAYER"
horizontal_alignment = 1

[node name="Content" type="VBoxContainer" parent="."]
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -340.0
offset_top = -200.0
offset_right = 340.0
offset_bottom = 220.0
grow_horizontal = 2
grow_vertical = 2
theme_override_constants/separation = 18
alignment = 1

[node name="StatusLabel" type="Label" parent="Content"]
custom_minimum_size = Vector2(0, 50)
layout_mode = 2
theme_override_colors/font_color = Color(0.8, 0.9, 1, 1)
theme_override_font_sizes/font_size = 16
text = "Select Host or Join to start a local Wi-Fi 2-player match."
horizontal_alignment = 1
autowrap_mode = 3

[node name="Buttons" type="HBoxContainer" parent="Content"]
layout_mode = 2
theme_override_constants/separation = 24
alignment = 1

[node name="HostButton" type="Button" parent="Content/Buttons"]
custom_minimum_size = Vector2(220, 56)
layout_mode = 2
theme_override_font_sizes/font_size = 20
text = "HOST GAME"

[node name="JoinButton" type="Button" parent="Content/Buttons"]
custom_minimum_size = Vector2(220, 56)
layout_mode = 2
theme_override_font_sizes/font_size = 20
text = "JOIN GAME"

[node name="JoinBox" type="HBoxContainer" parent="Content"]
layout_mode = 2
theme_override_constants/separation = 14
alignment = 1

[node name="IPLabel" type="Label" parent="Content/JoinBox"]
layout_mode = 2
theme_override_font_sizes/font_size = 18
text = "Host IP:"

[node name="IPLineEdit" type="LineEdit" parent="Content/JoinBox"]
custom_minimum_size = Vector2(260, 48)
layout_mode = 2
theme_override_font_sizes/font_size = 18
placeholder_text = "192.168.1.X"
alignment = 1

[node name="HostInfoBox" type="PanelContainer" parent="Content"]
visible = false
layout_mode = 2
theme_override_styles/panel = SubResource("StyleBoxFlat_card")

[node name="VBox" type="VBoxContainer" parent="Content/HostInfoBox"]
layout_mode = 2
theme_override_constants/separation = 8

[node name="HostIPLabel" type="Label" parent="Content/HostInfoBox/VBox"]
layout_mode = 2
theme_override_colors/font_color = Color(0.3, 0.9, 0.5, 1)
theme_override_font_sizes/font_size = 18
text = "Local Wi-Fi IP Address:"
horizontal_alignment = 1

[node name="BackButton" type="Button" parent="."]
layout_mode = 1
anchors_preset = 2
anchor_top = 1.0
anchor_bottom = 1.0
offset_left = 40.0
offset_top = -80.0
offset_right = 160.0
offset_bottom = -30.0
grow_vertical = 0
theme_override_font_sizes/font_size = 18
text = "< BACK"
"""

# 6. PauseMenu.tscn
pause_menu_tscn = """[gd_scene load_steps=3 format=3]

[ext_resource type="Script" path="res://scripts/PauseMenu.gd" id="1_pause"]

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_card"]
bg_color = Color(0.08, 0.12, 0.18, 0.96)
corner_radius_top_left = 18
corner_radius_top_right = 18
corner_radius_bottom_right = 18
corner_radius_bottom_left = 18
content_margin_left = 36.0
content_margin_top = 28.0
content_margin_right = 36.0
content_margin_bottom = 28.0

[node name="PauseMenu" type="CanvasLayer"]
process_mode = 3
script = ExtResource("1_pause")

[node name="DimOverlay" type="ColorRect" parent="."]
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
color = Color(0, 0, 0, 0.65)

[node name="CenterCard" type="PanelContainer" parent="."]
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -180.0
offset_top = -180.0
offset_right = 180.0
offset_bottom = 180.0
grow_horizontal = 2
grow_vertical = 2
theme_override_styles/panel = SubResource("StyleBoxFlat_card")

[node name="VBox" type="VBoxContainer" parent="CenterCard"]
layout_mode = 2
theme_override_constants/separation = 16
alignment = 1

[node name="Title" type="Label" parent="CenterCard/VBox"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 0.85, 0.2, 1)
theme_override_font_sizes/font_size = 28
text = "GAME PAUSED"
horizontal_alignment = 1

[node name="ResumeButton" type="Button" parent="CenterCard/VBox"]
custom_minimum_size = Vector2(0, 50)
layout_mode = 2
theme_override_font_sizes/font_size = 20
text = "RESUME"

[node name="RestartButton" type="Button" parent="CenterCard/VBox"]
custom_minimum_size = Vector2(0, 50)
layout_mode = 2
theme_override_font_sizes/font_size = 20
text = "RESTART"

[node name="SoundToggle" type="CheckButton" parent="CenterCard/VBox"]
layout_mode = 2
theme_override_font_sizes/font_size = 18
button_pressed = true
text = "Sound Audio"

[node name="MainMenuButton" type="Button" parent="CenterCard/VBox"]
custom_minimum_size = Vector2(0, 48)
layout_mode = 2
theme_override_colors/font_color = Color(0.9, 0.4, 0.4, 1)
theme_override_font_sizes/font_size = 18
text = "MAIN MENU"
"""

# 7. Result.tscn
result_tscn = """[gd_scene load_steps=5 format=3]

[ext_resource type="Script" path="res://scripts/ResultManager.gd" id="1_result"]
[ext_resource type="Texture2D" path="res://assets/icons/icon_star_filled.svg" id="2_sfill"]
[ext_resource type="Texture2D" path="res://assets/icons/icon_star_empty.svg" id="3_sempty"]

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_card"]
bg_color = Color(0.08, 0.12, 0.18, 0.96)
corner_radius_top_left = 20
corner_radius_top_right = 20
corner_radius_bottom_right = 20
corner_radius_bottom_left = 20
content_margin_left = 36.0
content_margin_top = 28.0
content_margin_right = 36.0
content_margin_bottom = 28.0

[node name="Result" type="Control"]
layout_mode = 3
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
script = ExtResource("1_result")

[node name="Background" type="ColorRect" parent="."]
layout_mode = 1
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
color = Color(0.06, 0.09, 0.16, 1)

[node name="Card" type="PanelContainer" parent="."]
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -260.0
offset_top = -240.0
offset_right = 260.0
offset_bottom = 240.0
grow_horizontal = 2
grow_vertical = 2
theme_override_styles/panel = SubResource("StyleBoxFlat_card")

[node name="VBox" type="VBoxContainer" parent="Card"]
layout_mode = 2
theme_override_constants/separation = 16
alignment = 1

[node name="TitleLabel" type="Label" parent="Card/VBox"]
layout_mode = 2
theme_override_colors/font_color = Color(0.3, 1, 0.4, 1)
theme_override_font_sizes/font_size = 36
text = "LEVEL CLEARED!"
horizontal_alignment = 1

[node name="ReasonLabel" type="Label" parent="Card/VBox"]
layout_mode = 2
theme_override_colors/font_color = Color(0.7, 0.8, 0.9, 1)
theme_override_font_sizes/font_size = 18
text = "Objective Complete!"
horizontal_alignment = 1

[node name="StarsContainer" type="HBoxContainer" parent="Card/VBox"]
layout_mode = 2
theme_override_constants/separation = 16
alignment = 1

[node name="Star1" type="TextureRect" parent="Card/VBox/StarsContainer"]
custom_minimum_size = Vector2(48, 48)
layout_mode = 2
texture = ExtResource("2_sfill")
expand_mode = 1

[node name="Star2" type="TextureRect" parent="Card/VBox/StarsContainer"]
custom_minimum_size = Vector2(48, 48)
layout_mode = 2
texture = ExtResource("2_sfill")
expand_mode = 1

[node name="Star3" type="TextureRect" parent="Card/VBox/StarsContainer"]
custom_minimum_size = Vector2(48, 48)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="StatsGrid" type="GridContainer" parent="Card/VBox"]
layout_mode = 2
theme_override_constants/h_separation = 30
theme_override_constants/v_separation = 8
columns = 2

[node name="CrownsTitle" type="Label" parent="Card/VBox/StatsGrid"]
layout_mode = 2
size_flags_horizontal = 3
theme_override_colors/font_color = Color(0.6, 0.7, 0.85, 1)
theme_override_font_sizes/font_size = 18
text = "Crowns Collected:"

[node name="CrownsValue" type="Label" parent="Card/VBox/StatsGrid"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 0.9, 0.2, 1)
theme_override_font_sizes/font_size = 20
text = "5"

[node name="TimeTitle" type="Label" parent="Card/VBox/StatsGrid"]
layout_mode = 2
size_flags_horizontal = 3
theme_override_colors/font_color = Color(0.6, 0.7, 0.85, 1)
theme_override_font_sizes/font_size = 18
text = "Remaining Time:"

[node name="TimeValue" type="Label" parent="Card/VBox/StatsGrid"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 1, 1, 1)
theme_override_font_sizes/font_size = 20
text = "00:48"

[node name="BountyTitle" type="Label" parent="Card/VBox/StatsGrid"]
layout_mode = 2
size_flags_horizontal = 3
theme_override_colors/font_color = Color(0.6, 0.7, 0.85, 1)
theme_override_font_sizes/font_size = 18
text = "Total Bounty:"

[node name="BountyValue" type="Label" parent="Card/VBox/StatsGrid"]
layout_mode = 2
theme_override_colors/font_color = Color(0.3, 0.9, 0.4, 1)
theme_override_font_sizes/font_size = 20
text = "$500"

[node name="Buttons" type="VBoxContainer" parent="Card/VBox"]
layout_mode = 2
theme_override_constants/separation = 12

[node name="NextLevelButton" type="Button" parent="Card/VBox/Buttons"]
custom_minimum_size = Vector2(0, 52)
layout_mode = 2
theme_override_font_sizes/font_size = 22
text = "NEXT LEVEL >"

[node name="RetryButton" type="Button" parent="Card/VBox/Buttons"]
custom_minimum_size = Vector2(0, 48)
layout_mode = 2
theme_override_font_sizes/font_size = 18
text = "RETRY"

[node name="MainMenuButton" type="Button" parent="Card/VBox/Buttons"]
custom_minimum_size = Vector2(0, 46)
layout_mode = 2
theme_override_colors/font_color = Color(0.8, 0.85, 0.95, 1)
theme_override_font_sizes/font_size = 16
text = "MAIN MENU"
"""

# 8. Settings.tscn
settings_tscn = """[gd_scene load_steps=3 format=3]

[ext_resource type="Script" path="res://scripts/Settings.gd" id="1_settings"]

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_card"]
bg_color = Color(0.1, 0.14, 0.22, 0.95)
corner_radius_top_left = 18
corner_radius_top_right = 18
corner_radius_bottom_right = 18
corner_radius_bottom_left = 18
content_margin_left = 36.0
content_margin_top = 28.0
content_margin_right = 36.0
content_margin_bottom = 28.0

[node name="Settings" type="Control"]
layout_mode = 3
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
script = ExtResource("1_settings")

[node name="Background" type="ColorRect" parent="."]
layout_mode = 1
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
color = Color(0.06, 0.09, 0.16, 1)

[node name="HeaderLabel" type="Label" parent="."]
layout_mode = 1
anchors_preset = 5
anchor_left = 0.5
anchor_right = 0.5
offset_left = -200.0
offset_top = 30.0
offset_right = 200.0
offset_bottom = 70.0
grow_horizontal = 2
theme_override_colors/font_color = Color(1, 0.85, 0.2, 1)
theme_override_font_sizes/font_size = 32
text = "SETTINGS"
horizontal_alignment = 1

[node name="Card" type="PanelContainer" parent="."]
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -320.0
offset_top = -180.0
offset_right = 320.0
offset_bottom = 210.0
grow_horizontal = 2
grow_vertical = 2
theme_override_styles/panel = SubResource("StyleBoxFlat_card")

[node name="VBox" type="VBoxContainer" parent="Card"]
layout_mode = 2
theme_override_constants/separation = 18

[node name="SettingsList" type="VBoxContainer" parent="Card/VBox"]
layout_mode = 2
theme_override_constants/separation = 14

[node name="MusicBox" type="HBoxContainer" parent="Card/VBox/SettingsList"]
layout_mode = 2
theme_override_constants/separation = 16

[node name="MusicLabel" type="Label" parent="Card/VBox/SettingsList/MusicBox"]
custom_minimum_size = Vector2(140, 0)
layout_mode = 2
theme_override_font_sizes/font_size = 18
text = "Music Volume:"

[node name="MusicSlider" type="HSlider" parent="Card/VBox/SettingsList/MusicBox"]
layout_mode = 2
size_flags_horizontal = 3
size_flags_vertical = 4
value = 80.0

[node name="MusicCheckBox" type="CheckBox" parent="Card/VBox/SettingsList/MusicBox"]
layout_mode = 2
button_pressed = true
text = "On"

[node name="SFXBox" type="HBoxContainer" parent="Card/VBox/SettingsList"]
layout_mode = 2
theme_override_constants/separation = 16

[node name="SFXLabel" type="Label" parent="Card/VBox/SettingsList/SFXBox"]
custom_minimum_size = Vector2(140, 0)
layout_mode = 2
theme_override_font_sizes/font_size = 18
text = "SFX Volume:"

[node name="SFXSlider" type="HSlider" parent="Card/VBox/SettingsList/SFXBox"]
layout_mode = 2
size_flags_horizontal = 3
size_flags_vertical = 4
value = 90.0

[node name="SFXCheckBox" type="CheckBox" parent="Card/VBox/SettingsList/SFXBox"]
layout_mode = 2
button_pressed = true
text = "On"

[node name="OpacityBox" type="HBoxContainer" parent="Card/VBox/SettingsList"]
layout_mode = 2
theme_override_constants/separation = 16

[node name="OpacityLabel" type="Label" parent="Card/VBox/SettingsList/OpacityBox"]
custom_minimum_size = Vector2(140, 0)
layout_mode = 2
theme_override_font_sizes/font_size = 18
text = "Touch Controls:"

[node name="OpacitySlider" type="HSlider" parent="Card/VBox/SettingsList/OpacityBox"]
layout_mode = 2
size_flags_horizontal = 3
size_flags_vertical = 4
value = 85.0

[node name="Spacer" type="Control" parent="Card/VBox"]
custom_minimum_size = Vector2(0, 10)
layout_mode = 2

[node name="ResetButton" type="Button" parent="Card/VBox"]
custom_minimum_size = Vector2(0, 44)
layout_mode = 2
theme_override_colors/font_color = Color(0.9, 0.4, 0.4, 1)
text = "Reset Campaign Progression"

[node name="BackButton" type="Button" parent="."]
layout_mode = 1
anchors_preset = 2
anchor_top = 1.0
anchor_bottom = 1.0
offset_left = 40.0
offset_top = -80.0
offset_right = 160.0
offset_bottom = -30.0
grow_vertical = 0
theme_override_font_sizes/font_size = 18
text = "< BACK"
"""

# 9. Credits.tscn
credits_tscn = """[gd_scene load_steps=3 format=3]

[ext_resource type="Script" path="res://scripts/Credits.gd" id="1_credits"]

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_card"]
bg_color = Color(0.1, 0.14, 0.22, 0.95)
corner_radius_top_left = 18
corner_radius_top_right = 18
corner_radius_bottom_right = 18
corner_radius_bottom_left = 18
content_margin_left = 36.0
content_margin_top = 28.0
content_margin_right = 36.0
content_margin_bottom = 28.0

[node name="Credits" type="Control"]
layout_mode = 3
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
script = ExtResource("1_credits")

[node name="Background" type="ColorRect" parent="."]
layout_mode = 1
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
color = Color(0.06, 0.09, 0.16, 1)

[node name="HeaderLabel" type="Label" parent="."]
layout_mode = 1
anchors_preset = 5
anchor_left = 0.5
anchor_right = 0.5
offset_left = -200.0
offset_top = 30.0
offset_right = 200.0
offset_bottom = 70.0
grow_horizontal = 2
theme_override_colors/font_color = Color(1, 0.85, 0.2, 1)
theme_override_font_sizes/font_size = 32
text = "CREDITS"
horizontal_alignment = 1

[node name="Card" type="PanelContainer" parent="."]
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -340.0
offset_top = -180.0
offset_right = 340.0
offset_bottom = 200.0
grow_horizontal = 2
grow_vertical = 2
theme_override_styles/panel = SubResource("StyleBoxFlat_card")

[node name="VBox" type="VBoxContainer" parent="Card"]
layout_mode = 2
theme_override_constants/separation = 12
alignment = 1

[node name="CourseTitle" type="Label" parent="Card/VBox"]
layout_mode = 2
theme_override_colors/font_color = Color(0.3, 0.8, 1, 1)
theme_override_font_sizes/font_size = 20
text = "ITSD 85 - Mobile Game Development"
horizontal_alignment = 1

[node name="ProjectTitle" type="Label" parent="Card/VBox"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 0.85, 0.2, 1)
theme_override_font_sizes/font_size = 24
text = "Crown Rush: Arena Showdown"
horizontal_alignment = 1

[node name="TeamInfo" type="Label" parent="Card/VBox"]
layout_mode = 2
theme_override_colors/font_color = Color(0.8, 0.85, 0.95, 1)
theme_override_font_sizes/font_size = 15
text = "Developed as a complete laboratory demonstration featuring
sequential level progression, offline AI campaign, and local Wi-Fi multiplayer."
horizontal_alignment = 1
autowrap_mode = 3

[node name="TechInfo" type="Label" parent="Card/VBox"]
layout_mode = 2
theme_override_colors/font_color = Color(0.6, 0.7, 0.8, 1)
theme_override_font_sizes/font_size = 14
text = "Engine: Godot 4.7 Compatibility Renderer
Language: GDScript
Networking: ENetMultiplayerPeer High-Level API
Audio: Procedural 16-bit Synthesizer Engine"
horizontal_alignment = 1

[node name="BackButton" type="Button" parent="."]
layout_mode = 1
anchors_preset = 2
anchor_top = 1.0
anchor_bottom = 1.0
offset_left = 40.0
offset_top = -80.0
offset_right = 160.0
offset_bottom = -30.0
grow_vertical = 0
theme_override_font_sizes/font_size = 18
text = "< BACK"
"""

write_ui_file("TitleScreen.tscn", title_screen_tscn)
write_ui_file("MainMenu.tscn", main_menu_tscn)
write_ui_file("ModeSelect.tscn", mode_select_tscn)
write_ui_file("LevelSelect.tscn", level_select_tscn)
write_ui_file("Lobby.tscn", lobby_tscn)
write_ui_file("PauseMenu.tscn", pause_menu_tscn)
write_ui_file("Result.tscn", result_tscn)
write_ui_file("Settings.tscn", settings_tscn)
write_ui_file("Credits.tscn", credits_tscn)
print("All 9 UI scenes successfully built!")
