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
5. **Endless Survival Mode:** A separate arena run with no campaign goal or countdown. Survive escalating AI waves and build an Endless-only crown high score.
6. **Independent Score Persistence:** `user://save.cfg` stores campaign unlocks/stars/scores separately from the Endless best score and audio settings.
7. **Local Wi-Fi Multiplayer:** Real-time 2-4 player battles using Godot's High-Level Multiplayer API (`ENetMultiplayerPeer`), with host IP display, manual host start, per-player scoreboards, and host-relayed shots and damage.
8. **Mobile-First UX:** Tailored for Android landscape with a 220x220 virtual joystick, 112x112 FIRE/BOOST touch targets, a 56x56 PAUSE control, and keyboard fallback for PC testing.
9. **Self-Contained Audio Engine:** Fully procedural 16-bit PCM waveform audio synthesis for all sound effects and background music with zero external dependencies.
10. **Car-Only Application Icon:** A centered 512x512 transparent PNG generated from the default player-car SVG without distortion.
11. **Smooth Vehicle Rendering:** 2D physics interpolation keeps moving cars and their attached name labels visually aligned.

---

## 🕹️ Controls Guide

### Mobile Touch Controls (Android)
- **Left Side:** Virtual Joystick (Steering, Acceleration, and Reverse)
- **Right Side (Bottom):** **BOOST** button (Thruster speed surge)
- **Right Side (Top):** **FIRE** button (Cannon projectile blast)
- **Top Right:** **PAUSE** button

Touch controls use enlarged hit targets: 220x220 for the joystick, 112x112 for FIRE and BOOST, and 56x56 for PAUSE in the 1280x720 game viewport.

### Desktop Testing Controls (PC / Editor)
- **Movement:** `W` / `Up Arrow` (Accelerate), `S` / `Down Arrow` (Reverse), `A` / `D` or `Left` / `Right Arrow` (Steer)
- **Fire Weapon:** `Space`
- **Boost:** `Shift`
- **Pause Menu:** `Escape`

### Endless Mode

Choose **ENDLESS MODE** directly from the main menu to start a standalone survival run. There is no campaign crown goal or countdown. Collect crowns for score, survive as long as possible, and face an additional AI rival every 45 seconds until the four-rival cap. The run ends when the player vehicle is destroyed.

The HUD and results screen show the Endless best score only during an Endless run. A new best is saved immediately under the separate `endless.high_score` key. Endless runs do not change campaign stars, level unlocks, or campaign high scores. **RUN AGAIN** restarts Endless; returning to the main menu leaves campaign progress unchanged.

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
│   │   ├── EndlessArena.tscn   # Separate endless survival mode
│   │   └── OnlineArena.tscn    # 2-4 player synchronized Wi-Fi showdown arena
│   └── ui/
│       ├── TitleScreen.tscn    # Animated splash screen
│       ├── MainMenu.tscn       # Main navigation, including Endless Mode
│       ├── ModeSelect.tscn     # Campaign, Endless, and online mode selection
│       ├── LevelSelect.tscn    # 5-level selector with locks & 3-star badges
│       ├── Lobby.tscn          # Local Wi-Fi Host/Join interface & IP display
│       ├── HUD.tscn            # In-game HUD, counters, touch controls, HP
│       ├── PauseMenu.tscn      # In-game pause modal
│       ├── Result.tscn         # Campaign, Endless, and online result screens
│       ├── Settings.tscn       # Audio volume sliders & progression reset
│       └── Credits.tscn        # Course and developer attribution
├── scripts/                    # GDScript source controllers
├── assets/                     # Original vector art and icons
└── docs/                       # GDD, Credits, changelog, report, and playtest templates
├── tools/                      # Scene and asset generators, report builder, project verifier
```

---

## 🌐 Local Wi-Fi Multiplayer Instructions

1. Connect **2-4 mobile devices** (or PC instances) to the **same Wi-Fi network**. The host can play with one to three guests.
2. **Device 1 (Host):**
   - Choose **WI-FI MULTIPLAYER** from the main menu.
   - Tap **HOST MATCH** and wait for at least one guest to join.
   - Note the **Local Wi-Fi IP Address** shown on screen (e.g. `192.168.1.15`).
3. **Device 2 (Guest):**
   - Choose **WI-FI MULTIPLAYER** from the main menu.
   - Enter the Host's IP address into the **Host IP** text field.
   - Tap **JOIN MATCH**. Repeat on up to three guest devices.
4. The host taps **START MATCH** when the lobby shows all desired players. Everyone loads into `OnlineArena.tscn` for a 90-second battle, and the final screen lists all players' scores.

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
| **R7** | Online multiplayer | **IMPLEMENTED:** ENet host-and-join flow supports 2-4 total players, synchronized car states and combat, and final standings. Live device-to-device joining still needs on-device verification. |
| **R8** | Connection handling | **PASS:** User-friendly alerts for connection failures and disconnects without freezing. |
| **R9** | Mobile compatibility | **PASS:** Android landscape 1280x720, virtual joystick, touch fire/boost buttons. |
| **R10** | Basic polish | **PASS:** Clean animated menus, sound controls, pause modal, and procedural audio. |
| **R11** | Endless mode | **PASS:** Separate timer-free survival arena with escalating AI waves; ends on player destruction. |
| **R12** | Independent Endless high score | **PASS:** Stored and displayed only in Endless; campaign scores, stars, and unlocks are unchanged. |
| **R13** | Mobile touch targets | **PASS:** Enlarged joystick, FIRE, BOOST, and PAUSE controls for landscape play. |
