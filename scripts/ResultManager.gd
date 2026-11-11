extends Control
class_name ResultManager

## Crown Rush: Arena Showdown - Result Screen
## Displays victory/defeat summary, star ratings, crowns collected,
## time remaining, and navigation buttons (Retry, Next Level, Main Menu).

@onready var title_label: Label = $Card/VBox/TitleLabel
@onready var reason_label: Label = $Card/VBox/ReasonLabel
@onready var stars_container: HBoxContainer = $Card/VBox/StarsContainer
@onready var star_1: TextureRect = $Card/VBox/StarsContainer/Star1
@onready var star_2: TextureRect = $Card/VBox/StarsContainer/Star2
@onready var star_3: TextureRect = $Card/VBox/StarsContainer/Star3

@onready var crowns_value_label: Label = $Card/VBox/StatsGrid/CrownsValue
@onready var crowns_title_label: Label = $Card/VBox/StatsGrid/CrownsTitle
@onready var time_value_label: Label = $Card/VBox/StatsGrid/TimeValue
@onready var time_title_label: Label = $Card/VBox/StatsGrid/TimeTitle
@onready var bounty_value_label: Label = $Card/VBox/StatsGrid/BountyValue
@onready var bounty_title_label: Label = $Card/VBox/StatsGrid/BountyTitle
@onready var cars_value_label: Label = $Card/VBox/StatsGrid/CarsValue
@onready var cars_title_label: Label = $Card/VBox/StatsGrid/CarsTitle

@onready var next_level_btn: Button = $Card/VBox/Buttons/NextLevelButton
@onready var retry_btn: Button = $Card/VBox/Buttons/RetryButton
@onready var main_menu_btn: Button = $Card/VBox/Buttons/MainMenuButton

var star_filled_tex: Texture2D = preload("res://assets/icons/icon_star_filled.svg")
var star_empty_tex: Texture2D = preload("res://assets/icons/icon_star_empty.svg")

func _ready() -> void:
	reason_label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
	retry_btn.pressed.connect(_on_retry_pressed)
	next_level_btn.pressed.connect(_on_next_level_pressed)
	main_menu_btn.pressed.connect(_on_main_menu_pressed)
	
	_populate_results()
	await get_tree().process_frame
	_play_result_sfx()

func _play_result_sfx() -> void:
	var result: Dictionary = GameState.last_result
	if result.get("is_draw", false):
		return
	if result.get("won", false):
		AudioManager.play_victory()
	else:
		AudioManager.play_defeat()

func _populate_results() -> void:
	var res: Dictionary = GameState.last_result
	var won: bool = res.get("won", false)
	var is_online: bool = res.get("is_online", false)
	var is_endless: bool = res.get("is_endless", false)
	var crowns: int = res.get("crowns", 0)
	var stars: int = res.get("stars", 0)
	var time_left: float = res.get("time_remaining", 0.0)
	var reason: String = res.get("reason", "")
	if is_endless:
		_populate_endless_results(res, reason)
		return
	
	if is_online:
		stars_container.visible = false
		cars_title_label.visible = false
		cars_value_label.visible = false
		next_level_btn.visible = false
		var is_draw: bool = res.get("is_draw", false)
		var player_names: Dictionary = res.get("player_names", {})
		var winner_peer_id: int = int(res.get("winner_peer_id", 0))
		var winner_name: String = str(player_names.get(winner_peer_id, "Player " + str(winner_peer_id)))
		var result_summary: String = "MATCH FINISHED!" if is_draw else winner_name + " WINS!"
		
		if is_draw:
			title_label.text = "IT'S A DRAW!"
			title_label.modulate = Color(1.0, 0.8, 0.2, 1.0)
		elif won:
			title_label.text = "VICTORY!"
			title_label.modulate = Color(0.3, 1.0, 0.4, 1.0)
		else:
			title_label.text = "DEFEAT!"
			title_label.modulate = Color(1.0, 0.35, 0.35, 1.0)
			
		var scores: Dictionary = res.get("scores", {})
		var peer_ids: Array = scores.keys()
		peer_ids.sort_custom(func(first_id, second_id): return int(scores[first_id]) > int(scores[second_id]))
		var standings: PackedStringArray = []
		for peer_id in peer_ids:
			var player_label: String = str(player_names.get(peer_id, "Player " + str(peer_id)))
			standings.append(player_label + " " + str(scores[peer_id]))
		reason_label.text = result_summary + "\nFinal standings: " + "  |  ".join(standings)
		crowns_value_label.text = str(crowns)
		time_value_label.text = "90s Match"
		bounty_value_label.text = "$" + str(crowns * 100)
		retry_btn.text = "Lobby"
	else:
		cars_title_label.visible = true
		cars_value_label.visible = true
		cars_title_label.text = "Cars Destroyed:"
		cars_value_label.text = str(res.get("cars_destroyed", 0)) + " / " + str(res.get("car_goal", 0))
		if won:
			title_label.text = "LEVEL CLEARED!"
			title_label.modulate = Color(0.3, 1.0, 0.4, 1.0)
			reason_label.text = "Objective Complete!"
			
			stars_container.visible = true
			star_1.texture = star_filled_tex if stars >= 1 else star_empty_tex
			star_2.texture = star_filled_tex if stars >= 2 else star_empty_tex
			star_3.texture = star_filled_tex if stars >= 3 else star_empty_tex
			
			# Next Level button visibility
			var current_lvl: int = res.get("level", 1)
			var next_lvl: int = current_lvl + 1
			next_level_btn.visible = current_lvl < 5 and next_lvl <= GameState.unlocked_level
		else:
			title_label.text = "LEVEL FAILED!"
			title_label.modulate = Color(1.0, 0.35, 0.35, 1.0)
			reason_label.text = reason if not reason.is_empty() else "Try again!"
			stars_container.visible = false
			next_level_btn.visible = false
			
		crowns_value_label.text = str(crowns)
		var mins: int = int(time_left) / 60
		var secs: int = int(time_left) % 60
		time_value_label.text = "%02d:%02d" % [mins, secs]
		bounty_value_label.text = "$" + str(crowns * 100)
		retry_btn.text = "Retry"

