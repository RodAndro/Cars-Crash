import os
import re

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def check_file_exists(res_path):
    if res_path.startswith("res://"):
        rel = res_path[6:].replace("/", os.sep)
        full = os.path.join(BASE_DIR, rel)
        return os.path.exists(full)
    return True

print("=== STARTING FULL GODOT 4.7 PROJECT VERIFICATION ===")

errors = []
warnings = []

# 1. Verify all .tscn ext_resources
tscn_count = 0
for root, dirs, files in os.walk(BASE_DIR):
    for f in files:
        if f.endswith(".tscn"):
            tscn_count += 1
            path = os.path.join(root, f)
            with open(path, "r", encoding="utf-8") as fp:
                content = fp.read()
            # check ext_resources
            for m in re.finditer(r'\[ext_resource type=".*?" path="(.*?)" id=".*?"\]', content):
                res_path = m.group(1)
                if not check_file_exists(res_path):
                    errors.append(f"In {f}: referenced file not found: {res_path}")

print(f"Verified {tscn_count} .tscn scene files.")

# 2. Verify all .gd script preloads and scene paths
gd_count = 0
for root, dirs, files in os.walk(BASE_DIR):
    for f in files:
        if f.endswith(".gd"):
            gd_count += 1
            path = os.path.join(root, f)
            with open(path, "r", encoding="utf-8") as fp:
                content = fp.read()
            # check preload
            for m in re.finditer(r'preload\("(.*?)"\)', content):
                res_path = m.group(1)
                if not check_file_exists(res_path):
                    errors.append(f"In {f}: preloaded resource not found: {res_path}")
            # check change_scene_to_file
            for m in re.finditer(r'change_scene_to_file\("(.*?)"\)', content):
                res_path = m.group(1)
                if not check_file_exists(res_path):
                    errors.append(f"In {f}: target scene not found: {res_path}")

print(f"Verified {gd_count} .gd script files.")

# 3. Verify Node paths in scripts against corresponding scenes
def check_node_paths(scene_path, script_path):
    with open(scene_path, "r", encoding="utf-8") as sf:
        s_text = sf.read()
    with open(script_path, "r", encoding="utf-8") as gf:
        g_text = gf.read()
    
    # extract @onready var xyz = $Path
    for m in re.finditer(r'@onready\s+var\s+\w+\s*:\s*\w+\s*=\s*\$([A-Za-z0-9_/]+)', g_text):
        node_path = m.group(1)
        # target node name is the last component
        target_name = node_path.split("/")[-1]
        pattern = r'\[node name="' + target_name + r'"'
        if not re.search(pattern, s_text):
            errors.append(f"In {os.path.basename(script_path)}: @onready node '${node_path}' not found in {os.path.basename(scene_path)}")

check_node_paths(os.path.join(BASE_DIR, "scenes", "ui", "HUD.tscn"), os.path.join(BASE_DIR, "scripts", "HUD.gd"))
check_node_paths(os.path.join(BASE_DIR, "scenes", "ui", "TitleScreen.tscn"), os.path.join(BASE_DIR, "scripts", "TitleScreen.gd"))
check_node_paths(os.path.join(BASE_DIR, "scenes", "ui", "MainMenu.tscn"), os.path.join(BASE_DIR, "scripts", "MainMenu.gd"))
check_node_paths(os.path.join(BASE_DIR, "scenes", "ui", "ModeSelect.tscn"), os.path.join(BASE_DIR, "scripts", "ModeSelect.gd"))
check_node_paths(os.path.join(BASE_DIR, "scenes", "ui", "LevelSelect.tscn"), os.path.join(BASE_DIR, "scripts", "LevelSelect.gd"))
check_node_paths(os.path.join(BASE_DIR, "scenes", "ui", "Lobby.tscn"), os.path.join(BASE_DIR, "scripts", "Lobby.gd"))
check_node_paths(os.path.join(BASE_DIR, "scenes", "ui", "PauseMenu.tscn"), os.path.join(BASE_DIR, "scripts", "PauseMenu.gd"))
check_node_paths(os.path.join(BASE_DIR, "scenes", "ui", "Result.tscn"), os.path.join(BASE_DIR, "scripts", "ResultManager.gd"))
check_node_paths(os.path.join(BASE_DIR, "scenes", "ui", "Settings.tscn"), os.path.join(BASE_DIR, "scripts", "Settings.gd"))
check_node_paths(os.path.join(BASE_DIR, "scenes", "ui", "Credits.tscn"), os.path.join(BASE_DIR, "scripts", "Credits.gd"))

if errors:
    print(f"FAILED! Found {len(errors)} error(s):")
    for e in errors:
        print("  -", e)
else:
    print("ALL SCENE AND SCRIPT PATHS AND REFERENCES PASSED 100% PERFECTLY!")
