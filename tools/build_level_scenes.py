import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEVELS_DIR = os.path.join(BASE_DIR, "scenes", "levels")
os.makedirs(LEVELS_DIR, exist_ok=True)

def write_file(filename, content):
    p = os.path.join(LEVELS_DIR, filename)
    with open(p, "w", encoding="utf-8") as f:
        f.write(content.strip())
    print("Created level scene:", filename)

# Helper template generator for Level scenes
def generate_level_tscn(level_idx, tile_art, obstacles_code, bounds_str, extra_nodes="", accent_color="Color(1, 1, 1, 1)", floor_tint="Color(1, 1, 1, 1)"):
    return f"""[gd_scene load_steps=15 format=3]

[ext_resource type="Script" path="res://scripts/LevelManager.gd" id="1_mgr"]
[ext_resource type="PackedScene" path="res://scenes/ui/HUD.tscn" id="2_hud"]
[ext_resource type="Texture2D" path="{tile_art}" id="3_tile"]
[ext_resource type="Texture2D" path="res://assets/art/arena_markings.svg" id="4_markings"]
[ext_resource type="Texture2D" path="res://assets/art/wall_chevron.svg" id="5_chevrons"]
[ext_resource type="Texture2D" path="res://assets/art/obstacle_block.svg" id="6_block"]
[ext_resource type="Texture2D" path="res://assets/art/rock_obstacle.svg" id="7_rock"]
[ext_resource type="Script" path="res://scripts/HazardLaser.gd" id="8_laser_script"]
[ext_resource type="Texture2D" path="res://assets/art/hazard_laser.svg" id="9_laser_tex"]

[sub_resource type="RectangleShape2D" id="RectangleShape2D_wall_h"]
size = Vector2(2600, 40)

[sub_resource type="RectangleShape2D" id="RectangleShape2D_wall_v"]
size = Vector2(40, 1800)

[sub_resource type="RectangleShape2D" id="RectangleShape2D_obs"]
size = Vector2(56, 56)

[sub_resource type="CircleShape2D" id="CircleShape2D_rock"]
radius = 26.0

[sub_resource type="RectangleShape2D" id="RectangleShape2D_laser"]
size = Vector2(124, 20)

[node name="Level{level_idx:02d}" type="Node2D"]
script = ExtResource("1_mgr")
level_index = {level_idx}
arena_bounds = {bounds_str}

[node name="HUD" parent="." instance=ExtResource("2_hud")]

[node name="Floor" type="Sprite2D" parent="."]
texture_repeat = 2
scale = Vector2(1.667, 1.667)
modulate = {floor_tint}
texture = ExtResource("3_tile")
region_enabled = true
region_rect = Rect2(0, 0, 1536, 1074)

[node name="CenterMarking" type="Sprite2D" parent="."]
scale = Vector2(0.9, 0.9)
texture = ExtResource("4_markings")

[node name="PlayerSpawn" type="Marker2D" parent="."]
position = Vector2(0, 240)

[node name="EnemySpawns" type="Node2D" parent="."]

[node name="Spawn1" type="Marker2D" parent="EnemySpawns" groups=["enemy_spawns"]]
position = Vector2(-500, -350)

[node name="Spawn2" type="Marker2D" parent="EnemySpawns" groups=["enemy_spawns"]]
position = Vector2(500, -350)

[node name="Spawn3" type="Marker2D" parent="EnemySpawns" groups=["enemy_spawns"]]
position = Vector2(-600, 300)

[node name="Spawn4" type="Marker2D" parent="EnemySpawns" groups=["enemy_spawns"]]
position = Vector2(600, 300)

[node name="MysteryBoxSpawns" type="Node2D" parent="."]

[node name="MB1" type="Marker2D" parent="MysteryBoxSpawns" groups=["mystery_box_spawns"]]
position = Vector2(-380, -220)

[node name="MB2" type="Marker2D" parent="MysteryBoxSpawns" groups=["mystery_box_spawns"]]
position = Vector2(380, -220)

[node name="MB3" type="Marker2D" parent="MysteryBoxSpawns" groups=["mystery_box_spawns"]]
position = Vector2(-380, 220)

[node name="MB4" type="Marker2D" parent="MysteryBoxSpawns" groups=["mystery_box_spawns"]]
position = Vector2(380, 220)

[node name="Walls" type="StaticBody2D" parent="."]
collision_layer = 2
collision_mask = 5

[node name="WallTop" type="CollisionShape2D" parent="Walls"]
position = Vector2(0, -820)
shape = SubResource("RectangleShape2D_wall_h")

[node name="WallBottom" type="CollisionShape2D" parent="Walls"]
position = Vector2(0, 820)
shape = SubResource("RectangleShape2D_wall_h")

[node name="WallLeft" type="CollisionShape2D" parent="Walls"]
position = Vector2(-1220, 0)
shape = SubResource("RectangleShape2D_wall_v")

[node name="WallRight" type="CollisionShape2D" parent="Walls"]
position = Vector2(1220, 0)
shape = SubResource("RectangleShape2D_wall_v")

[node name="ChevronsTop" type="Sprite2D" parent="Walls"]
texture_repeat = 2
position = Vector2(0, -805)
scale = Vector2(2.375, 0.125)
modulate = {accent_color}
texture = ExtResource("5_chevrons")
region_enabled = true
region_rect = Rect2(0, 0, 1024, 256)

[node name="ChevronsBottom" type="Sprite2D" parent="Walls"]
texture_repeat = 2
position = Vector2(0, 805)
scale = Vector2(2.375, 0.125)
modulate = {accent_color}
texture = ExtResource("5_chevrons")
region_enabled = true
region_rect = Rect2(0, 0, 1024, 256)

[node name="ChevronsLeft" type="Sprite2D" parent="Walls"]
texture_repeat = 2
position = Vector2(-1205, 0)
rotation = 1.5708
scale = Vector2(1.613, 0.125)
modulate = {accent_color}
texture = ExtResource("5_chevrons")
region_enabled = true
region_rect = Rect2(0, 0, 1024, 256)

[node name="ChevronsRight" type="Sprite2D" parent="Walls"]
texture_repeat = 2
position = Vector2(1205, 0)
rotation = 1.5708
scale = Vector2(1.613, 0.125)
modulate = {accent_color}
texture = ExtResource("5_chevrons")
region_enabled = true
region_rect = Rect2(0, 0, 1024, 256)

{obstacles_code}
{extra_nodes}
"""