func _populate_endless_results(result: Dictionary, reason: String) -> void:
	stars_container.visible = false
	cars_title_label.visible = true
	cars_value_label.visible = true
	next_level_btn.visible = false
	if result.get("is_draw", false):
		title_label.text = "IT'S A DRAW!"
		title_label.modulate = Color(1.0, 0.8, 0.2, 1.0)
	elif result.get("won", false):
		title_label.text = "VICTORY!"
		title_label.modulate = Color(0.3, 1.0, 0.4, 1.0)
	else:
		title_label.text = "ENDLESS RUN OVER"
		title_label.modulate = Color(1.0, 0.35, 0.35, 1.0)
	reason_label.text = reason if not reason.is_empty() else "Your run has ended."
	crowns_title_label.text = "Crowns This Run:"
	crowns_value_label.text = str(result.get("crowns", 0))
	cars_title_label.text = "Cars Destroyed:"
	cars_value_label.text = str(result.get("cars_destroyed", 0))
	time_title_label.text = "Survived:"
	var elapsed_seconds: int = int(maxf(0.0, result.get("elapsed_time", 0.0)))
	time_value_label.text = "%02d:%02d" % [elapsed_seconds / 60, elapsed_seconds % 60]
	bounty_title_label.text = "Best Records:"
	var best_crowns: int = result.get("endless_high_score", GameState.endless_high_score)
	var best_cars: int = result.get("endless_high_cars_destroyed", GameState.endless_high_cars_destroyed)
	bounty_value_label.text = str(best_crowns) + " crowns / " + str(best_cars) + " cars"
	retry_btn.text = "RUN AGAIN"

func _on_retry_pressed() -> void:
	AudioManager.play_click()
	var res: Dictionary = GameState.last_result
	if res.get("is_online", false):
		SceneTransitions.change_to("res://scenes/ui/Lobby.tscn")
	elif res.get("is_endless", false):
		GameState.is_endless_mode = true
		SceneTransitions.change_to("res://scenes/levels/EndlessArena.tscn")
	else:
		GameState.is_endless_mode = false
		var lvl: int = res.get("level", 1)
		var cfg: Dictionary = GameState.get_level_config(lvl)
		SceneTransitions.change_to(cfg.get("scene", "res://scenes/levels/Level01.tscn"))

func _on_next_level_pressed() -> void:
	AudioManager.play_click()
	if not GameState.last_result.get("won", false):
		return
	var next_lvl: int = GameState.last_result.get("level", 1) + 1
	if next_lvl < 1 or next_lvl > 5 or next_lvl > GameState.unlocked_level:
		return
	var cfg: Dictionary = GameState.get_level_config(next_lvl)
	SceneTransitions.change_to(cfg.get("scene", "res://scenes/levels/Level01.tscn"))

func _on_main_menu_pressed() -> void:
	AudioManager.play_click()
	Net.disconnect_match()
	GameState.is_endless_mode = false
	GameState.is_online_match = false
	SceneTransitions.change_to("res://scenes/ui/MainMenu.tscn")
