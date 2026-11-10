# Project Credits & Attributions
# Crown Rush: Arena Showdown

**Course:** ITSD 85 – Mobile Game Development with Level Progression and Offline/Online Multiplayer  
**Academic Term:** Final Laboratory Project  
**Creator credit shown in the game:** Rod Andro Cutillar (per the title-screen credit and changelog). Add any other team members, roles, section, and contact details before submission.

---

## 1. Game Development & Engineering
- **Game Director & Lead Programmer:** Roles and individual contributions are not documented; confirm them from the team contribution records before submission.
- **Game Engine:** Godot Engine 4.7 (Compatibility Renderer)
- **Programming Language:** GDScript (Godot 4.7+)
- **Networking Architecture:** Godot High-Level Multiplayer API (`ENetMultiplayerPeer`)
- **Persistence Architecture:** Godot `ConfigFile` (`user://save.cfg`)

---

## 2. Visual Art & UI Design
- The repository contains project-specific SVG artwork for vehicles, arena floors, obstacles, hazards, crowns, mystery boxes, projectiles, and icons.
- The source files do not include per-asset creator records, source links, or license statements. The development team should confirm authorship and license before submission; no third-party license is asserted here.
- **Asset Formats:** Scalable Vector Graphics (`.svg`), imported by Godot for rendering.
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
- **Licensing/provenance:** The implementation uses procedural audio code and no separate audio files are present in the asset inventory. Confirm the code authorship before making a licensing claim. No third-party asset license is asserted here.

## 4. Attribution Follow-up

Before submission, list each externally sourced asset with its creator, source URL, and license. If an asset was created by a team member, record the creator and the team's chosen license. Repository contents alone do not establish authorship or license terms.
