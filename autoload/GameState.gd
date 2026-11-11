extends Node

## Crown Rush: Arena Showdown - GameState Autoload
## Manages persistent player progression, level data, settings, and runtime match states.

const SAVE_PATH: String = "user://save.cfg"
const VEHICLE_SKIN_NAMES: Array[String] = ["Street Racer", "Off-Road", "Interceptor", "Shadow", "Ram"]
const VEHICLE_SKIN_TEXTURES: Array[Texture2D] = [
	preload("res://assets/art/player_car.svg"),
	preload("res://assets/art/enemy_car_green.svg"),
	preload("res://assets/art/enemy_car_orange.svg"),
	preload("res://assets/art/enemy_car_purple.svg"),
	preload("res://assets/art/enemy_car_red.svg")
]

# Level Configuration Database
const LEVEL_CONFIGS: Dictionary = {
	1: {
		"name": "Training Arena",
		"goal": 5,
		"destroy_goal": 1,
		"time_limit": 90.0,
		"enemies": 1,
		"difficulty": "Easy",
		"description": "Master vehicle handling, collect 5 crowns, and destroy your first rival!",
		"scene": "res://scenes/levels/Level01.tscn"
	},
	2: {
		"name": "Desert Clash",
		"goal": 7,
		"destroy_goal": 1,
		"time_limit": 85.0,
		"enemies": 2,
		"difficulty": "Easy",
		"description": "Dodge rocky obstacles, collect 7 crowns, and destroy a desert rival!",
		"scene": "res://scenes/levels/Level02.tscn"
	},
	3: {
		"name": "Neon Streets",
		"goal": 8,
		"destroy_goal": 2,
		"time_limit": 80.0,
		"enemies": 3,
		"difficulty": "Medium",
		"description": "Collect 8 crowns and destroy 2 rivals amid hazardous moving barriers!",
		"scene": "res://scenes/levels/Level03.tscn"
	},
	4: {
		"name": "Junkyard Battle",
		"goal": 10,
		"destroy_goal": 2,
		"time_limit": 75.0,
		"enemies": 3,
		"difficulty": "Hard",
		"description": "Collect 10 crowns and destroy 2 hardened rivals in tight scrap corridors!",
		"scene": "res://scenes/levels/Level04.tscn"
	},
	5: {
		"name": "Champion Arena",
		"goal": 12,
		"destroy_goal": 3,
		"time_limit": 70.0,
		"enemies": 4,
		"difficulty": "Very Hard",
		"description": "Collect 12 crowns and destroy 3 elite vehicles amid rotating hazard traps!",
		"scene": "res://scenes/levels/Level05.tscn"
	}
}

# Persistent Progression Data
var unlocked_level: int = 1
var level_stars: Dictionary = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
var level_high_scores: Dictionary = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}
var endless_high_score: int = 0
var endless_high_cars_destroyed: int = 0

# Persistent Settings
var music_enabled: bool = true
var sfx_enabled: bool = true
var music_volume: float = 0.8
var sfx_volume: float = 0.9
var player_name: String = "Player 1"
var selected_vehicle_skin: int = 0
var touch_controls_opacity: float = 0.85
var has_seen_tutorial: bool = false

# Active Match Session Context
var current_level_index: int = 1
var is_online_match: bool = false
var is_endless_mode: bool = false
var menu_return_scene: String = "res://scenes/ui/MainMenu.tscn"
var last_result: Dictionary = {
	"won": false,
	"level": 1,
	"crowns": 0,
	"stars": 0,
	"time_remaining": 0.0,
	"total_time": 90.0,
	"reason": "",
	"is_online": false,
	"is_endless": false,
	"player_crowns": 0,
	"opponent_crowns": 0
}

signal settings_changed
signal progression_updated

func _ready() -> void:
	load_progress()
	call_deferred("apply_settings")