obs_l1 = """[node name="Obstacles" type="Node2D" parent="."]

[node name="Block1" type="StaticBody2D" parent="Obstacles"]
position = Vector2(-250, 0)
collision_layer = 2
collision_mask = 5

[node name="Sprite" type="Sprite2D" parent="Obstacles/Block1"]
texture = ExtResource("6_block")

[node name="Collision" type="CollisionShape2D" parent="Obstacles/Block1"]
shape = SubResource("RectangleShape2D_obs")

[node name="Block2" type="StaticBody2D" parent="Obstacles"]
position = Vector2(250, 0)
collision_layer = 2
collision_mask = 5

[node name="Sprite" type="Sprite2D" parent="Obstacles/Block2"]
texture = ExtResource("6_block")

[node name="Collision" type="CollisionShape2D" parent="Obstacles/Block2"]
shape = SubResource("RectangleShape2D_obs")
"""

obs_l2 = """[node name="Obstacles" type="Node2D" parent="."]

[node name="Rock1" type="StaticBody2D" parent="Obstacles"]
position = Vector2(-350, -180)
collision_layer = 2
collision_mask = 5

[node name="Sprite" type="Sprite2D" parent="Obstacles/Rock1"]
texture = ExtResource("7_rock")

[node name="Collision" type="CollisionShape2D" parent="Obstacles/Rock1"]
shape = SubResource("CircleShape2D_rock")

[node name="Rock2" type="StaticBody2D" parent="Obstacles"]
position = Vector2(350, -180)
collision_layer = 2
collision_mask = 5

[node name="Sprite" type="Sprite2D" parent="Obstacles/Rock2"]
texture = ExtResource("7_rock")

[node name="Collision" type="CollisionShape2D" parent="Obstacles/Rock2"]
shape = SubResource("CircleShape2D_rock")

[node name="Rock3" type="StaticBody2D" parent="Obstacles"]
position = Vector2(0, -320)
collision_layer = 2
collision_mask = 5

[node name="Sprite" type="Sprite2D" parent="Obstacles/Rock3"]
texture = ExtResource("7_rock")

[node name="Collision" type="CollisionShape2D" parent="Obstacles/Rock3"]
shape = SubResource("CircleShape2D_rock")

[node name="Rock4" type="StaticBody2D" parent="Obstacles"]
position = Vector2(0, 80)
collision_layer = 2
collision_mask = 5

[node name="Sprite" type="Sprite2D" parent="Obstacles/Rock4"]
texture = ExtResource("7_rock")

[node name="Collision" type="CollisionShape2D" parent="Obstacles/Rock4"]
shape = SubResource("CircleShape2D_rock")
"""

