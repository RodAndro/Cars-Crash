import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
UI_DIR = os.path.join(BASE_DIR, "scenes", "ui")
SCRIPTS_DIR = os.path.join(BASE_DIR, "scripts")

def write_file(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip())
    print("Wrote:", os.path.relpath(path, BASE_DIR))

# 1. Update scripts/LevelSelect.gd
level_select_gd = """extends Control

## Crown Rush: Arena Showdown - Campaign Level Selection
## Enforces sequential level unlocking, displays 3-star ratings, high scores,
## and provides detailed objective mission briefings before starting.

@onready var back_btn: Button = $BackButton
@onready var start_battle_btn: Button = get_node_or_null("InfoPanel/VBox/StartBattleButton")
@onready var level_buttons_container: HBoxContainer = $LevelCardsScroll/LevelCardsContainer

@onready var info_title_label: Label = get_node_or_null("InfoPanel/VBox/HeaderRow/LevelTitle")
@onready var info_desc_label: Label = get_node_or_null("InfoPanel/VBox/LevelDesc")
@onready var info_goal_label: Label = get_node_or_null("InfoPanel/VBox/StatsGrid/GoalValue")
@onready var info_time_label: Label = get_node_or_null("InfoPanel/VBox/StatsGrid/TimeValue")
@onready var info_enemies_label: Label = get_node_or_null("InfoPanel/VBox/StatsGrid/EnemiesValue")
@onready var info_diff_label: Label = get_node_or_null("InfoPanel/VBox/HeaderRow/DiffValue")

var selected_level: int = 1
var star_filled_tex: Texture2D = preload("res://assets/icons/icon_star_filled.svg")
var star_empty_tex: Texture2D = preload("res://assets/icons/icon_star_empty.svg")

func _ready() -> void:
	if back_btn:
		back_btn.pressed.connect(_on_back_pressed)
	if start_battle_btn:
		start_battle_btn.pressed.connect(_on_start_battle_pressed)
	
	_setup_level_cards()
	_select_level(GameState.unlocked_level)

func _setup_level_cards() -> void:
	for lvl in range(1, 6):
		var card_btn: Button = level_buttons_container.get_node_or_null("LevelCard" + str(lvl))
		if card_btn == null:
			continue
			
		var is_unlocked: bool = (lvl <= GameState.unlocked_level)
		card_btn.disabled = not is_unlocked
		
		# Star icons and lock
		var lock_icon: TextureRect = card_btn.get_node_or_null("LockIcon")
		var stars_box: HBoxContainer = card_btn.get_node_or_null("StarsBox")
		
		if lock_icon:
			lock_icon.visible = not is_unlocked
		if stars_box:
			stars_box.visible = is_unlocked
			var stars_earned: int = GameState.level_stars.get(lvl, 0)
			for s in range(3):
				var star_rect: TextureRect = stars_box.get_node_or_null("Star" + str(s + 1))
				if star_rect:
					star_rect.texture = star_filled_tex if (s < stars_earned) else star_empty_tex
					
		var lvl_idx: int = lvl
		card_btn.pressed.connect(func(): _select_level(lvl_idx))

func _select_level(lvl: int) -> void:
	if lvl > GameState.unlocked_level:
		return
		
	selected_level = lvl
	GameState.current_level_index = lvl
	var cfg: Dictionary = GameState.get_level_config(lvl)
	
	if info_title_label:
		info_title_label.text = "LEVEL " + str(lvl) + ": " + cfg.get("name", "")
	if info_desc_label:
		info_desc_label.text = cfg.get("description", "")
	if info_goal_label:
		info_goal_label.text = str(cfg.get("goal", 5)) + " Crowns"
	if info_time_label:
		info_time_label.text = str(int(cfg.get("time_limit", 90))) + " Seconds"
	if info_enemies_label:
		info_enemies_label.text = str(cfg.get("enemies", 1)) + " Vehicles"
	if info_diff_label:
		info_diff_label.text = "Difficulty: " + cfg.get("difficulty", "Easy")
	
	AudioManager.play_click()

func _on_start_battle_pressed() -> void:
	AudioManager.play_click()
	var cfg: Dictionary = GameState.get_level_config(selected_level)
	var scene_path: String = cfg.get("scene", "res://scenes/levels/Level01.tscn")
	get_tree().change_scene_to_file(scene_path)

func _on_back_pressed() -> void:
	AudioManager.play_click()
	get_tree().change_scene_to_file("res://scenes/ui/ModeSelect.tscn")
"""

