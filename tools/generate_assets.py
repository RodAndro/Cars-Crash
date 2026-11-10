import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ART_DIR = os.path.join(BASE_DIR, "assets", "art")
ICONS_DIR = os.path.join(BASE_DIR, "assets", "icons")

os.makedirs(ART_DIR, exist_ok=True)
os.makedirs(ICONS_DIR, exist_ok=True)

# Helper function to write an SVG file
def save_svg(path, content):
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip())
    print(f"Created: {path}")

# 1. Player Car (Sporty Cyan/Blue with dual racing stripes)
player_car_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="96" height="54" viewBox="0 0 96 54">
  <defs>
    <linearGradient id="bodyGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#0284c7"/>
      <stop offset="60%" stop-color="#0ea5e9"/>
      <stop offset="100%" stop-color="#38bdf8"/>
    </linearGradient>
    <linearGradient id="glassGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0f172a"/>
      <stop offset="100%" stop-color="#1e293b"/>
    </linearGradient>
  </defs>
  <!-- Wheels -->
  <rect x="14" y="2" width="18" height="8" rx="3" fill="#1e293b" stroke="#0f172a" stroke-width="1.5"/>
  <rect x="64" y="2" width="18" height="8" rx="3" fill="#1e293b" stroke="#0f172a" stroke-width="1.5"/>
  <rect x="14" y="44" width="18" height="8" rx="3" fill="#1e293b" stroke="#0f172a" stroke-width="1.5"/>
  <rect x="64" y="44" width="18" height="8" rx="3" fill="#1e293b" stroke="#0f172a" stroke-width="1.5"/>
  
  <!-- Main Chassis -->
  <path d="M 6 12 Q 10 8 20 8 L 74 8 Q 88 8 92 20 L 92 34 Q 88 46 74 46 L 20 46 Q 10 46 6 42 Z" fill="url(#bodyGrad)" stroke="#0369a1" stroke-width="2"/>
  
  <!-- Rear Spoiler -->
  <rect x="4" y="10" width="6" height="34" rx="2" fill="#0369a1"/>
  
  <!-- Dual Racing Stripes -->
  <rect x="10" y="23" width="82" height="3" fill="#ffffff" opacity="0.9"/>
  <rect x="10" y="28" width="82" height="3" fill="#ffffff" opacity="0.9"/>
  
  <!-- Windshield and Windows -->
  <path d="M 38 14 L 62 14 L 56 40 L 38 40 Z" fill="url(#glassGrad)" stroke="#38bdf8" stroke-width="1"/>
  
  <!-- Roof Cannon Mount -->
  <circle cx="44" cy="27" r="7" fill="#1e293b" stroke="#0ea5e9" stroke-width="1.5"/>
  <rect x="44" y="25" width="16" height="4" rx="1.5" fill="#475569"/>
  <circle cx="44" cy="27" r="3" fill="#38bdf8"/>
  
  <!-- Headlights -->
  <polygon points="90,12 94,16 90,18" fill="#fef08a"/>
  <polygon points="90,36 94,38 90,42" fill="#fef08a"/>
</svg>"""

# 2. Enemy Car Red (Aggressive Muscle)
enemy_red_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="96" height="54" viewBox="0 0 96 54">
  <defs>
    <linearGradient id="redGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#991b1b"/>
      <stop offset="50%" stop-color="#dc2626"/>
      <stop offset="100%" stop-color="#f87171"/>
    </linearGradient>
  </defs>
  <!-- Wheels -->
  <rect x="14" y="2" width="18" height="8" rx="3" fill="#111827"/>
  <rect x="64" y="2" width="18" height="8" rx="3" fill="#111827"/>
  <rect x="14" y="44" width="18" height="8" rx="3" fill="#111827"/>
  <rect x="64" y="44" width="18" height="8" rx="3" fill="#111827"/>
  <!-- Chassis -->
  <path d="M 8 10 L 76 10 L 92 20 L 92 34 L 76 44 L 8 44 Z" fill="url(#redGrad)" stroke="#7f1d1d" stroke-width="2"/>
  <!-- Ramming Bumper -->
  <rect x="90" y="16" width="6" height="22" rx="2" fill="#374151"/>
  <!-- Cockpit -->
  <polygon points="36,16 64,16 58,38 36,38" fill="#1f2937" stroke="#f87171" stroke-width="1"/>
  <!-- Cannon -->
  <rect x="42" y="24" width="18" height="6" rx="2" fill="#1f2937" stroke="#991b1b" stroke-width="1"/>
  <circle cx="42" cy="27" r="4" fill="#ef4444"/>
</svg>"""

