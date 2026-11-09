import os

BASE_DIR = r"c:\Users\Rodan\Projects\Cars-Crash"

def write_scene(rel_path, content):
    full_path = os.path.join(BASE_DIR, rel_path)
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content.strip())
    print("Wrote scene:", rel_path)

# 1. Projectile.tscn
projectile_tscn = """[gd_scene load_steps=4 format=3]

[ext_resource type="Script" path="res://scripts/Projectile.gd" id="1_proj"]
[ext_resource type="Texture2D" path="res://assets/art/projectile.svg" id="2_tex"]

[sub_resource type="CapsuleShape2D" id="CapsuleShape2D_p1"]
radius = 6.0
height = 28.0

[node name="Projectile" type="Area2D"]
collision_layer = 4
collision_mask = 3
script = ExtResource("1_proj")

[node name="Sprite2D" type="Sprite2D" parent="."]
texture = ExtResource("2_tex")

[node name="CollisionShape2D" type="CollisionShape2D" parent="."]
rotation = 1.5708
shape = SubResource("CapsuleShape2D_p1")
"""

# 2. Crown.tscn
crown_tscn = """[gd_scene load_steps=4 format=3]

[ext_resource type="Script" path="res://scripts/Crown.gd" id="1_crown"]
[ext_resource type="Texture2D" path="res://assets/art/crown.svg" id="2_tex"]

[sub_resource type="CircleShape2D" id="CircleShape2D_c1"]
radius = 20.0

[node name="Crown" type="Area2D" groups=["crowns"]]
collision_layer = 8
collision_mask = 1
script = ExtResource("1_crown")

[node name="Sprite2D" type="Sprite2D" parent="."]
scale = Vector2(0.65, 0.65)
texture = ExtResource("2_tex")

[node name="CollisionShape2D" type="CollisionShape2D" parent="."]
shape = SubResource("CircleShape2D_c1")
"""

# 3. MysteryBox.tscn
mystery_box_tscn = """[gd_scene load_steps=4 format=3]

[ext_resource type="Script" path="res://scripts/MysteryBox.gd" id="1_mbox"]
[ext_resource type="Texture2D" path="res://assets/art/mystery_box.svg" id="2_tex"]

[sub_resource type="RectangleShape2D" id="RectangleShape2D_mb1"]
size = Vector2(44, 44)

[node name="MysteryBox" type="Area2D" groups=["mystery_boxes"]]
collision_layer = 8
collision_mask = 1
script = ExtResource("1_mbox")

[node name="Sprite2D" type="Sprite2D" parent="."]
scale = Vector2(0.75, 0.75)
texture = ExtResource("2_tex")

[node name="CollisionShape2D" type="CollisionShape2D" parent="."]
shape = SubResource("RectangleShape2D_mb1")
"""

# 4. Explosion.tscn
explosion_tscn = """[gd_scene load_steps=2 format=3]

[sub_resource type="GDScript" id="GDScript_exp"]
script/source = "extends Node2D

func _ready() -> void:
	var tween: Tween = create_tween()
	scale = Vector2(0.2, 0.2)
	modulate = Color(2.0, 1.8, 1.0, 1.0)
	tween.tween_property(self, \\"scale\\", Vector2(2.2, 2.2), 0.35).set_trans(Tween.TRANS_QUAD).set_ease(Tween.EASE_OUT)
	tween.parallel().tween_property(self, \\"modulate:a\\", 0.0, 0.45)
	tween.tween_callback(queue_free)

func _draw() -> void:
	draw_circle(Vector2.ZERO, 32.0, Color(1.0, 0.6, 0.1, 0.8))
	draw_circle(Vector2.ZERO, 20.0, Color(1.0, 0.9, 0.3, 0.9))
	draw_circle(Vector2.ZERO, 10.0, Color(1.0, 1.0, 1.0, 1.0))
"

[node name="Explosion" type="Node2D"]
script = SubResource("GDScript_exp")
"""

# 5. CollectEffect.tscn
collect_effect_tscn = """[gd_scene load_steps=2 format=3]

[sub_resource type="GDScript" id="GDScript_col"]
script/source = "extends Node2D

func _ready() -> void:
	var tween: Tween = create_tween()
	scale = Vector2(0.5, 0.5)
	modulate = Color(1.2, 1.2, 0.8, 1.0)
	tween.tween_property(self, \\"scale\\", Vector2(1.8, 1.8), 0.25).set_trans(Tween.TRANS_CUBIC).set_ease(Tween.EASE_OUT)
	tween.parallel().tween_property(self, \\"modulate:a\\", 0.0, 0.28)
	tween.tween_callback(queue_free)

func _draw() -> void:
	draw_circle(Vector2.ZERO, 16.0, Color(1.0, 0.9, 0.2, 0.7))
	draw_circle(Vector2.ZERO, 8.0, Color(1.0, 1.0, 1.0, 0.9))
"

[node name="CollectEffect" type="Node2D"]
script = SubResource("GDScript_col")
"""