# 2. Lobby.tscn (Modern Wi-Fi matchmaking hub)
lobby_tscn = """[gd_scene load_steps=8 format=3]

[ext_resource type="Script" path="res://scripts/Lobby.gd" id="1_lobby"]

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_card"]
bg_color = Color(0.08, 0.12, 0.2, 0.94)
border_width_left = 2
border_width_top = 2
border_width_right = 2
border_width_bottom = 4
border_color = Color(0.2, 0.35, 0.55, 0.7)
corner_radius_top_left = 20
corner_radius_top_right = 20
corner_radius_bottom_right = 20
corner_radius_bottom_left = 20
content_margin_left = 32.0
content_margin_top = 26.0
content_margin_right = 32.0
content_margin_bottom = 26.0
shadow_color = Color(0, 0, 0, 0.45)
shadow_size = 12

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_host_box"]
bg_color = Color(0.06, 0.09, 0.15, 0.9)
border_width_left = 1
border_width_top = 1
border_width_right = 1
border_width_bottom = 2
border_color = Color(0.2, 0.7, 0.4, 0.7)
corner_radius_top_left = 12
corner_radius_top_right = 12
corner_radius_bottom_right = 12
corner_radius_bottom_left = 12
content_margin_left = 18.0
content_margin_top = 14.0
content_margin_right = 18.0
content_margin_bottom = 14.0

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_btn_host"]
bg_color = Color(0.12, 0.65, 0.32, 1)
border_width_left = 2
border_width_top = 2
border_width_right = 2
border_width_bottom = 4
border_color = Color(0.4, 0.95, 0.55, 1)
corner_radius_top_left = 12
corner_radius_top_right = 12
corner_radius_bottom_right = 12
corner_radius_bottom_left = 12

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_btn_join"]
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

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_input"]
bg_color = Color(0.05, 0.08, 0.14, 0.9)
border_width_left = 1
border_width_top = 1
border_width_right = 1
border_width_bottom = 1
border_color = Color(0.25, 0.4, 0.6, 0.7)
corner_radius_top_left = 10
corner_radius_top_right = 10
corner_radius_bottom_right = 10
corner_radius_bottom_left = 10
content_margin_left = 14.0
content_margin_right = 14.0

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
color = Color(0.05, 0.07, 0.13, 1)

[node name="HeaderLabel" type="Label" parent="."]
layout_mode = 1
anchors_preset = 5
anchor_left = 0.5
anchor_right = 0.5
offset_left = -300.0
offset_top = 28.0
offset_right = 300.0
offset_bottom = 68.0
grow_horizontal = 2
theme_override_colors/font_color = Color(1, 0.88, 0.25, 1)
theme_override_colors/font_outline_color = Color(0.35, 0.2, 0.05, 1)
theme_override_constants/outline_size = 3
theme_override_font_sizes/font_size = 32
text = "LOCAL WI-FI MULTIPLAYER"
horizontal_alignment = 1

[node name="Card" type="PanelContainer" parent="."]
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -380.0
offset_top = -200.0
offset_right = 380.0
offset_bottom = 220.0
grow_horizontal = 2
grow_vertical = 2
theme_override_styles/panel = SubResource("StyleBoxFlat_card")

[node name="Content" type="VBoxContainer" parent="Card"]
layout_mode = 2
theme_override_constants/separation = 16
alignment = 1

[node name="StatusLabel" type="Label" parent="Card/Content"]
custom_minimum_size = Vector2(0, 48)
layout_mode = 2
theme_override_colors/font_color = Color(0.8, 0.9, 1, 1)
theme_override_font_sizes/font_size = 16
text = "Select Host or Join to start a local Wi-Fi 2-player match."
horizontal_alignment = 1
vertical_alignment = 1
autowrap_mode = 3

[node name="Buttons" type="HBoxContainer" parent="Card/Content"]
layout_mode = 2
theme_override_constants/separation = 20
alignment = 1

[node name="HostButton" type="Button" parent="Card/Content/Buttons"]
custom_minimum_size = Vector2(230, 56)
layout_mode = 2
theme_override_font_sizes/font_size = 20
theme_override_styles/normal = SubResource("StyleBoxFlat_btn_host")
text = "HOST MATCH"

[node name="JoinButton" type="Button" parent="Card/Content/Buttons"]
custom_minimum_size = Vector2(230, 56)
layout_mode = 2
theme_override_font_sizes/font_size = 20
theme_override_styles/normal = SubResource("StyleBoxFlat_btn_join")
text = "JOIN MATCH"

[node name="JoinBox" type="HBoxContainer" parent="Card/Content"]
layout_mode = 2
theme_override_constants/separation = 12
alignment = 1

[node name="IPLabel" type="Label" parent="Card/Content/JoinBox"]
layout_mode = 2
theme_override_colors/font_color = Color(0.7, 0.85, 1, 1)
theme_override_font_sizes/font_size = 17
text = "Host IP Address:"

[node name="IPLineEdit" type="LineEdit" parent="Card/Content/JoinBox"]
custom_minimum_size = Vector2(260, 46)
layout_mode = 2
theme_override_font_sizes/font_size = 18
theme_override_styles/normal = SubResource("StyleBoxFlat_input")
placeholder_text = "192.168.1.X"
alignment = 1

[node name="HostInfoBox" type="PanelContainer" parent="Card/Content"]
visible = false
layout_mode = 2
theme_override_styles/panel = SubResource("StyleBoxFlat_host_box")

[node name="VBox" type="VBoxContainer" parent="Card/Content/HostInfoBox"]
layout_mode = 2
theme_override_constants/separation = 6

[node name="HostIPLabel" type="Label" parent="Card/Content/HostInfoBox/VBox"]
layout_mode = 2
theme_override_colors/font_color = Color(0.35, 0.95, 0.5, 1)
theme_override_font_sizes/font_size = 18
text = "Local Wi-Fi IP Address:"
horizontal_alignment = 1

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

# Update scripts/Lobby.gd to use get_node_or_null safely with new card wrapper
lobby_gd = """extends Control

