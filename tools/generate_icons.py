import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ICONS_DIR = os.path.join(BASE_DIR, "assets", "icons")

icon_shield_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">
  <path d="M 24 4 L 40 10 L 40 24 Q 40 38 24 44 Q 8 38 8 24 L 8 10 Z" fill="#0ea5e9" stroke="#38bdf8" stroke-width="2"/>
  <path d="M 24 10 L 34 14 L 34 24 Q 34 33 24 38 Q 14 33 14 24 L 14 14 Z" fill="#38bdf8" opacity="0.4"/>
</svg>"""

icon_nitro_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">
  <polygon points="26,4 12,24 22,24 18,44 36,20 24,20" fill="#f59e0b" stroke="#fef3c7" stroke-width="2"/>
</svg>"""

icon_rapid_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">
  <rect x="8" y="18" width="14" height="12" rx="3" fill="#ef4444" stroke="#fca5a5" stroke-width="2"/>
  <rect x="26" y="18" width="14" height="12" rx="3" fill="#ef4444" stroke="#fca5a5" stroke-width="2"/>
  <polygon points="20,12 28,12 24,6" fill="#fef08a"/>
  <polygon points="38,12 46,12 42,6" fill="#fef08a"/>
</svg>"""

icon_heart_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">
  <path d="M 24 40 L 8 24 Q 4 14 14 8 Q 20 6 24 14 Q 28 6 34 8 Q 44 14 40 24 Z" fill="#ef4444" stroke="#b91c1c" stroke-width="2"/>
</svg>"""

icon_pause_svg = """<svg xmlns="http://www.w3.org/2000/svg" width="48" height="48" viewBox="0 0 48 48">
  <rect x="12" y="8" width="8" height="32" rx="3" fill="#f8fafc"/>
  <rect x="28" y="8" width="8" height="32" rx="3" fill="#f8fafc"/>
</svg>"""

assets = {
    os.path.join(ICONS_DIR, "icon_shield.svg"): icon_shield_svg,
    os.path.join(ICONS_DIR, "icon_nitro.svg"): icon_nitro_svg,
    os.path.join(ICONS_DIR, "icon_rapid.svg"): icon_rapid_svg,
    os.path.join(ICONS_DIR, "icon_heart.svg"): icon_heart_svg,
    os.path.join(ICONS_DIR, "icon_pause.svg"): icon_pause_svg,
}

for path, content in assets.items():
    with open(path, "w", encoding="utf-8") as f:
        f.write(content.strip())
    print("Created:", path)