# 3. Enemy Car Green (Desert Buggy)
enemy_green_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="96" height="54" viewBox="0 0 96 54">
  <defs>
    <linearGradient id="greenGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#15803d"/>
      <stop offset="100%" stop-color="#22c55e"/>
    </linearGradient>
  </defs>
  <!-- Chunky Offroad Wheels -->
  <rect x="12" y="1" width="20" height="9" rx="3" fill="#0f172a" stroke="#334155" stroke-width="1"/>
  <rect x="64" y="1" width="20" height="9" rx="3" fill="#0f172a" stroke="#334155" stroke-width="1"/>
  <rect x="12" y="44" width="20" height="9" rx="3" fill="#0f172a" stroke="#334155" stroke-width="1"/>
  <rect x="64" y="44" width="20" height="9" rx="3" fill="#0f172a" stroke="#334155" stroke-width="1"/>
  <!-- Roll Cage & Body -->
  <path d="M 12 12 L 72 12 L 88 22 L 88 32 L 72 42 L 12 42 Z" fill="url(#greenGrad)" stroke="#14532d" stroke-width="2"/>
  <!-- External Cage Lines -->
  <line x1="28" y1="12" x2="68" y2="42" stroke="#0f172a" stroke-width="2"/>
  <line x1="28" y1="42" x2="68" y2="12" stroke="#0f172a" stroke-width="2"/>
  <!-- Cannon -->
  <circle cx="48" cy="27" r="6" fill="#0f172a"/>
  <rect x="48" y="24" width="16" height="6" rx="2" fill="#334155"/>
</svg>"""

# 4. Enemy Car Orange (Speedster)
enemy_orange_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="96" height="54" viewBox="0 0 96 54">
  <defs>
    <linearGradient id="orangeGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#c2410c"/>
      <stop offset="100%" stop-color="#f97316"/>
    </linearGradient>
  </defs>
  <rect x="14" y="2" width="18" height="8" rx="3" fill="#18181b"/>
  <rect x="64" y="2" width="18" height="8" rx="3" fill="#18181b"/>
  <rect x="14" y="44" width="18" height="8" rx="3" fill="#18181b"/>
  <rect x="64" y="44" width="18" height="8" rx="3" fill="#18181b"/>
  <path d="M 10 12 L 78 12 L 94 27 L 78 42 L 10 42 Z" fill="url(#orangeGrad)" stroke="#7c2d12" stroke-width="2"/>
  <polygon points="34,16 66,16 56,38 34,38" fill="#18181b"/>
  <circle cx="46" cy="27" r="5" fill="#f97316"/>
  <rect x="46" y="25" width="16" height="4" fill="#27272a"/>
</svg>"""

# 5. Enemy Car Purple (Elite Champion)
enemy_purple_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="96" height="54" viewBox="0 0 96 54">
  <defs>
    <linearGradient id="purpGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#6b21a8"/>
      <stop offset="100%" stop-color="#a855f7"/>
    </linearGradient>
  </defs>
  <rect x="14" y="2" width="18" height="8" rx="3" fill="#09090b"/>
  <rect x="64" y="2" width="18" height="8" rx="3" fill="#09090b"/>
  <rect x="14" y="44" width="18" height="8" rx="3" fill="#09090b"/>
  <rect x="64" y="44" width="18" height="8" rx="3" fill="#09090b"/>
  <path d="M 6 10 L 76 10 L 92 27 L 76 44 L 6 44 Z" fill="url(#purpGrad)" stroke="#3b0764" stroke-width="2"/>
  <polygon points="38,15 65,15 60,39 38,39" fill="#09090b" stroke="#e9d5ff" stroke-width="1"/>
  <circle cx="48" cy="27" r="7" fill="#3b0764" stroke="#c084fc" stroke-width="1.5"/>
  <rect x="48" y="25" width="18" height="4" fill="#e9d5ff"/>