## Crown Rush: Arena Showdown - Online Multiplayer Wi-Fi Lobby

@onready var host_btn: Button = get_node_or_null("Card/Content/Buttons/HostButton")
@onready var join_btn: Button = get_node_or_null("Card/Content/Buttons/JoinButton")
@onready var ip_edit: LineEdit = get_node_or_null("Card/Content/JoinBox/IPLineEdit")
@onready var back_btn: Button = $BackButton
@onready var status_label: Label = get_node_or_null("Card/Content/StatusLabel")
@onready var host_info_box: PanelContainer = get_node_or_null("Card/Content/HostInfoBox")
@onready var host_ip_label: Label = get_node_or_null("Card/Content/HostInfoBox/VBox/HostIPLabel")
@onready var join_box: HBoxContainer = get_node_or_null("Card/Content/JoinBox")

func _ready() -> void:
	if host_btn:
		host_btn.pressed.connect(_on_host_pressed)
	if join_btn:
		join_btn.pressed.connect(_on_join_pressed)
	if back_btn:
		back_btn.pressed.connect(_on_back_pressed)
	
	Net.host_started.connect(_on_host_started)
	Net.connect_failed.connect(_on_connect_failed)
	Net.match_disconnected.connect(_on_match_disconnected)
	Net.peer_joined.connect(_on_peer_joined)
	Net.connected_ok.connect(_on_connected_ok)
	
	if host_info_box:
		host_info_box.visible = false
	if status_label:
		status_label.text = "Select Host or Join to start a local Wi-Fi 2-player match."
	
	var detected_ip: String = Net.get_primary_ip()
	if detected_ip != "127.0.0.1" and ip_edit:
		var parts: PackedStringArray = detected_ip.split(".")
		if parts.size() == 4:
			ip_edit.placeholder_text = parts[0] + "." + parts[1] + "." + parts[2] + ".X"
	elif ip_edit:
		ip_edit.placeholder_text = "192.168.1.X"

func _on_host_pressed() -> void:
	AudioManager.play_click()
	if status_label:
		status_label.text = "Starting host server..."
		status_label.modulate = Color.WHITE
	
	var err: Error = Net.host_game(7777)
	if err != OK and status_label:
		status_label.text = "Failed to create host server. (Error code: " + str(err) + ")"
		status_label.modulate = Color(1.0, 0.4, 0.4, 1.0)
		return