obs_l3 = """[node name="Obstacles" type="Node2D" parent="."]

[node name="Block1" type="StaticBody2D" parent="Obstacles"]
position = Vector2(-450, 0)
collision_layer = 2
collision_mask = 5

[node name="Sprite" type="Sprite2D" parent="Obstacles/Block1"]
texture = ExtResource("6_block")

[node name="Collision" type="CollisionShape2D" parent="Obstacles/Block1"]
shape = SubResource("RectangleShape2D_obs")

[node name="Block2" type="StaticBody2D" parent="Obstacles"]
position = Vector2(450, 0)
collision_layer = 2
collision_mask = 5

[node name="Sprite" type="Sprite2D" parent="Obstacles/Block2"]
texture = ExtResource("6_block")

[node name="Collision" type="CollisionShape2D" parent="Obstacles/Block2"]
shape = SubResource("RectangleShape2D_obs")

[node name="Hazards" type="Node2D" parent="."]

[node name="LaserBeam1" type="Area2D" parent="Hazards"]
position = Vector2(0, -150)
collision_layer = 2
collision_mask = 1
script = ExtResource("8_laser_script")
oscillate_speed = 0.5
oscillate_distance = 320.0
oscillate_axis = Vector2(1, 0)

[node name="Sprite2D" type="Sprite2D" parent="Hazards/LaserBeam1"]
texture = ExtResource("9_laser_tex")

[node name="CollisionShape2D" type="CollisionShape2D" parent="Hazards/LaserBeam1"]
shape = SubResource("RectangleShape2D_laser")
"""

obs_l4 = """[node name="Obstacles" type="Node2D" parent="."]

[node name="Block1" type="StaticBody2D" parent="Obstacles"]
position = Vector2(-200, -180)
collision_layer = 2
collision_mask = 5

[node name="Sprite" type="Sprite2D" parent="Obstacles/Block1"]
texture = ExtResource("6_block")

[node name="Collision" type="CollisionShape2D" parent="Obstacles/Block1"]
shape = SubResource("RectangleShape2D_obs")

[node name="Block2" type="StaticBody2D" parent="Obstacles"]
position = Vector2(200, -180)
collision_layer = 2
collision_mask = 5

[node name="Sprite" type="Sprite2D" parent="Obstacles/Block2"]
texture = ExtResource("6_block")

[node name="Collision" type="CollisionShape2D" parent="Obstacles/Block2"]
shape = SubResource("RectangleShape2D_obs")

[node name="Block3" type="StaticBody2D" parent="Obstacles"]
position = Vector2(-200, 180)
collision_layer = 2
collision_mask = 5

[node name="Sprite" type="Sprite2D" parent="Obstacles/Block3"]
texture = ExtResource("6_block")

[node name="Collision" type="CollisionShape2D" parent="Obstacles/Block3"]
shape = SubResource("RectangleShape2D_obs")

[node name="Block4" type="StaticBody2D" parent="Obstacles"]
position = Vector2(200, 180)
collision_layer = 2
collision_mask = 5

[node name="Sprite" type="Sprite2D" parent="Obstacles/Block4"]
texture = ExtResource("6_block")

[node name="Collision" type="CollisionShape2D" parent="Obstacles/Block4"]
shape = SubResource("RectangleShape2D_obs")
"""