# 6. PlayerCar.tscn
player_car_tscn = """[gd_scene load_steps=6 format=3]

[ext_resource type="Script" path="res://scripts/PlayerCar.gd" id="1_car"]
[ext_resource type="Texture2D" path="res://assets/art/player_car.svg" id="2_body"]
[ext_resource type="Texture2D" path="res://assets/art/shield_bubble.svg" id="3_shield"]
[ext_resource type="Texture2D" path="res://assets/art/nitro_flame.svg" id="4_nitro"]

[sub_resource type="CapsuleShape2D" id="CapsuleShape2D_car"]
radius = 20.0
height = 80.0

[node name="PlayerCar" type="CharacterBody2D" groups=["player"]]
collision_layer = 1
collision_mask = 3
script = ExtResource("1_car")

[node name="Sprite2D" type="Sprite2D" parent="."]
texture = ExtResource("2_body")

[node name="CollisionShape2D" type="CollisionShape2D" parent="."]
rotation = 1.5708
shape = SubResource("CapsuleShape2D_car")

[node name="Muzzle" type="Marker2D" parent="."]
position = Vector2(46, 0)

[node name="ShieldSprite" type="Sprite2D" parent="."]
visible = false
scale = Vector2(0.85, 0.85)
texture = ExtResource("3_shield")

[node name="NitroFlame" type="Sprite2D" parent="."]
visible = false
position = Vector2(-48, 0)
rotation = 3.14159
scale = Vector2(0.8, 0.8)
texture = ExtResource("4_nitro")

[node name="Camera2D" type="Camera2D" parent="."]
position_smoothing_enabled = true
position_smoothing_speed = 6.0
"""

# 7. EnemyCar.tscn
enemy_car_tscn = """[gd_scene load_steps=6 format=3]

[ext_resource type="Script" path="res://scripts/EnemyAI.gd" id="1_enemy"]
[ext_resource type="Texture2D" path="res://assets/art/enemy_car_red.svg" id="2_body"]
[ext_resource type="Texture2D" path="res://assets/art/shield_bubble.svg" id="3_shield"]
[ext_resource type="Texture2D" path="res://assets/art/nitro_flame.svg" id="4_nitro"]

[sub_resource type="CapsuleShape2D" id="CapsuleShape2D_ecar"]
radius = 20.0
height = 80.0

[node name="EnemyCar" type="CharacterBody2D" groups=["enemies"]]
collision_layer = 1
collision_mask = 3
script = ExtResource("1_enemy")

[node name="Sprite2D" type="Sprite2D" parent="."]
texture = ExtResource("2_body")

[node name="CollisionShape2D" type="CollisionShape2D" parent="."]
rotation = 1.5708
shape = SubResource("CapsuleShape2D_ecar")

[node name="Muzzle" type="Marker2D" parent="."]
position = Vector2(46, 0)

[node name="ShieldSprite" type="Sprite2D" parent="."]
visible = false
scale = Vector2(0.85, 0.85)
texture = ExtResource("3_shield")

[node name="NitroFlame" type="Sprite2D" parent="."]
visible = false
position = Vector2(-48, 0)
rotation = 3.14159
scale = Vector2(0.8, 0.8)
texture = ExtResource("4_nitro")
"""

# 8. VirtualJoystick.tscn
virtual_joystick_tscn = """[gd_scene load_steps=4 format=3]

[ext_resource type="Script" path="res://scripts/VirtualJoystick.gd" id="1_joy"]
[ext_resource type="Texture2D" path="res://assets/icons/joystick_base.svg" id="2_base"]
[ext_resource type="Texture2D" path="res://assets/icons/joystick_knob.svg" id="3_knob"]

[node name="VirtualJoystick" type="Control"]
custom_minimum_size = Vector2(180, 180)
layout_mode = 3
anchors_preset = 0
offset_right = 180.0
offset_bottom = 180.0
script = ExtResource("1_joy")

[node name="Base" type="TextureRect" parent="."]
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -90.0
offset_top = -90.0
offset_right = 90.0
offset_bottom = 90.0
grow_horizontal = 2
grow_vertical = 2
texture = ExtResource("2_base")
expand_mode = 1

[node name="Knob" type="TextureRect" parent="Base"]
layout_mode = 1
anchors_preset = 8
anchor_left = 0.5
anchor_top = 0.5
anchor_right = 0.5
anchor_bottom = 0.5
offset_left = -40.0
offset_top = -40.0
offset_right = 40.0
offset_bottom = 40.0
grow_horizontal = 2
grow_vertical = 2
texture = ExtResource("3_knob")
expand_mode = 1
"""

write_scene("scenes/actors/Projectile.tscn", projectile_tscn)
write_scene("scenes/actors/Crown.tscn", crown_tscn)
write_scene("scenes/actors/MysteryBox.tscn", mystery_box_tscn)
write_scene("scenes/effects/Explosion.tscn", explosion_tscn)
write_scene("scenes/effects/CollectEffect.tscn", collect_effect_tscn)
write_scene("scenes/actors/PlayerCar.tscn", player_car_tscn)
write_scene("scenes/actors/EnemyCar.tscn", enemy_car_tscn)
write_scene("scenes/controls/VirtualJoystick.tscn", virtual_joystick_tscn)
print("Finished writing all core actor and control scenes.")