func _on_host_started(ips: Array[String], port: int) -> void:
	if host_info_box:
		host_info_box.visible = true
	var ip_string: String = "\\n".join(ips)
	if host_ip_label:
		host_ip_label.text = "Local Wi-Fi IP Address:\\n" + ip_string + "\\nPort: " + str(port)
	if status_label:
		status_label.text = "Hosting active! Waiting for Player 2 to join on the same Wi-Fi..."
		status_label.modulate = Color(0.4, 0.95, 0.5, 1.0)
	
	if host_btn:
		host_btn.disabled = true
	if join_btn:
		join_btn.disabled = true
	if ip_edit:
		ip_edit.editable = false

func _on_join_pressed() -> void:
	AudioManager.play_click()
	if not ip_edit:
		return
	var target_ip: String = ip_edit.text.strip_edges()
	if target_ip.is_empty():
		if status_label:
			status_label.text = "Please enter the host's IP address displayed on their phone screen."
			status_label.modulate = Color(1.0, 0.7, 0.3, 1.0)
		return
		
	if status_label:
		status_label.text = "Connecting to " + target_ip + ":7777..."
		status_label.modulate = Color.WHITE
	
	if host_btn:
		host_btn.disabled = true
	if join_btn:
		join_btn.disabled = true
	
	var err: Error = Net.join_game(target_ip, 7777)
	if err != OK:
		_on_connect_failed("Unable to connect. Check that both devices are connected to the same Wi-Fi network and verify the host IP address.")

func _on_connected_ok() -> void:
	if status_label:
		status_label.text = "Connected to host! Starting arena match..."
		status_label.modulate = Color(0.3, 1.0, 0.4, 1.0)

func _on_peer_joined(_peer_id: int) -> void:
	if status_label:
		status_label.text = "Player 2 joined! Launching arena showdown..."
		status_label.modulate = Color(0.3, 1.0, 0.4, 1.0)

func _on_connect_failed(err_msg: String) -> void:
	if status_label:
		status_label.text = err_msg
		status_label.modulate = Color(1.0, 0.4, 0.4, 1.0)
	if host_btn:
		host_btn.disabled = false
	if join_btn:
		join_btn.disabled = false
	if ip_edit:
		ip_edit.editable = true

func _on_match_disconnected(reason: String) -> void:
	if status_label:
		status_label.text = reason
		status_label.modulate = Color(1.0, 0.4, 0.4, 1.0)
	if host_btn:
		host_btn.disabled = false
	if join_btn:
		join_btn.disabled = false
	if ip_edit:
		ip_edit.editable = true
	if host_info_box:
		host_info_box.visible = false

func _on_back_pressed() -> void:
	AudioManager.play_click()
	Net.disconnect_match()
	get_tree().change_scene_to_file("res://scenes/ui/ModeSelect.tscn")
"""

# 3. PauseMenu.tscn (Sleek dark glass modal)
pause_menu_tscn = """[gd_scene load_steps=5 format=3]

[ext_resource type="Script" path="res://scripts/PauseMenu.gd" id="1_pause"]

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_card"]
bg_color = Color(0.06, 0.09, 0.16, 0.96)
border_width_left = 2
border_width_top = 2
border_width_right = 2
border_width_bottom = 4
border_color = Color(0.2, 0.35, 0.55, 0.8)
corner_radius_top_left = 20
corner_radius_top_right = 20
corner_radius_bottom_right = 20
corner_radius_bottom_left = 20
content_margin_left = 36.0
content_margin_top = 30.0
content_margin_right = 36.0
content_margin_bottom = 30.0
shadow_color = Color(0, 0, 0, 0.55)
shadow_size = 14

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_resume"]
bg_color = Color(0.12, 0.65, 0.32, 1)
border_width_left = 2
border_width_top = 2
border_width_right = 2
border_width_bottom = 4
border_color = Color(0.4, 0.95, 0.55, 1)
corner_radius_top_left = 12
corner_radius_top_right = 12
corner_radius_bottom_right = 12
corner_radius_bottom_left = 12

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_secondary"]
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

[node name="PauseMenu" type="CanvasLayer"]
process_mode = 3
script = ExtResource("1_pause")

[node name="DimOverlay" type="ColorRect" parent="."]
anchors_preset = 15
anchor_right = 1.0
anchor_bottom = 1.0
grow_horizontal = 2
grow_vertical = 2
color = Color(0.02, 0.04, 0.08, 0.72)