obs_l5 = """[node name="Obstacles" type="Node2D" parent="."]

[node name="Block1" type="StaticBody2D" parent="Obstacles"]
position = Vector2(-400, -250)
collision_layer = 2
collision_mask = 5

[node name="Sprite" type="Sprite2D" parent="Obstacles/Block1"]
texture = ExtResource("6_block")

[node name="Collision" type="CollisionShape2D" parent="Obstacles/Block1"]
shape = SubResource("RectangleShape2D_obs")

[node name="Block2" type="StaticBody2D" parent="Obstacles"]
position = Vector2(400, -250)
collision_layer = 2
collision_mask = 5

[node name="Sprite" type="Sprite2D" parent="Obstacles/Block2"]
texture = ExtResource("6_block")

[node name="Collision" type="CollisionShape2D" parent="Obstacles/Block2"]
shape = SubResource("RectangleShape2D_obs")

[node name="Hazards" type="Node2D" parent="."]

[node name="RotatingLaser" type="Area2D" parent="Hazards"]
position = Vector2(0, 0)
collision_layer = 2
collision_mask = 1
script = ExtResource("8_laser_script")
rotate_speed = 1.2

[node name="Sprite2D" type="Sprite2D" parent="Hazards/RotatingLaser"]
texture = ExtResource("9_laser_tex")

[node name="CollisionShape2D" type="CollisionShape2D" parent="Hazards/RotatingLaser"]
shape = SubResource("RectangleShape2D_laser")
"""

standard_bounds = 'Rect2(-1100, -750, 2200, 1500)'
tight_bounds = 'Rect2(-900, -600, 1800, 1200)'
theme_accents = {
    1: "Color(0.94, 0.97, 1, 1)",
    2: "Color(1, 0.72, 0.4, 1)",
    3: "Color(0.35, 0.9, 1, 1)",
    4: "Color(0.84, 0.68, 0.48, 1)",
    5: "Color(1, 0.84, 0.38, 1)"
}
theme_floor_tints = {
    1: "Color(0.88, 0.9, 0.92, 1)",
    2: "Color(0.82, 0.8, 0.74, 1)",
    3: "Color(0.72, 0.78, 0.84, 1)",
    4: "Color(0.8, 0.81, 0.8, 1)",
    5: "Color(0.82, 0.8, 0.73, 1)"
}

write_file("Arena.tscn", generate_level_tscn(1, "res://assets/art/tile_asphalt.svg", obs_l1, standard_bounds, accent_color=theme_accents[1], floor_tint=theme_floor_tints[1]))
write_file("Level01.tscn", generate_level_tscn(1, "res://assets/art/tile_asphalt.svg", obs_l1, standard_bounds, accent_color=theme_accents[1], floor_tint=theme_floor_tints[1]))
write_file("Level02.tscn", generate_level_tscn(2, "res://assets/art/tile_sand.svg", obs_l2, standard_bounds, accent_color=theme_accents[2], floor_tint=theme_floor_tints[2]))
write_file("Level03.tscn", generate_level_tscn(3, "res://assets/art/tile_neon.svg", obs_l3, standard_bounds, accent_color=theme_accents[3], floor_tint=theme_floor_tints[3]))
write_file("Level04.tscn", generate_level_tscn(4, "res://assets/art/tile_junkyard.svg", obs_l4, tight_bounds, accent_color=theme_accents[4], floor_tint=theme_floor_tints[4]))
write_file("Level05.tscn", generate_level_tscn(5, "res://assets/art/tile_champion.svg", obs_l5, standard_bounds, accent_color=theme_accents[5], floor_tint=theme_floor_tints[5]))

print("All arena levels regenerated with stadium markings and chevron racing barriers!")
