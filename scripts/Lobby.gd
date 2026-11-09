extends Control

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
	var ip_string: String = "\n".join(ips)
	if host_ip_label:
		host_ip_label.text = "Local Wi-Fi IP Address:\n" + ip_string + "\nPort: " + str(port)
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