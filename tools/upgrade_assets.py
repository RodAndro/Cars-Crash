import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ART_DIR = os.path.join(BASE_DIR, "assets", "art")
ICONS_DIR = os.path.join(BASE_DIR, "assets", "icons")

# 1. Clean Golden Crown (No filters that cause Godot black box artifact!)
clean_crown_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="128" height="128" viewBox="0 0 128 128">
  <defs>
    <linearGradient id="goldGrad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#fffbeb"/>
      <stop offset="25%" stop-color="#fef08a"/>
      <stop offset="60%" stop-color="#eab308"/>
      <stop offset="100%" stop-color="#9a3412"/>
    </linearGradient>
    <linearGradient id="gemRed" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#f87171"/>
      <stop offset="100%" stop-color="#991b1b"/>
    </linearGradient>
    <linearGradient id="gemCyan" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#67e8f9"/>
      <stop offset="100%" stop-color="#0e7490"/>
    </linearGradient>
    <radialGradient id="sunburst" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#fef08a" stop-opacity="0.6"/>
      <stop offset="60%" stop-color="#eab308" stop-opacity="0.2"/>
      <stop offset="100%" stop-color="#ca8a04" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <!-- Background Sunburst Glow -->
  <circle cx="64" cy="64" r="58" fill="url(#sunburst)"/>
  
  <!-- Crown Drop Shadow -->
  <path d="M 24 88 L 32 44 L 50 64 L 64 36 L 78 64 L 96 44 L 104 88 Z" fill="#0f172a" opacity="0.35" transform="translate(0, 4)"/>
  
  <!-- Crown Main Body -->
  <path d="M 24 86 L 32 42 L 50 62 L 64 34 L 78 62 L 96 42 L 104 86 Z" fill="url(#goldGrad)" stroke="#78350f" stroke-width="3" stroke-linejoin="round"/>
  
  <!-- Crown Headband Base -->
  <rect x="22" y="86" width="84" height="16" rx="4" fill="#b45309" stroke="#78350f" stroke-width="2.5"/>
  <rect x="26" y="88" width="76" height="6" rx="2" fill="#fde047" opacity="0.7"/>

  <!-- Jewels on Spikes -->
  <circle cx="32" cy="42" r="7" fill="url(#gemRed)" stroke="#450a0a" stroke-width="2"/>
  <circle cx="30" cy="40" r="2.5" fill="#ffffff" opacity="0.8"/>

  <circle cx="64" cy="34" r="9" fill="url(#gemCyan)" stroke="#083344" stroke-width="2"/>
  <circle cx="61" cy="31" r="3" fill="#ffffff" opacity="0.9"/>

  <circle cx="96" cy="42" r="7" fill="url(#gemRed)" stroke="#450a0a" stroke-width="2"/>
  <circle cx="94" cy="40" r="2.5" fill="#ffffff" opacity="0.8"/>

  <!-- Headband Embedded Gems -->
  <circle cx="44" cy="94" r="4.5" fill="url(#gemRed)" stroke="#450a0a" stroke-width="1.5"/>
  <polygon points="64,88 69,94 64,100 59,94" fill="url(#gemCyan)" stroke="#083344" stroke-width="1.5"/>
  <circle cx="84" cy="94" r="4.5" fill="url(#gemRed)" stroke="#450a0a" stroke-width="1.5"/>
</svg>"""

# 2. Car Ground Shadow (Clean soft shadow to ground the cars)
car_shadow_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="120" height="70" viewBox="0 0 120 70">
  <defs>
    <radialGradient id="shadowGrad" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#020617" stop-opacity="0.6"/>
      <stop offset="60%" stop-color="#020617" stop-opacity="0.3"/>
      <stop offset="100%" stop-color="#020617" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <ellipse cx="60" cy="35" rx="55" ry="30" fill="url(#shadowGrad)"/>
</svg>"""

# 3. Podium / Spotlight Glow for Title Showcase
podium_glow_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="400" height="200" viewBox="0 0 400 200">
  <defs>
    <radialGradient id="podiumGrad" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#38bdf8" stop-opacity="0.45"/>
      <stop offset="40%" stop-color="#0284c7" stop-opacity="0.25"/>
      <stop offset="75%" stop-color="#0f172a" stop-opacity="0.1"/>
      <stop offset="100%" stop-color="#0f172a" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="coreSpot" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#e0f2fe" stop-opacity="0.8"/>
      <stop offset="100%" stop-color="#38bdf8" stop-opacity="0"/>
    </radialGradient>
  </defs>
  <ellipse cx="200" cy="100" rx="190" ry="85" fill="url(#podiumGrad)"/>
  <ellipse cx="200" cy="100" rx="150" ry="55" fill="none" stroke="#38bdf8" stroke-width="2.5" stroke-opacity="0.6" stroke-dasharray="12,8"/>
  <ellipse cx="200" cy="100" rx="90" ry="30" fill="url(#coreSpot)"/>
