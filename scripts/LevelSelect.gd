extends Control

## Crown Rush: Arena Showdown - Campaign Level Selection
## Enforces sequential level unlocking, displays 3-star ratings, high scores,
## and provides detailed objective mission briefings before starting.

@onready var back_btn: Button = $BackButton
@onready var start_battle_btn: Button = $InfoPanel/StartBattleButton
@onready var level_buttons_container: HBoxContainer = $LevelCardsScroll/LevelCardsContainer

@onready var info_title_label: Label = $InfoPanel/VBox/LevelTitle
@onready var info_desc_label: Label = $InfoPanel/VBox/LevelDesc
@onready var info_goal_label: Label = $InfoPanel/VBox/StatsGrid/GoalValue
@onready var info_time_label: Label = $InfoPanel/VBox/StatsGrid/TimeValue
@onready var info_enemies_label: Label = $InfoPanel/VBox/StatsGrid/EnemiesValue
@onready var info_diff_label: Label = $InfoPanel/VBox/StatsGrid/DiffValue

var selected_level: int = 1
var star_filled_tex: Texture2D = preload("res://assets/icons/icon_star_filled.svg")
var star_empty_tex: Texture2D = preload("res://assets/icons/icon_star_empty.svg")

func _ready() -> void:
	back_btn.pressed.connect(_on_back_pressed)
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
	
	info_title_label.text = "LEVEL " + str(lvl) + ": " + cfg.get("name", "")
	info_desc_label.text = cfg.get("description", "")
	info_goal_label.text = str(cfg.get("goal", 5)) + " Crowns"
	info_time_label.text = str(int(cfg.get("time_limit", 90))) + " Seconds"
	info_enemies_label.text = str(cfg.get("enemies", 1)) + " Vehicles"
	info_diff_label.text = cfg.get("difficulty", "Easy")
	
	AudioManager.play_click()

func _on_start_battle_pressed() -> void:
	AudioManager.play_click()
	var cfg: Dictionary = GameState.get_level_config(selected_level)
	var scene_path: String = cfg.get("scene", "res://scenes/levels/Level01.tscn")
	get_tree().change_scene_to_file(scene_path)

func _on_back_pressed() -> void:
	AudioManager.play_click()
	get_tree().change_scene_to_file("res://scenes/ui/ModeSelect.tscn")
