extends Node

## Crown Rush: Arena Showdown - Net Autoload
## Handles high-level ENet peer networking for local Wi-Fi battles with 2-4 players.

const DEFAULT_PORT: int = 7777
const MAX_PLAYERS: int = 4
const ONLINE_ARENA_PATH: String = "res://scenes/levels/OnlineArena.tscn"

# State
var peer: ENetMultiplayerPeer = null
var is_host: bool = false
var is_connected_to_match: bool = false
var opponent_peer_id: int = 0
var local_peer_id: int = 1
var host_ip: String = ""
var player_peer_ids: Array[int] = []
var player_names: Dictionary = {}
var player_skins: Dictionary = {}
var player_ready: Dictionary = {}
var is_match_started: bool = false

# Signals for UI and Gameplay handlers
signal host_started(ip_list: Array[String], port: int)
signal peer_joined(peer_id: int)
signal peer_left(peer_id: int)
signal connected_ok
signal connect_failed(error_message: String)
signal match_disconnected(reason: String)
signal match_start_requested
signal lobby_updated(player_ids: Array[int])
signal player_names_updated(names: Dictionary)
signal player_skins_updated(skins: Dictionary)
signal player_readiness_updated(ready_states: Dictionary)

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
	var err: Error = peer.create_server(port, MAX_PLAYERS - 1)
	if err != OK:
		peer = null
		return err
	
	multiplayer.multiplayer_peer = peer
	is_host = true
	is_connected_to_match = false
	local_peer_id = 1
	opponent_peer_id = 0
	player_peer_ids = [1]
	player_names = {1: _normalized_player_name(GameState.player_name, 1)}
	player_skins = {1: GameState.selected_vehicle_skin}
	player_ready = {1: true}
	is_match_started = false
	
	var ips: Array[String] = get_local_ip_addresses()
	emit_signal("host_started", ips, port)
	emit_signal("lobby_updated", get_active_player_ids())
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
	player_peer_ids.clear()
	player_names.clear()
	player_skins.clear()
	player_ready.clear()
	is_match_started = false
	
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

func get_active_player_ids() -> Array[int]:
	var ids: Array[int] = []
	for peer_id in player_peer_ids:
		ids.append(peer_id)
	return ids

func request_start_match() -> bool:
	if not is_host or is_match_started or player_peer_ids.size() < 2 or player_peer_ids.size() > MAX_PLAYERS or not has_skin_for_each_player() or not are_all_players_ready():
		return false
	is_match_started = true
	rpc("rpc_sync_player_skins", player_skins)
	rpc("rpc_start_match")
	return true

func has_skin_for_each_player() -> bool:
	for peer_id in player_peer_ids:
		if not player_skins.has(peer_id):
			return false
	return true

func are_all_players_ready() -> bool:
	_ensure_host_ready()
	for peer_id in player_peer_ids:
		if not bool(player_ready.get(peer_id, false)):
			return false
	return true

func get_ready_player_count() -> int:
	_ensure_host_ready()
	var ready_count: int = 0
	for peer_id in player_peer_ids:
		if bool(player_ready.get(peer_id, false)):
			ready_count += 1
	return ready_count

func _ensure_host_ready() -> void:
	if player_peer_ids.has(1):
		player_ready[1] = true

func set_local_player_ready(is_ready: bool) -> void:
	if not is_connected_to_match or is_host:
		return
	player_ready[local_peer_id] = is_ready
	emit_signal("player_readiness_updated", player_ready.duplicate())
	rpc_id(1, "rpc_set_player_ready", local_peer_id, is_ready)

func reset_player_readiness() -> void:
	if not is_host:
		return
	for peer_id in player_peer_ids:
		player_ready[peer_id] = peer_id == 1
	_broadcast_player_readiness()

# --- Godot Multiplayer Signal Callbacks ---

func _on_peer_connected(id: int) -> void:
	if is_match_started and is_host:
		peer.disconnect_peer(id)
		return
	if not player_peer_ids.has(id):
		player_peer_ids.append(id)
		player_peer_ids.sort()
	player_ready[id] = false
	player_ready[1] = true
	_update_primary_opponent_peer_id()
	is_connected_to_match = player_peer_ids.size() > 1
	emit_signal("peer_joined", id)
	if is_host:
		rpc("rpc_sync_lobby_players", get_active_player_ids())
		_broadcast_player_readiness()
	emit_signal("lobby_updated", get_active_player_ids())

func _on_peer_disconnected(id: int) -> void:
	if player_peer_ids.has(id):
		player_peer_ids.erase(id)
		player_names.erase(id)
		player_skins.erase(id)
		player_ready.erase(id)
	_update_primary_opponent_peer_id()
	emit_signal("peer_left", id)
	emit_signal("lobby_updated", get_active_player_ids())
	if is_host:
		rpc("rpc_sync_lobby_players", get_active_player_ids())
		_broadcast_player_skins()
		_broadcast_player_readiness()
	if is_match_started and player_peer_ids.size() < 2:
		disconnect_match("Not enough players remain to continue the match.")

