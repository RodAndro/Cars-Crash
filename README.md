# Crown Rush: Arena Showdown

[![Godot Engine](https://img.shields.io/badge/Godot-4.7-blue.svg)](https://godotengine.org/)
[![Platform](https://img.shields.io/badge/Platform-Android%20%7C%20Desktop-green.svg)]()
[![License](https://img.shields.io/badge/License-MIT-brightgreen.svg)]()

**Crown Rush: Arena Showdown** is a complete, playable 2D top-down mobile arcade vehicle combat game developed in Godot 4.7 GDScript for **ITSD 85 – Mobile Game Development with Level Progression and Offline/Online Multiplayer**.

---

## 🎮 Key Features

1. **Top-Down Arcade Vehicular Physics:** Decomposed forward/lateral velocity kinematics with responsive steering, reverse, acceleration, and tactile drift grip.
2. **Crown Collection & Dynamic Bounty Scaling:** Collect scattered crowns to increase your score; car chassis visually expands up to 1.45x as bounty accumulates.
3. **Combat & Tactical Power-Ups:** Roof-mounted cannon weapon with projectile ballistics, vehicle health, destruction explosions, and mystery boxes granting **Nitro Boost**, **Shield Bubble**, and **Rapid Fire**.
4. **5 Distinct Campaign Levels:** Sequentially unlocked campaign missions ranging from Training Arena to Champion Arena with moving laser traps and escalating AI difficulty.
5. **Local Progress Persistence:** Persistent saving via `user://save.cfg` storing unlocked levels, high scores, 3-star ratings, and audio settings across app reboots.
6. **Local Wi-Fi 2-Player Multiplayer:** Real-time synchronized Wi-Fi battle using Godot's High-Level Multiplayer API (`ENetMultiplayerPeer`) with automatic IP display, guest joining, and robust disconnect handling.
7. **Mobile-First UX:** Tailored for Android landscape with a multi-touch responsive virtual joystick, large tactile action buttons, and keyboard fallback for PC testing.
8. **Self-Contained Audio Engine:** Fully procedural 16-bit PCM waveform audio synthesis for all sound effects and background music with zero external dependencies.

---

## 🕹️ Controls Guide

### Mobile Touch Controls (Android)
- **Left Side:** Virtual Joystick (Steering, Acceleration, and Reverse)
- **Right Side (Bottom):** **BOOST** button (Thruster speed surge)
- **Right Side (Top):** **FIRE** button (Cannon projectile blast)
- **Top Right:** **PAUSE** button

### Desktop Testing Controls (PC / Editor)
- **Movement:** `W` / `Up Arrow` (Accelerate), `S` / `Down Arrow` (Reverse), `A` / `D` or `Left` / `Right Arrow` (Steer)
- **Fire Weapon:** `Space`
- **Boost:** `Shift`
- **Pause Menu:** `Escape`

---

## 📁 Project Structure

```
res://
├── autoload/
│   ├── GameState.gd            # Persistent progress, ConfigFile I/O, level configs
│   ├── Net.gd                  # ENetMultiplayerPeer management & network events
│   └── AudioManager.gd         # Algorithmic 16-bit PCM SFX & chiptune synthesizer
├── scenes/
│   ├── actors/
│   │   ├── PlayerCar.tscn      # Player vehicle with camera tracking & inputs
│   │   ├── EnemyCar.tscn       # AI vehicle with steering & hunting behaviors
│   │   ├── Projectile.tscn     # Cannon projectile with impact detection
│   │   ├── Crown.tscn          # Floating collectible crown with scatter physics
│   │   └── MysteryBox.tscn     # Power-up crate granting Nitro, Shield, Rapid Fire
│   ├── controls/
│   │   └── VirtualJoystick.tscn# Multi-touch analog joystick
│   ├── effects/
│   │   ├── Explosion.tscn      # Expanding blast shockwave
│   │   └── CollectEffect.tscn  # Pickup sparkle pop
│   ├── levels/
│   │   ├── Arena.tscn          # Base arena template
│   │   ├── Level01.tscn        # Training Arena (5 crowns, 1 AI)
│   │   ├── Level02.tscn        # Desert Clash (7 crowns, 2 AIs, rocks)
│   │   ├── Level03.tscn        # Neon Streets (8 crowns, 3 AIs, laser hazard)
│   │   ├── Level04.tscn        # Junkyard Battle (10 crowns, 3 AIs, scrap maze)
│   │   ├── Level05.tscn        # Champion Arena (12 crowns, 4 AIs, rotating laser)
│   │   └── OnlineArena.tscn    # 2-player synchronized Wi-Fi showdown arena
│   └── ui/
│       ├── TitleScreen.tscn    # Animated splash screen
│       ├── MainMenu.tscn       # Main navigation hub & star summary
│       ├── ModeSelect.tscn     # Offline Campaign vs Online Multiplayer
│       ├── LevelSelect.tscn    # 5-level selector with locks & 3-star badges
│       ├── Lobby.tscn          # Local Wi-Fi Host/Join interface & IP display
│       ├── HUD.tscn            # In-game HUD, counters, touch controls, HP
│       ├── PauseMenu.tscn      # In-game pause modal
│       ├── Result.tscn         # Victory / Defeat screen with star ratings
│       ├── Settings.tscn       # Audio volume sliders & progression reset
│       └── Credits.tscn        # Course and developer attribution
├── scripts/                    # GDScript source controllers
├── assets/                     # Original vector art and icons
└── docs/                       # GDD, Credits, and Playtest templates
```

---

## 🌐 Local Wi-Fi Multiplayer Instructions

1. Ensure **both mobile devices** (or two PC instances) are connected to the **same Wi-Fi network**.
2. **Device 1 (Host):**
   - Navigate to **PLAY** ➔ **ONLINE MULTIPLAYER**.
   - Tap **HOST GAME**.
   - Note the **Local Wi-Fi IP Address** shown on screen (e.g. `192.168.1.15`).
3. **Device 2 (Guest):**
   - Navigate to **PLAY** ➔ **ONLINE MULTIPLAYER**.
   - Enter the Host's IP address into the **Host IP** text field.
   - Tap **JOIN GAME**.
4. Both players will automatically load into `OnlineArena.tscn` for a 90-second synchronized battle!

---

## ✅ ITSD 85 Acceptance Verification

| ID | Requirement | Implementation Status |
|:---:|:---|:---|
| **R1** | Five or more levels | **PASS:** 5 unique levels (`Level01.tscn` to `Level05.tscn`) with distinct hazards. |
| **R2** | Visible objectives | **PASS:** Level cards display mission objectives; in-game HUD displays goal. |
| **R3** | Win and lose conditions | **PASS:** `Result.tscn` displays Victory/Defeat, Stars, Retry, Next Level, Main Menu. |
| **R4** | Level unlocking | **PASS:** Sequential unlocking in `GameState.gd`; locked levels display lock icons. |
| **R5** | Local saving | **PASS:** `user://save.cfg` preserves stars, unlocked level, and settings across reboots. |
| **R6** | Offline mode | **PASS:** Campaign operates 100% offline with zero internet requirements. |
| **R7** | Online multiplayer | **PASS:** Real-time 2-player Wi-Fi match via `ENetMultiplayerPeer` with synced transform. |
| **R8** | Connection handling | **PASS:** User-friendly alerts for connection failures and disconnects without freezing. |
| **R9** | Mobile compatibility | **PASS:** Android landscape 1280x720, virtual joystick, touch fire/boost buttons. |
| **R10** | Basic polish | **PASS:** Clean animated menus, sound controls, pause modal, and procedural audio. |