</svg>"""

# 6. Crown (Sparkling golden crown with ruby jewels)
crown_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">
  <defs>
    <linearGradient id="crownGold" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#fef08a"/>
      <stop offset="40%" stop-color="#eab308"/>
      <stop offset="100%" stop-color="#ca8a04"/>
    </linearGradient>
    <filter id="glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur stdDeviation="3" result="blur"/>
      <feComposite in="SourceGraphic" in2="blur" operator="over"/>
    </filter>
  </defs>
  <circle cx="32" cy="32" r="26" fill="#fef08a" opacity="0.2" filter="url(#glow)"/>
  <!-- Crown Base & Spikes -->
  <path d="M 12 44 L 18 20 L 27 32 L 32 16 L 37 32 L 46 20 L 52 44 Z" fill="url(#crownGold)" stroke="#854d0e" stroke-width="2"/>
  <rect x="12" y="44" width="40" height="8" rx="2" fill="#ca8a04" stroke="#854d0e" stroke-width="1.5"/>
  <!-- Jewels -->
  <circle cx="18" cy="20" r="3.5" fill="#ef4444"/>
  <circle cx="32" cy="16" r="4.5" fill="#38bdf8"/>
  <circle cx="46" cy="20" r="3.5" fill="#ef4444"/>
  <circle cx="24" cy="48" r="2.5" fill="#22c55e"/>
  <circle cx="32" cy="48" r="3" fill="#ef4444"/>
  <circle cx="40" cy="48" r="2.5" fill="#22c55e"/>
</svg>"""

# 7. Mystery Box (Glowing Power-up Crate)
mystery_box_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">
  <defs>
    <linearGradient id="boxGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#fbbf24"/>
      <stop offset="100%" stop-color="#d97706"/>
    </linearGradient>
  </defs>
  <rect x="6" y="6" width="52" height="52" rx="10" fill="url(#boxGrad)" stroke="#78350f" stroke-width="3"/>
  <!-- Corner Metal Rivets -->
  <rect x="6" y="6" width="12" height="12" rx="3" fill="#92400e"/>
  <rect x="46" y="6" width="12" height="12" rx="3" fill="#92400e"/>
  <rect x="6" y="46" width="12" height="12" rx="3" fill="#92400e"/>
  <rect x="46" y="46" width="12" height="12" rx="3" fill="#92400e"/>
  <!-- Glowing Question Mark -->
  <text x="32" y="44" font-family="Arial, sans-serif" font-weight="900" font-size="34" fill="#ffffff" text-anchor="middle" stroke="#78350f" stroke-width="2">?</text>
</svg>"""

# 8. Projectile (Glowing Plasma Energy Bullet)
projectile_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="32" height="16" viewBox="0 0 32 16">
  <defs>
    <linearGradient id="projGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#f59e0b" stop-opacity="0.2"/>
      <stop offset="40%" stop-color="#f97316"/>
      <stop offset="100%" stop-color="#fef08a"/>
    </linearGradient>
  </defs>
  <ellipse cx="16" cy="8" rx="15" ry="6" fill="url(#projGrad)"/>
  <ellipse cx="24" cy="8" rx="6" ry="3" fill="#ffffff"/>
</svg>"""

# 9. Shield Bubble
shield_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="120" height="120" viewBox="0 0 120 120">
  <circle cx="60" cy="60" r="54" fill="#38bdf8" fill-opacity="0.2" stroke="#0ea5e9" stroke-width="3.5" stroke-dasharray="6,4"/>
  <circle cx="60" cy="60" r="48" fill="none" stroke="#e0f2fe" stroke-width="1.5" stroke-opacity="0.6"/>
</svg>"""

# 10. Nitro Booster Flame
nitro_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="48" height="24" viewBox="0 0 48 24">
  <defs>
    <linearGradient id="flameGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0"/>
      <stop offset="50%" stop-color="#0284c7"/>
      <stop offset="100%" stop-color="#fef08a"/>
    </linearGradient>
  </defs>
  <polygon points="48,12 28,4 0,12 28,20" fill="url(#flameGrad)"/>
  <polygon points="48,12 34,8 14,12 34,16" fill="#ffffff"/>
</svg>"""

# 11. Obstacles
obstacle_block_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">
  <rect x="2" y="2" width="60" height="60" rx="6" fill="#475569" stroke="#1e293b" stroke-width="3"/>
  <line x1="8" y1="8" x2="56" y2="56" stroke="#334155" stroke-width="4"/>
  <line x1="8" y1="56" x2="56" y2="8" stroke="#334155" stroke-width="4"/>
  <circle cx="8" cy="8" r="3" fill="#94a3b8"/>
  <circle cx="56" cy="8" r="3" fill="#94a3b8"/>
  <circle cx="8" cy="56" r="3" fill="#94a3b8"/>
  <circle cx="56" cy="56" r="3" fill="#94a3b8"/>
</svg>"""

rock_obstacle_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 64 64">
  <polygon points="12,32 20,12 44,8 54,24 50,48 30,56 16,48" fill="#78716c" stroke="#44403c" stroke-width="3"/>
  <polygon points="20,16 40,12 48,24 28,28" fill="#a8a29e" opacity="0.6"/>
</svg>"""

