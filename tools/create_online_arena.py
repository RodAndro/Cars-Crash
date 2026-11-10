import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

online_arena_tscn = """[gd_scene load_steps=6 format=3]

[ext_resource type="Script" path="res://scripts/OnlineArena.gd" id="1_online"]
[ext_resource type="PackedScene" path="res://scenes/ui/HUD.tscn" id="2_hud"]
[ext_resource type="Texture2D" path="res://assets/art/tile_champion.svg" id="3_tile"]

[sub_resource type="RectangleShape2D" id="RectangleShape2D_wall_h"]
size = Vector2(2600, 40)

[sub_resource type="RectangleShape2D" id="RectangleShape2D_wall_v"]
size = Vector2(40, 1800)

[node name="OnlineArena" type="Node2D"]
script = ExtResource("1_online")

[node name="HUD" parent="." instance=ExtResource("2_hud")]

[node name="Floor" type="Sprite2D" parent="."]
texture_repeat = 2
scale = Vector2(20, 14)
texture = ExtResource("3_tile")
region_enabled = true
region_rect = Rect2(0, 0, 128, 128)

[node name="HostSpawn" type="Marker2D" parent="."]
position = Vector2(-350, 0)

[node name="GuestSpawn" type="Marker2D" parent="."]
position = Vector2(350, 0)
rotation = 3.14159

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
"""

with open(os.path.join(BASE_DIR, "scenes", "levels", "OnlineArena.tscn"), "w", encoding="utf-8") as f:
    f.write(online_arena_tscn.strip())
print("Wrote scenes/levels/OnlineArena.tscn")