[node name="CenterCard" type="PanelContainer" parent="."]
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -200.0
offset_top = -190.0
offset_right = 200.0
offset_bottom = 190.0
grow_horizontal = 2
grow_vertical = 2
theme_override_styles/panel = SubResource("StyleBoxFlat_card")

[node name="VBox" type="VBoxContainer" parent="CenterCard"]
layout_mode = 2
theme_override_constants/separation = 16
alignment = 1

[node name="Title" type="Label" parent="CenterCard/VBox"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 0.88, 0.25, 1)
theme_override_colors/font_outline_color = Color(0.35, 0.2, 0.05, 1)
theme_override_constants/outline_size = 2
theme_override_font_sizes/font_size = 28
text = "GAME PAUSED"
horizontal_alignment = 1

[node name="ResumeButton" type="Button" parent="CenterCard/VBox"]
custom_minimum_size = Vector2(0, 52)
layout_mode = 2
theme_override_font_sizes/font_size = 20
theme_override_styles/normal = SubResource("StyleBoxFlat_resume")
text = "RESUME"

[node name="RestartButton" type="Button" parent="CenterCard/VBox"]
custom_minimum_size = Vector2(0, 50)
layout_mode = 2
theme_override_font_sizes/font_size = 19
theme_override_styles/normal = SubResource("StyleBoxFlat_secondary")
text = "RESTART"

[node name="SoundToggle" type="CheckButton" parent="CenterCard/VBox"]
layout_mode = 2
theme_override_font_sizes/font_size = 18
button_pressed = true
text = "Sound & Music"

[node name="MainMenuButton" type="Button" parent="CenterCard/VBox"]
custom_minimum_size = Vector2(0, 48)
layout_mode = 2
theme_override_colors/font_color = Color(1, 0.45, 0.45, 1)
theme_override_font_sizes/font_size = 18
theme_override_styles/normal = SubResource("StyleBoxFlat_secondary")
text = "MAIN MENU"
"""

# 4. Result.tscn (Victory/Defeat celebration)
result_tscn = """[gd_scene load_steps=8 format=3]

[ext_resource type="Script" path="res://scripts/ResultManager.gd" id="1_result"]
[ext_resource type="Texture2D" path="res://assets/icons/icon_star_filled.svg" id="2_sfill"]
[ext_resource type="Texture2D" path="res://assets/icons/icon_star_empty.svg" id="3_sempty"]

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_card"]
bg_color = Color(0.06, 0.09, 0.16, 0.96)
border_width_left = 2
border_width_top = 2
border_width_right = 2
border_width_bottom = 4
border_color = Color(0.2, 0.35, 0.55, 0.8)
corner_radius_top_left = 22
corner_radius_top_right = 22
corner_radius_bottom_right = 22
corner_radius_bottom_left = 22
content_margin_left = 38.0
content_margin_top = 30.0
content_margin_right = 38.0
content_margin_bottom = 30.0
shadow_color = Color(0, 0, 0, 0.55)
shadow_size = 14

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_btn_next"]
bg_color = Color(0.12, 0.65, 0.32, 1)
border_width_left = 2
border_width_top = 2
border_width_right = 2
border_width_bottom = 4
border_color = Color(0.4, 0.95, 0.55, 1)
corner_radius_top_left = 12
corner_radius_top_right = 12
corner_radius_bottom_right = 12
corner_radius_bottom_left = 12

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_btn_retry"]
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

[sub_resource type="StyleBoxFlat" id="StyleBoxFlat_btn_menu"]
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
color = Color(0.04, 0.06, 0.11, 0.85)

[node name="Card" type="PanelContainer" parent="."]
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -280.0
offset_top = -250.0
offset_right = 280.0
offset_bottom = 250.0
grow_horizontal = 2
grow_vertical = 2
theme_override_styles/panel = SubResource("StyleBoxFlat_card")

[node name="VBox" type="VBoxContainer" parent="Card"]
layout_mode = 2
theme_override_constants/separation = 16
alignment = 1

[node name="TitleLabel" type="Label" parent="Card/VBox"]
layout_mode = 2
theme_override_colors/font_color = Color(0.35, 0.95, 0.5, 1)
theme_override_font_sizes/font_size = 38
text = "LEVEL CLEARED!"
horizontal_alignment = 1