</svg>"""

# 4. Arena Center Marking (Emblem for arena battlefield)
arena_markings_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="300" height="300" viewBox="0 0 300 300">
  <defs>
    <linearGradient id="ringGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#f59e0b" stop-opacity="0.4"/>
      <stop offset="100%" stop-color="#d97706" stop-opacity="0.1"/>
    </linearGradient>
  </defs>
  <!-- Outer Battle Circle -->
  <circle cx="150" cy="150" r="140" fill="none" stroke="#f59e0b" stroke-width="4" stroke-opacity="0.35" stroke-dasharray="16,10"/>
  <circle cx="150" cy="150" r="110" fill="url(#ringGrad)"/>
  <circle cx="150" cy="150" r="70" fill="none" stroke="#ffffff" stroke-width="2" stroke-opacity="0.2"/>
  
  <!-- Center Star/Crown Motif -->
  <polygon points="150,90 162,125 198,125 168,146 180,180 150,158 120,180 132,146 102,125 138,125" fill="#fde047" opacity="0.3"/>
</svg>"""

# 5. Wall Chevron Stripe (Racing Barrier Chevrons)
wall_chevron_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="128" height="32" viewBox="0 0 128 32">
  <rect width="128" height="32" fill="#18181b"/>
  <polygon points="0,0 20,0 36,32 16,32" fill="#eab308"/>
  <polygon points="32,0 52,0 68,32 48,32" fill="#eab308"/>
  <polygon points="64,0 84,0 100,32 80,32" fill="#eab308"/>
  <polygon points="96,0 116,0 132,32 112,32" fill="#eab308"/>
  <rect x="0" y="0" width="128" height="3" fill="#fde047"/>
  <rect x="0" y="29" width="128" height="3" fill="#ca8a04"/>
</svg>"""

# 6. Logo Title Graphic (Vector badge for Main Menu and Title)
logo_title_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="560" height="180" viewBox="0 0 560 180">
  <defs>
    <linearGradient id="titleGold" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#ffffff"/>
      <stop offset="20%" stop-color="#fef08a"/>
      <stop offset="55%" stop-color="#eab308"/>
      <stop offset="100%" stop-color="#ca8a04"/>
    </linearGradient>
    <linearGradient id="ribbonCyan" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#0369a1"/>
      <stop offset="50%" stop-color="#0ea5e9"/>
      <stop offset="100%" stop-color="#0284c7"/>
    </linearGradient>
  </defs>

  <!-- Crown on Top Center -->
  <path d="M 252 50 L 258 24 L 270 36 L 280 18 L 290 36 L 302 24 L 308 50 Z" fill="#fde047" stroke="#78350f" stroke-width="2.5"/>
  <rect x="250" y="50" width="60" height="10" rx="3" fill="#b45309"/>
  <circle cx="280" cy="18" r="4" fill="#38bdf8"/>
  <circle cx="258" cy="24" r="3" fill="#ef4444"/>
  <circle cx="302" cy="24" r="3" fill="#ef4444"/>

  <!-- Main Title Shadow -->
  <text x="280" y="112" font-family="'Segoe UI', Impact, Arial, sans-serif" font-weight="900" font-style="italic" font-size="64" fill="#0f172a" text-anchor="middle">CROWN RUSH</text>

  <!-- Main Title Text -->
  <text x="280" y="108" font-family="'Segoe UI', Impact, Arial, sans-serif" font-weight="900" font-style="italic" font-size="64" fill="url(#titleGold)" stroke="#78350f" stroke-width="4" text-anchor="middle">CROWN RUSH</text>

  <!-- Ribbon Banner Behind Subtitle -->
  <polygon points="120,132 440,132 425,165 135,165" fill="url(#ribbonCyan)" stroke="#38bdf8" stroke-width="2"/>
  <polygon points="110,140 120,132 120,165 110,157" fill="#0c4a6e"/>
  <polygon points="450,140 440,132 440,165 450,157" fill="#0c4a6e"/>

  <!-- Subtitle Text -->
  <text x="280" y="155" font-family="'Segoe UI', Arial, sans-serif" font-weight="800" font-size="20" fill="#ffffff" letter-spacing="4" text-anchor="middle">ARENA SHOWDOWN</text>
</svg>"""

files_to_write = {
    os.path.join(ART_DIR, "crown.svg"): clean_crown_svg,
    os.path.join(ICONS_DIR, "icon_crown.svg"): clean_crown_svg,
    os.path.join(ART_DIR, "car_shadow.svg"): car_shadow_svg,
    os.path.join(ART_DIR, "podium_glow.svg"): podium_glow_svg,
    os.path.join(ART_DIR, "arena_markings.svg"): arena_markings_svg,
    os.path.join(ART_DIR, "wall_chevron.svg"): wall_chevron_svg,
    os.path.join(ART_DIR, "logo_title.svg"): logo_title_svg,
}

for path, content in files_to_write.items():
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip())
    print("Updated asset:", os.path.basename(path))

print("Asset upgrades completed successfully!")