hazard_laser_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="128" height="32" viewBox="0 0 128 32">
  <rect x="0" y="8" width="128" height="16" rx="4" fill="#ef4444" opacity="0.3"/>
  <rect x="0" y="12" width="128" height="8" rx="2" fill="#f87171"/>
  <rect x="0" y="14" width="128" height="4" fill="#ffffff"/>
  <circle cx="8" cy="16" r="6" fill="#991b1b"/>
  <circle cx="120" cy="16" r="6" fill="#991b1b"/>
</svg>"""

# Arena Floor Tiles
tile_asphalt_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128">
  <rect width="128" height="128" fill="#1e293b"/>
  <rect x="1" y="1" width="126" height="126" fill="none" stroke="#334155" stroke-width="1" opacity="0.4"/>
  <circle cx="24" cy="40" r="2" fill="#0f172a" opacity="0.4"/>
  <circle cx="88" cy="92" r="3" fill="#0f172a" opacity="0.4"/>
</svg>"""

tile_sand_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128">
  <rect width="128" height="128" fill="#d97706" opacity="0.85"/>
  <path d="M 0 30 Q 32 10 64 30 T 128 30" fill="none" stroke="#b45309" stroke-width="2" opacity="0.4"/>
  <path d="M 0 90 Q 32 70 64 90 T 128 90" fill="none" stroke="#b45309" stroke-width="2" opacity="0.4"/>
</svg>"""

tile_neon_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128">
  <rect width="128" height="128" fill="#09090b"/>
  <rect x="0" y="0" width="128" height="128" fill="none" stroke="#06b6d4" stroke-width="1.5" opacity="0.25"/>
  <circle cx="64" cy="64" r="2" fill="#22d3ee" opacity="0.5"/>
</svg>"""

tile_junkyard_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128">
  <rect width="128" height="128" fill="#3f3f46"/>
  <line x1="0" y1="0" x2="128" y2="128" stroke="#27272a" stroke-width="1" opacity="0.3"/>
  <line x1="128" y1="0" x2="0" y2="128" stroke="#27272a" stroke-width="1" opacity="0.3"/>
  <rect x="30" y="30" width="68" height="68" fill="#52525b" stroke="#71717a" stroke-width="1" opacity="0.2"/>
</svg>"""

tile_champion_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128">
  <rect width="128" height="128" fill="#18181b"/>
  <polygon points="64,10 118,64 64,118 10,64" fill="none" stroke="#eab308" stroke-width="2" opacity="0.3"/>
  <circle cx="64" cy="64" r="16" fill="none" stroke="#eab308" stroke-width="1.5" opacity="0.4"/>
</svg>"""

# UI Icons & Controls
joystick_base_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="180" height="180" viewBox="0 0 180 180">
  <circle cx="90" cy="90" r="82" fill="#0f172a" fill-opacity="0.4" stroke="#38bdf8" stroke-width="4" stroke-opacity="0.6"/>
  <circle cx="90" cy="90" r="54" fill="none" stroke="#38bdf8" stroke-width="1.5" stroke-opacity="0.3"/>
  <line x1="90" y1="20" x2="90" y2="160" stroke="#38bdf8" stroke-width="1" stroke-opacity="0.2"/>
  <line x1="20" y1="90" x2="160" y2="90" stroke="#38bdf8" stroke-width="1" stroke-opacity="0.2"/>
</svg>"""

joystick_knob_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="80" height="80" viewBox="0 0 80 80">
  <defs>
    <radialGradient id="knobGrad" cx="35%" cy="35%" r="65%">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="100%" stop-color="#0369a1"/>
    </radialGradient>
  </defs>
  <circle cx="40" cy="40" r="36" fill="url(#knobGrad)" stroke="#e0f2fe" stroke-width="3"/>
  <circle cx="40" cy="40" r="14" fill="#ffffff" opacity="0.4"/>
</svg>"""

btn_fire_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100" viewBox="0 0 100 100">
  <defs>
    <radialGradient id="fireBtnGrad" cx="35%" cy="35%" r="65%">
      <stop offset="0%" stop-color="#ef4444"/>
      <stop offset="100%" stop-color="#991b1b"/>
    </radialGradient>
  </defs>
  <circle cx="50" cy="50" r="46" fill="url(#fireBtnGrad)" stroke="#fecaca" stroke-width="3"/>
  <!-- Crosshair / Bullet Icon -->
  <circle cx="50" cy="50" r="20" fill="none" stroke="#ffffff" stroke-width="3.5"/>
  <line x1="50" y1="20" x2="50" y2="35" stroke="#ffffff" stroke-width="3.5" stroke-linecap="round"/>
  <line x1="50" y1="65" x2="50" y2="80" stroke="#ffffff" stroke-width="3.5" stroke-linecap="round"/>
  <line x1="20" y1="50" x2="35" y2="50" stroke="#ffffff" stroke-width="3.5" stroke-linecap="round"/>
  <line x1="65" y1="50" x2="80" y2="50" stroke="#ffffff" stroke-width="3.5" stroke-linecap="round"/>
  <circle cx="50" cy="50" r="5" fill="#ffffff"/>