[node name="ReasonLabel" type="Label" parent="Card/VBox"]
layout_mode = 2
theme_override_colors/font_color = Color(0.7, 0.85, 1, 1)
theme_override_font_sizes/font_size = 18
text = "Objective Complete!"
horizontal_alignment = 1

[node name="StarsContainer" type="HBoxContainer" parent="Card/VBox"]
layout_mode = 2
theme_override_constants/separation = 18
alignment = 1

[node name="Star1" type="TextureRect" parent="Card/VBox/StarsContainer"]
custom_minimum_size = Vector2(52, 52)
layout_mode = 2
texture = ExtResource("2_sfill")
expand_mode = 1

[node name="Star2" type="TextureRect" parent="Card/VBox/StarsContainer"]
custom_minimum_size = Vector2(52, 52)
layout_mode = 2
texture = ExtResource("2_sfill")
expand_mode = 1

[node name="Star3" type="TextureRect" parent="Card/VBox/StarsContainer"]
custom_minimum_size = Vector2(52, 52)
layout_mode = 2
texture = ExtResource("3_sempty")
expand_mode = 1

[node name="StatsGrid" type="GridContainer" parent="Card/VBox"]
layout_mode = 2
theme_override_constants/h_separation = 32
theme_override_constants/v_separation = 8
columns = 2

[node name="CrownsTitle" type="Label" parent="Card/VBox/StatsGrid"]
layout_mode = 2
size_flags_horizontal = 3
theme_override_colors/font_color = Color(0.6, 0.72, 0.88, 1)
theme_override_font_sizes/font_size = 18
text = "Crowns Collected:"

[node name="CrownsValue" type="Label" parent="Card/VBox/StatsGrid"]
layout_mode = 2
theme_override_colors/font_color = Color(1, 0.9, 0.25, 1)
theme_override_font_sizes/font_size = 20
text = "5"

[node name="TimeTitle" type="Label" parent="Card/VBox/StatsGrid"]
layout_mode = 2
size_flags_horizontal = 3
theme_override_colors/font_color = Color(0.6, 0.72, 0.88, 1)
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
theme_override_colors/font_color = Color(0.6, 0.72, 0.88, 1)
theme_override_font_sizes/font_size = 18
text = "Total Bounty:"

[node name="BountyValue" type="Label" parent="Card/VBox/StatsGrid"]
layout_mode = 2
theme_override_colors/font_color = Color(0.35, 0.95, 0.5, 1)
theme_override_font_sizes/font_size = 20
text = "$500"

[node name="Buttons" type="VBoxContainer" parent="Card/VBox"]
layout_mode = 2
theme_override_constants/separation = 12

[node name="NextLevelButton" type="Button" parent="Card/VBox/Buttons"]
custom_minimum_size = Vector2(0, 54)
layout_mode = 2
theme_override_font_sizes/font_size = 22
theme_override_styles/normal = SubResource("StyleBoxFlat_btn_next")
text = "NEXT LEVEL  ▶"

[node name="RetryButton" type="Button" parent="Card/VBox/Buttons"]
custom_minimum_size = Vector2(0, 48)
layout_mode = 2
theme_override_font_sizes/font_size = 19
theme_override_styles/normal = SubResource("StyleBoxFlat_btn_retry")
text = "RETRY"

[node name="MainMenuButton" type="Button" parent="Card/VBox/Buttons"]
custom_minimum_size = Vector2(0, 46)
layout_mode = 2
theme_override_colors/font_color = Color(0.85, 0.9, 0.98, 1)
theme_override_font_sizes/font_size = 17
theme_override_styles/normal = SubResource("StyleBoxFlat_btn_menu")
text = "MAIN MENU"
"""

write_file(os.path.join(SCRIPTS_DIR, "LevelSelect.gd"), level_select_gd)
write_file(os.path.join(UI_DIR, "Lobby.tscn"), lobby_tscn)
write_file(os.path.join(SCRIPTS_DIR, "Lobby.gd"), lobby_gd)
write_file(os.path.join(UI_DIR, "PauseMenu.tscn"), pause_menu_tscn)
write_file(os.path.join(UI_DIR, "Result.tscn"), result_tscn)
print("Updated LevelSelect script, Lobby, PauseMenu, and Result scenes.")