func _on_connected_to_server() -> void:
	local_peer_id = multiplayer.get_unique_id()
	player_peer_ids = [1, local_peer_id]
	player_peer_ids.sort()
	player_names[local_peer_id] = _normalized_player_name(GameState.player_name, local_peer_id)
	player_skins[local_peer_id] = GameState.selected_vehicle_skin
	player_ready[local_peer_id] = false
	player_ready[1] = true
	_update_primary_opponent_peer_id()
	is_connected_to_match = true
	emit_signal("player_names_updated", player_names.duplicate())
	emit_signal("player_skins_updated", player_skins.duplicate())
	rpc_id(1, "rpc_submit_player_name", local_peer_id, GameState.player_name, GameState.selected_vehicle_skin)
	emit_signal("player_readiness_updated", player_ready.duplicate())
	rpc_id(1, "rpc_set_player_ready", local_peer_id, false)
	emit_signal("connected_ok")
	emit_signal("lobby_updated", get_active_player_ids())

func _on_connection_failed() -> void:
	disconnect_match()
	emit_signal("connect_failed", "Unable to connect. Check that both devices are connected to the same Wi-Fi network and verify the host IP address.")

func _on_server_disconnected() -> void:
	var reason: String = "The host has disconnected."
	disconnect_match(reason)

func _update_primary_opponent_peer_id() -> void:
	opponent_peer_id = 0
	for peer_id in player_peer_ids:
		if peer_id != local_peer_id:
			opponent_peer_id = peer_id
			return

func _normalized_player_name(candidate: String, peer_id: int) -> String:
	var normalized: String = candidate.strip_edges().left(16)
	return normalized if not normalized.is_empty() else "Player " + str(peer_id)

func _broadcast_player_names() -> void:
	emit_signal("player_names_updated", player_names.duplicate())
	rpc("rpc_sync_player_names", player_names)

func _broadcast_player_skins() -> void:
	emit_signal("player_skins_updated", player_skins.duplicate())
	rpc("rpc_sync_player_skins", player_skins)

func _broadcast_player_readiness() -> void:
	_ensure_host_ready()
	emit_signal("player_readiness_updated", player_ready.duplicate())
	rpc("rpc_sync_player_readiness", player_ready)

# --- Remote Procedure Calls ---

@rpc("any_peer", "call_remote", "reliable")
func rpc_submit_player_name(peer_id: int, candidate: String, skin_index: int) -> void:
	if not multiplayer.is_server() or multiplayer.get_remote_sender_id() != peer_id:
		return
	if not player_peer_ids.has(peer_id):
		return
	player_names[peer_id] = _normalized_player_name(candidate, peer_id)
	player_skins[peer_id] = clampi(skin_index, 0, GameState.VEHICLE_SKIN_TEXTURES.size() - 1)
	_broadcast_player_names()
	_broadcast_player_skins()

@rpc("authority", "call_remote", "reliable")
func rpc_sync_player_names(names: Dictionary) -> void:
	player_names = names.duplicate()
	emit_signal("player_names_updated", player_names.duplicate())

@rpc("authority", "call_remote", "reliable")
func rpc_sync_player_skins(skins: Dictionary) -> void:
	player_skins = skins.duplicate()
	emit_signal("player_skins_updated", player_skins.duplicate())

@rpc("any_peer", "call_remote", "reliable")
func rpc_set_player_ready(peer_id: int, is_ready: bool) -> void:
	if not multiplayer.is_server() or multiplayer.get_remote_sender_id() != peer_id or peer_id == 1 or not player_peer_ids.has(peer_id):
		return
	player_ready[peer_id] = is_ready
	_broadcast_player_readiness()

@rpc("authority", "call_remote", "reliable")
func rpc_sync_player_readiness(ready_states: Dictionary) -> void:
	player_ready = ready_states.duplicate()
	_ensure_host_ready()
	emit_signal("player_readiness_updated", player_ready.duplicate())

@rpc("authority", "call_remote", "reliable")
func rpc_sync_lobby_players(peer_ids: Array[int]) -> void:
	var previous_peer_ids: Array[int] = player_peer_ids.duplicate()
	player_peer_ids.clear()
	for peer_id in peer_ids:
		if not player_peer_ids.has(peer_id):
			player_peer_ids.append(peer_id)
	player_peer_ids.sort()
	_update_primary_opponent_peer_id()
	for previous_peer_id in previous_peer_ids:
		if not player_peer_ids.has(previous_peer_id):
			emit_signal("peer_left", previous_peer_id)
	emit_signal("lobby_updated", get_active_player_ids())

@rpc("authority", "call_local", "reliable")
func rpc_start_match() -> void:
	is_match_started = true
	GameState.is_online_match = true
	GameState.is_endless_mode = false
	emit_signal("match_start_requested")
