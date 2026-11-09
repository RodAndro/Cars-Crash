# Project Credits & Attributions
# Crown Rush: Arena Showdown

**Course:** ITSD 85 – Mobile Game Development with Level Progression and Offline/Online Multiplayer  
**Academic Term:** Final Laboratory Project  
**Author / Development Team:** Crown Rush Development Team  

---

## 1. Game Development & Engineering
- **Game Director & Lead Programmer:** ITSD 85 Student Developer
- **Game Engine:** Godot Engine 4.7 (Compatibility Renderer)
- **Programming Language:** GDScript (Godot 4.7+)
- **Networking Architecture:** Godot High-Level Multiplayer API (`ENetMultiplayerPeer`)
- **Persistence Architecture:** Godot `ConfigFile` (`user://save.cfg`)

---

## 2. Visual Art & UI Design
- **Original Vector Artwork:** All vehicle sprites, arena floor tiles, obstacle barriers, hazards, crowns, mystery boxes, projectiles, and UI icons were designed specifically for **Crown Rush: Arena Showdown**.
- **Asset Formats:** Scalable Vector Graphics (`.svg`), natively rasterized by Godot Engine for multi-resolution mobile rendering (HD, FHD, 2K, 4K).
- **Vehicle Roster:**
  - Sporty Racer (Player Car - Cyan/Blue)
  - Muscle Bruiser (Enemy AI - Red)
  - Desert Buggy (Enemy AI - Green)
  - Speedster (Enemy AI - Orange)
  - Elite Champion (Enemy AI / Online Guest - Purple)

---

## 3. Audio & Music Design
- **Audio Architecture:** Procedural 16-bit PCM Audio Synthesizer Engine (`AudioManager.gd`).
- **Sound Effects:** Self-contained algorithmic waveform generators producing zero-latency arcade SFX (cannon blast, projectile impact, crown collect chime, power-up sweep, boost thruster roar, explosion detonator, victory fanfare, defeat descending chime, button click).
- **Music:** Procedural 4-measure chiptune groove running in a seamless loop at 130 BPM.
- **Licensing:** 100% Free, Open-Source, and zero external copyrighted assets used.