</svg>"""

btn_boost_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="90" height="90" viewBox="0 0 90 90">
  <defs>
    <radialGradient id="boostBtnGrad" cx="35%" cy="35%" r="65%">
      <stop offset="0%" stop-color="#f59e0b"/>
      <stop offset="100%" stop-color="#b45309"/>
    </radialGradient>
  </defs>
  <circle cx="45" cy="45" r="40" fill="url(#boostBtnGrad)" stroke="#fef3c7" stroke-width="3"/>
  <!-- Lightning / Nitro Icon -->
  <polygon points="48,16 26,44 42,44 38,72 64,40 48,40" fill="#ffffff" stroke="#78350f" stroke-width="1.5"/>
</svg>"""

icon_star_filled_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">
  <polygon points="24,2 30,17 46,17 33,27 38,42 24,32 10,42 15,27 2,17 18,17" fill="#eab308" stroke="#ca8a04" stroke-width="2"/>
</svg>"""

icon_star_empty_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">
  <polygon points="24,2 30,17 46,17 33,27 38,42 24,32 10,42 15,27 2,17 18,17" fill="#334155" stroke="#64748b" stroke-width="2"/>
</svg>"""

icon_lock_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">
  <rect x="10" y="20" width="28" height="22" rx="4" fill="#64748b" stroke="#334155" stroke-width="2"/>
  <path d="M 16 20 L 16 14 Q 16 6 24 6 Q 32 6 32 14 L 32 20" fill="none" stroke="#64748b" stroke-width="4"/>
  <circle cx="24" cy="30" r="3" fill="#0f172a"/>
  <line x1="24" y1="30" x2="24" y2="36" stroke="#0f172a" stroke-width="2"/>
</svg>"""

# Save all
assets = {
    os.path.join(ART_DIR, "player_car.svg"): player_car_svg,
    os.path.join(ART_DIR, "enemy_car_red.svg"): enemy_red_svg,
    os.path.join(ART_DIR, "enemy_car_green.svg"): enemy_green_svg,
    os.path.join(ART_DIR, "enemy_car_orange.svg"): enemy_orange_svg,
    os.path.join(ART_DIR, "enemy_car_purple.svg"): enemy_purple_svg,
    os.path.join(ART_DIR, "crown.svg"): crown_svg,
    os.path.join(ART_DIR, "mystery_box.svg"): mystery_box_svg,
    os.path.join(ART_DIR, "projectile.svg"): projectile_svg,
    os.path.join(ART_DIR, "shield_bubble.svg"): shield_svg,
    os.path.join(ART_DIR, "nitro_flame.svg"): nitro_svg,
    os.path.join(ART_DIR, "obstacle_block.svg"): obstacle_block_svg,
    os.path.join(ART_DIR, "rock_obstacle.svg"): rock_obstacle_svg,
    os.path.join(ART_DIR, "hazard_laser.svg"): hazard_laser_svg,
    os.path.join(ART_DIR, "tile_asphalt.svg"): tile_asphalt_svg,
    os.path.join(ART_DIR, "tile_sand.svg"): tile_sand_svg,
    os.path.join(ART_DIR, "tile_neon.svg"): tile_neon_svg,
    os.path.join(ART_DIR, "tile_junkyard.svg"): tile_junkyard_svg,
    os.path.join(ART_DIR, "tile_champion.svg"): tile_champion_svg,
    os.path.join(ICONS_DIR, "joystick_base.svg"): joystick_base_svg,
    os.path.join(ICONS_DIR, "joystick_knob.svg"): joystick_knob_svg,
    os.path.join(ICONS_DIR, "btn_fire.svg"): btn_fire_svg,
    os.path.join(ICONS_DIR, "btn_boost.svg"): btn_boost_svg,
    os.path.join(ICONS_DIR, "icon_crown.svg"): crown_svg,
    os.path.join(ICONS_DIR, "icon_star_filled.svg"): icon_star_filled_svg,
    os.path.join(ICONS_DIR, "icon_star_empty.svg"): icon_star_empty_svg,
    os.path.join(ICONS_DIR, "icon_lock.svg"): icon_lock_svg,
}

for path, content in assets.items():
    save_svg(path, content)

print("Successfully generated all 25 game assets!")
