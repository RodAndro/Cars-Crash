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
@onready var time_value_label: Label = $Card/VBox/StatsGrid/TimeValue
@onready var bounty_value_label: Label = $Card/VBox/StatsGrid/BountyValue

@onready var next_level_btn: Button = $Card/VBox/Buttons/NextLevelButton
@onready var retry_btn: Button = $Card/VBox/Buttons/RetryButton
@onready var main_menu_btn: Button = $Card/VBox/Buttons/MainMenuButton

var star_filled_tex: Texture2D = preload("res://assets/icons/icon_star_filled.svg")
var star_empty_tex: Texture2D = preload("res://assets/icons/icon_star_empty.svg")

func _ready() -> void:
	retry_btn.pressed.connect(_on_retry_pressed)
	next_level_btn.pressed.connect(_on_next_level_pressed)
	main_menu_btn.pressed.connect(_on_main_menu_pressed)
	
	_populate_results()

func _populate_results() -> void:
	var res: Dictionary = GameState.last_result
	var won: bool = res.get("won", false)
	var is_online: bool = res.get("is_online", false)
	var crowns: int = res.get("crowns", 0)
	var stars: int = res.get("stars", 0)
	var time_left: float = res.get("time_remaining", 0.0)
	var reason: String = res.get("reason", "")
	
	if is_online:
		stars_container.visible = false
		next_level_btn.visible = false
		var opp_crowns: int = res.get("opponent_crowns", 0)
		var is_draw: bool = res.get("is_draw", false)
		
		if is_draw:
			title_label.text = "IT'S A DRAW!"
			title_label.modulate = Color(1.0, 0.8, 0.2, 1.0)
		elif won:
			title_label.text = "VICTORY!"
			title_label.modulate = Color(0.3, 1.0, 0.4, 1.0)
		else:
			title_label.text = "DEFEAT!"
			title_label.modulate = Color(1.0, 0.35, 0.35, 1.0)
			
		reason_label.text = "Your Crowns: " + str(crowns) + "  |  Rival's Crowns: " + str(opp_crowns)
		crowns_value_label.text = str(crowns)
		time_value_label.text = "90s Match"
		bounty_value_label.text = "$" + str(crowns * 100)
		retry_btn.text = "Lobby"
	else:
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
			if current_lvl < 5:
				next_level_btn.visible = true
			else:
				next_level_btn.visible = false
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

func _on_retry_pressed() -> void:
	AudioManager.play_click()
	var res: Dictionary = GameState.last_result
	if res.get("is_online", false):
		get_tree().change_scene_to_file("res://scenes/ui/Lobby.tscn")
	else:
		var lvl: int = res.get("level", 1)
		var cfg: Dictionary = GameState.get_level_config(lvl)
		get_tree().change_scene_to_file(cfg.get("scene", "res://scenes/levels/Level01.tscn"))

func _on_next_level_pressed() -> void:
	AudioManager.play_click()
	var next_lvl: int = GameState.last_result.get("level", 1) + 1
	next_lvl = clampi(next_lvl, 1, 5)
	var cfg: Dictionary = GameState.get_level_config(next_lvl)
	get_tree().change_scene_to_file(cfg.get("scene", "res://scenes/levels/Level01.tscn"))

func _on_main_menu_pressed() -> void:
	AudioManager.play_click()
	get_tree().change_scene_to_file("res://scenes/ui/MainMenu.tscn")