## Calculates stars earned based on remaining time percentage.
## 3 stars: >= 50% time remaining
## 2 stars: >= 25% time remaining
## 1 star: cleared before time expires
func calculate_stars(time_remaining: float, total_time: float) -> int:
	if total_time <= 0.0:
		return 1
	var ratio: float = time_remaining / total_time
	if ratio >= 0.50:
		return 3
	elif ratio >= 0.25:
		return 2
	else:
		return 1

## Process campaign match completion.
## Online matches never unlock campaign levels.
func record_campaign_result(level_idx: int, won: bool, crowns: int, cars_destroyed: int, car_goal: int, time_remaining: float, total_time: float, reason: String = "") -> Dictionary:
	var stars: int = 0
	if won:
		stars = calculate_stars(time_remaining, total_time)
		# Update stars if better
		if stars > level_stars.get(level_idx, 0):
			level_stars[level_idx] = stars
		# Update high score
		if crowns > level_high_scores.get(level_idx, 0):
			level_high_scores[level_idx] = crowns
		# Unlock next level sequentially
		if level_idx == unlocked_level and unlocked_level < 5:
			unlocked_level += 1
		save_progress()
		emit_signal("progression_updated")
	
	last_result = {
		"won": won,
		"level": level_idx,
		"crowns": crowns,
		"cars_destroyed": cars_destroyed,
		"car_goal": car_goal,
		"stars": stars,
		"time_remaining": time_remaining,
		"total_time": total_time,
		"reason": reason,
		"is_online": false,
		"is_endless": false,
		"player_crowns": crowns,
		"opponent_crowns": 0
	}
	return last_result

## Record online multiplayer match result
func record_online_result(won: bool, is_draw: bool, player_crowns: int, opponent_crowns: int, reason: String = "", scores: Dictionary = {}, local_peer_id: int = 1, winner_peer_id: int = 0, player_names: Dictionary = {}) -> Dictionary:
	last_result = {
		"won": won,
		"is_draw": is_draw,
		"winner_peer_id": winner_peer_id,
		"level": 0,
		"crowns": player_crowns,
		"stars": 0,
		"time_remaining": 0.0,
		"total_time": 90.0,
		"reason": reason,
		"is_online": true,
		"is_endless": false,
		"scores": scores.duplicate(true),
		"player_names": player_names.duplicate(true),
		"local_peer_id": local_peer_id,
		"player_crowns": player_crowns,
		"opponent_crowns": opponent_crowns
	}
	return last_result

## Record an Endless run without changing campaign scores or progression.
func record_endless_result(crowns: int, cars_destroyed: int, elapsed_time: float, reason: String = "", won: bool = false, is_draw: bool = false) -> Dictionary:
	update_endless_high_score(crowns, cars_destroyed)
	last_result = {
		"won": won,
		"is_draw": is_draw,
		"level": 0,
		"crowns": crowns,
		"cars_destroyed": cars_destroyed,
		"stars": 0,
		"time_remaining": 0.0,
		"elapsed_time": elapsed_time,
		"total_time": 0.0,
		"reason": reason,
		"is_online": false,
		"is_endless": true,
		"endless_high_score": endless_high_score,
		"endless_high_cars_destroyed": endless_high_cars_destroyed,
		"player_crowns": crowns,
		"opponent_crowns": 0
	}
	return last_result

## Persists only the Endless high score; campaign records stay independent.
func update_endless_high_score(score: int, cars_destroyed: int = 0) -> bool:
	var normalized_score: int = maxi(0, score)
	var normalized_cars: int = maxi(0, cars_destroyed)
	var improved: bool = false
	if normalized_score > endless_high_score:
		endless_high_score = normalized_score
		improved = true
	if normalized_cars > endless_high_cars_destroyed:
		endless_high_cars_destroyed = normalized_cars
		improved = true
	if improved:
		save_progress()
	return improved

