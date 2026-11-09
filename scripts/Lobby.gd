extends Control

## Crown Rush: Arena Showdown - Online Multiplayer Wi-Fi Lobby
## Enables local Wi-Fi device discovery, host session creation, and IP guest join.

@onready var host_btn: Button = $Content/Buttons/HostButton
@onready var join_btn: Button = $Content/Buttons/JoinButton
@onready var ip_edit: LineEdit = $Content/JoinBox/IPLineEdit
@onready var back_btn: Button = $BackButton
@onready var status_label: Label = $Content/StatusLabel
@onready var host_info_box: PanelContainer = $Content/HostInfoBox
@onready var host_ip_label: Label = $Content/HostInfoBox/VBox/HostIPLabel
@onready var join_box: HBoxContainer = $Content/JoinBox

func _ready() -> void:
	host_btn.pressed.connect(_on_host_pressed)
	join_btn.pressed.connect(_on_join_pressed)
	back_btn.pressed.connect(_on_back_pressed)
	
	Net.host_started.connect(_on_host_started)
	Net.connect_failed.connect(_on_connect_failed)
	Net.match_disconnected.connect(_on_match_disconnected)
	Net.peer_joined.connect(_on_peer_joined)
	Net.connected_ok.connect(_on_connected_ok)
	
	host_info_box.visible = false
	status_label.text = "Select Host or Join to start a local Wi-Fi 2-player match."
	
	# Pre-populate IP Edit with common local gateway prefix if empty
	var detected_ip: String = Net.get_primary_ip()
	if detected_ip != "127.0.0.1":
		var parts: PackedStringArray = detected_ip.split(".")
		if parts.size() == 4:
			ip_edit.placeholder_text = parts[0] + "." + parts[1] + "." + parts[2] + ".X"
	else:
		ip_edit.placeholder_text = "192.168.1.X"

func _on_host_pressed() -> void:
	AudioManager.play_click()
	status_label.text = "Starting host server..."
	status_label.modulate = Color.WHITE
	
	var err: Error = Net.host_game(7777)
	if err != OK:
		status_label.text = "Failed to create host server. (Error code: " + str(err) + ")"
		status_label.modulate = Color(1.0, 0.4, 0.4, 1.0)
		return

func _on_host_started(ips: Array[String], port: int) -> void:
	host_info_box.visible = true
	var ip_string: String = "\n".join(ips)
	host_ip_label.text = "Local Wi-Fi IP Address:\n" + ip_string + "\nPort: " + str(port)
	status_label.text = "Hosting active! Waiting for Player 2 to join on the same Wi-Fi..."
	status_label.modulate = Color(0.4, 0.9, 0.5, 1.0)
	
	host_btn.disabled = true
	join_btn.disabled = true
	ip_edit.editable = false

func _on_join_pressed() -> void:
	AudioManager.play_click()
	var target_ip: String = ip_edit.text.strip_edges()
	if target_ip.is_empty():
		status_label.text = "Please enter the host's IP address displayed on their phone screen."
		status_label.modulate = Color(1.0, 0.7, 0.3, 1.0)
		return
		
	status_label.text = "Connecting to " + target_ip + ":7777..."
	status_label.modulate = Color.WHITE
	
	host_btn.disabled = true
	join_btn.disabled = true
	
	var err: Error = Net.join_game(target_ip, 7777)
	if err != OK:
		_on_connect_failed("Unable to connect. Check that both devices are connected to the same Wi-Fi network and verify the host IP address.")

func _on_connected_ok() -> void:
	status_label.text = "Connected to host! Starting arena match..."
	status_label.modulate = Color(0.3, 1.0, 0.4, 1.0)

func _on_peer_joined(_peer_id: int) -> void:
	status_label.text = "Player 2 joined! Launching arena showdown..."
	status_label.modulate = Color(0.3, 1.0, 0.4, 1.0)

func _on_connect_failed(err_msg: String) -> void:
	status_label.text = err_msg
	status_label.modulate = Color(1.0, 0.4, 0.4, 1.0)
	host_btn.disabled = false
	join_btn.disabled = false
	ip_edit.editable = true

func _on_match_disconnected(reason: String) -> void:
	status_label.text = reason
	status_label.modulate = Color(1.0, 0.4, 0.4, 1.0)
	host_btn.disabled = false
	join_btn.disabled = false
	ip_edit.editable = true
	host_info_box.visible = false

func _on_back_pressed() -> void:
	AudioManager.play_click()
	Net.disconnect_match()
	get_tree().change_scene_to_file("res://scenes/ui/ModeSelect.tscn")
