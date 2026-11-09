extends Node

## Crown Rush: Arena Showdown - Net Autoload
## Handles high-level ENet peer networking for local Wi-Fi 2-player arena battles.

const DEFAULT_PORT: int = 7777
const MAX_PLAYERS: int = 2
const ONLINE_ARENA_PATH: String = "res://scenes/levels/OnlineArena.tscn"

# State
var peer: ENetMultiplayerPeer = null
var is_host: bool = false
var is_connected_to_match: bool = false
var opponent_peer_id: int = 0
var local_peer_id: int = 1
var host_ip: String = ""

# Signals for UI and Gameplay handlers
signal host_started(ip_list: Array[String], port: int)
signal peer_joined(peer_id: int)
signal peer_left(peer_id: int)
signal connected_ok
signal connect_failed(error_message: String)
signal match_disconnected(reason: String)
signal match_start_requested

func _ready() -> void:
	# Connect to Godot multiplayer signals
	multiplayer.peer_connected.connect(_on_peer_connected)
	multiplayer.peer_disconnected.connect(_on_peer_disconnected)
	multiplayer.connected_to_server.connect(_on_connected_to_server)
	multiplayer.connection_failed.connect(_on_connection_failed)
	multiplayer.server_disconnected.connect(_on_server_disconnected)

## Starts hosting a multiplayer match on the given port
func host_game(port: int = DEFAULT_PORT) -> Error:
	disconnect_match()
	peer = ENetMultiplayerPeer.new()
	var err: Error = peer.create_server(port, MAX_PLAYERS)
	if err != OK:
		peer = null
		return err
	
	multiplayer.multiplayer_peer = peer
	is_host = true
	is_connected_to_match = false
	local_peer_id = 1
	opponent_peer_id = 0
	
	var ips: Array[String] = get_local_ip_addresses()
	emit_signal("host_started", ips, port)
	return OK

## Connects to a host game at the target IP address and port
func join_game(ip: String, port: int = DEFAULT_PORT) -> Error:
	disconnect_match()
	var clean_ip: String = ip.strip_edges()
	if clean_ip.is_empty():
		clean_ip = "127.0.0.1"
	
	host_ip = clean_ip
	peer = ENetMultiplayerPeer.new()
	var err: Error = peer.create_client(clean_ip, port)
	if err != OK:
		peer = null
		emit_signal("connect_failed", "Unable to connect. Check that both devices are connected to the same Wi-Fi network and verify the host IP address.")
		return err
		
	multiplayer.multiplayer_peer = peer
	is_host = false
	is_connected_to_match = false
	local_peer_id = 0
	return OK

## Safely closes the network session and cleans up resources
func disconnect_match(reason: String = "") -> void:
	if peer != null:
		peer.close()
		peer = null
	multiplayer.multiplayer_peer = null
	
	var was_connected: bool = is_connected_to_match
	is_host = false
	is_connected_to_match = false
	opponent_peer_id = 0
	local_peer_id = 1
	
	if was_connected and not reason.is_empty():
		emit_signal("match_disconnected", reason)

## Gathers local IPv4 addresses (excluding 127.0.0.1) for Wi-Fi display
func get_local_ip_addresses() -> Array[String]:
	var valid_ips: Array[String] = []
	var addresses: PackedStringArray = IP.get_local_addresses()
	
	for addr in addresses:
		# Check for valid IPv4 notation (not loopback, not IPv6)
		if addr.contains(":") or addr.begins_with("127.") or addr == "0.0.0.0":
			continue
		var parts: PackedStringArray = addr.split(".")
		if parts.size() == 4:
			valid_ips.append(addr)
			
	if valid_ips.is_empty():
		valid_ips.append("127.0.0.1")
	return valid_ips

## Returns the most likely primary local IP address
func get_primary_ip() -> String:
	var ips: Array[String] = get_local_ip_addresses()
	return ips[0] if not ips.is_empty() else "127.0.0.1"

# --- Godot Multiplayer Signal Callbacks ---

func _on_peer_connected(id: int) -> void:
	opponent_peer_id = id
	is_connected_to_match = true
	emit_signal("peer_joined", id)
	
	# If we are host and opponent just joined, trigger match start!
	if is_host:
		# Short delay to allow client handshake to complete
		get_tree().create_timer(0.4).timeout.connect(func():
			rpc("rpc_start_match")
		)

func _on_peer_disconnected(id: int) -> void:
	if id == opponent_peer_id or not is_host:
		var reason: String = "The other player has disconnected."
		disconnect_match(reason)
		emit_signal("peer_left", id)

func _on_connected_to_server() -> void:
	local_peer_id = multiplayer.get_unique_id()
	is_connected_to_match = true
	emit_signal("connected_ok")

func _on_connection_failed() -> void:
	disconnect_match()
	emit_signal("connect_failed", "Unable to connect. Check that both devices are connected to the same Wi-Fi network and verify the host IP address.")

func _on_server_disconnected() -> void:
	var reason: String = "The other player has disconnected."
	disconnect_match(reason)

# --- Remote Procedure Calls ---

@rpc("authority", "call_local", "reliable")
func rpc_start_match() -> void:
	GameState.is_online_match = true
	emit_signal("match_start_requested")
	get_tree().change_scene_to_file(ONLINE_ARENA_PATH)
