extends Control

## Crown Rush: Arena Showdown - Online Multiplayer Wi-Fi Lobby

@onready var host_btn: Button = get_node_or_null("Card/Content/Buttons/HostButton")
@onready var join_btn: Button = get_node_or_null("Card/Content/Buttons/JoinButton")
@onready var start_match_btn: Button = get_node_or_null("Card/Content/HostInfoBox/VBox/StartMatchButton")
@onready var ip_edit: LineEdit = get_node_or_null("Card/Content/JoinBox/IPLineEdit")
@onready var back_btn: Button = $BackButton
@onready var status_label: Label = get_node_or_null("Card/Content/StatusLabel")
@onready var host_info_box: PanelContainer = get_node_or_null("Card/Content/HostInfoBox")
@onready var host_ip_label: Label = get_node_or_null("Card/Content/HostInfoBox/VBox/HostIPLabel")
@onready var player_count_label: Label = get_node_or_null("Card/Content/HostInfoBox/VBox/PlayerCountLabel")
@onready var join_box: HBoxContainer = get_node_or_null("Card/Content/JoinBox")

var join_attempt_id: int = 0

func _ready() -> void:
	if host_btn:
		host_btn.pressed.connect(_on_host_pressed)
	if join_btn:
		join_btn.pressed.connect(_on_join_pressed)
	if start_match_btn:
		start_match_btn.pressed.connect(_on_start_match_pressed)
	if back_btn:
		back_btn.pressed.connect(_on_back_pressed)
	
	Net.host_started.connect(_on_host_started)
	Net.connect_failed.connect(_on_connect_failed)
	Net.match_disconnected.connect(_on_match_disconnected)
	Net.peer_joined.connect(_on_peer_joined)
	Net.connected_ok.connect(_on_connected_ok)
	Net.match_start_requested.connect(_on_match_start_requested)
	Net.lobby_updated.connect(_on_lobby_updated)
	
	if host_info_box:
		host_info_box.visible = false
	if status_label:
		status_label.text = "Host or join on the same Wi-Fi. Matches support 2-4 players."
	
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
		host_ip_label.text = "Local Wi-Fi IP addresses:\n" + ip_string + "\nPort: " + str(port)
	if status_label:
		status_label.text = "Hosting active. Invite 1-3 players on the same Wi-Fi."
		status_label.modulate = Color(0.4, 0.95, 0.5, 1.0)
	
	if host_btn:
		host_btn.disabled = true
	if join_btn:
		join_btn.disabled = true
	if ip_edit:
		ip_edit.editable = false
	_on_lobby_updated(Net.get_active_player_ids())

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
		return
	join_attempt_id += 1
	var current_attempt: int = join_attempt_id
	get_tree().create_timer(12.0).timeout.connect(func():
		if current_attempt != join_attempt_id or Net.is_connected_to_match or Net.peer == null:
			return
		Net.disconnect_match()
		_on_connect_failed("Connection timed out. Check the host IP, Wi-Fi network, and router client isolation, then try again.")
	)

func _on_connected_ok() -> void:
	join_attempt_id += 1
	if host_info_box:
		host_info_box.visible = true
	if host_ip_label:
		host_ip_label.text = "Connected to host:\n" + Net.host_ip + "\nPort: 7777"
	if status_label:
		status_label.text = "Connected. Waiting for the host to start the match."
		status_label.modulate = Color(0.3, 1.0, 0.4, 1.0)

func _on_peer_joined(peer_id: int) -> void:
	if status_label:
		status_label.text = "Player " + str(peer_id) + " joined."
		status_label.modulate = Color(0.3, 1.0, 0.4, 1.0)

func _on_lobby_updated(player_ids: Array[int]) -> void:
	if player_count_label:
		player_count_label.text = "Players connected: " + str(player_ids.size()) + " / " + str(Net.MAX_PLAYERS)
	if start_match_btn:
		start_match_btn.visible = Net.is_host
		start_match_btn.disabled = not Net.is_host or player_ids.size() < 2 or Net.is_match_started
	if status_label and Net.is_host and not Net.is_match_started:
		if player_ids.size() < 2:
			status_label.text = "Waiting for at least one more player."
		else:
			status_label.text = str(player_ids.size()) + " players connected. Start when ready."
	elif status_label and not Net.is_host and not Net.is_match_started:
		status_label.text = "Connected. " + str(player_ids.size()) + " / " + str(Net.MAX_PLAYERS) + " players. Waiting for the host to start."

func _on_start_match_pressed() -> void:
	AudioManager.play_click()
	if Net.request_start_match():
		if status_label:
			status_label.text = "Starting match..."
		if start_match_btn:
			start_match_btn.disabled = true

func _on_match_start_requested() -> void:
	SceneTransitions.change_to(Net.ONLINE_ARENA_PATH)

func _on_connect_failed(err_msg: String) -> void:
	join_attempt_id += 1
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
	join_attempt_id += 1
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
	SceneTransitions.change_to(GameState.menu_return_scene)