## Saves progression and settings to user://save.cfg using ConfigFile
func save_progress() -> void:
	var config: ConfigFile = ConfigFile.new()
	
	# Progression section
	config.set_value("progression", "unlocked_level", unlocked_level)
	config.set_value("endless", "high_score", endless_high_score)
	config.set_value("endless", "high_cars_destroyed", endless_high_cars_destroyed)
	for lvl in range(1, 6):
		config.set_value("progression", "stars_" + str(lvl), level_stars.get(lvl, 0))
		config.set_value("progression", "highscore_" + str(lvl), level_high_scores.get(lvl, 0))
	
	# Settings section
	config.set_value("settings", "music_enabled", music_enabled)
	config.set_value("settings", "sfx_enabled", sfx_enabled)
	config.set_value("settings", "music_volume", music_volume)
	config.set_value("settings", "sfx_volume", sfx_volume)
	config.set_value("settings", "player_name", player_name)
	config.set_value("settings", "selected_vehicle_skin", selected_vehicle_skin)
	config.set_value("settings", "touch_controls_opacity", touch_controls_opacity)
	config.set_value("progression", "has_seen_tutorial", has_seen_tutorial)
	
	var err: Error = config.save(SAVE_PATH)
	if err != OK:
		push_warning("Failed to save progress to " + SAVE_PATH + " (Error code: " + str(err) + ")")

## Loads progression and settings from user://save.cfg
func load_progress() -> void:
	var config: ConfigFile = ConfigFile.new()
	var err: Error = config.load(SAVE_PATH)
	if err != OK:
		# Save file doesn't exist yet, write default values
		save_progress()
		return
	
	unlocked_level = config.get_value("progression", "unlocked_level", 1)
	unlocked_level = clampi(unlocked_level, 1, 5)
	endless_high_score = maxi(0, int(config.get_value("endless", "high_score", 0)))
	endless_high_cars_destroyed = maxi(0, int(config.get_value("endless", "high_cars_destroyed", 0)))
	
	for lvl in range(1, 6):
		level_stars[lvl] = config.get_value("progression", "stars_" + str(lvl), 0)
		level_high_scores[lvl] = config.get_value("progression", "highscore_" + str(lvl), 0)
		
	music_enabled = config.get_value("settings", "music_enabled", true)
	sfx_enabled = config.get_value("settings", "sfx_enabled", true)
	music_volume = config.get_value("settings", "music_volume", 0.8)
	sfx_volume = config.get_value("settings", "sfx_volume", 0.9)
	player_name = config.get_value("settings", "player_name", "Player 1")
	selected_vehicle_skin = clampi(config.get_value("settings", "selected_vehicle_skin", 0), 0, VEHICLE_SKIN_NAMES.size() - 1)
	touch_controls_opacity = config.get_value("settings", "touch_controls_opacity", 0.85)
	has_seen_tutorial = config.get_value("progression", "has_seen_tutorial", false)

func get_player_skin_texture() -> Texture2D:
	selected_vehicle_skin = clampi(selected_vehicle_skin, 0, VEHICLE_SKIN_TEXTURES.size() - 1)
	return VEHICLE_SKIN_TEXTURES[selected_vehicle_skin]

## Applies current audio and UI settings
func apply_settings() -> void:
	emit_signal("settings_changed")
	if has_node("/root/AudioManager"):
		var audio: Node = get_node("/root/AudioManager")
		if audio.has_method("update_volumes"):
			audio.update_volumes()

## Resets progression (useful for testing)
func reset_progression_data() -> void:
	unlocked_level = 1
	for lvl in range(1, 6):
		level_stars[lvl] = 0
		level_high_scores[lvl] = 0
	save_progress()
	emit_signal("progression_updated")

## Returns total stars accumulated across all levels
func get_total_stars() -> int:
	var total: int = 0
	for lvl in level_stars:
		total += level_stars[lvl]
	return total

func get_level_config(level_idx: int) -> Dictionary:
	return LEVEL_CONFIGS.get(level_idx, LEVEL_CONFIGS[1])
