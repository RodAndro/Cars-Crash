# Crown Rush: Arena Showdown

## Team Members

The title screen credits **Rod Andro Cutillar** as creator. Add the full submitting team roster, roles, and section before submission.

## About the Game

An existing Godot 4.7 2D mobile arcade vehicle-combat game. The offline campaign has five arenas with crown and car-destruction objectives, while Endless tracks both crowns and player-attributed enemy car destroys. Local Wi-Fi matches use ENet. The Android preset and touch controls are present; physical-device compatibility and two-device multiplayer still require testing.

[![Godot Engine](https://img.shields.io/badge/Godot-4.7-blue.svg)](https://godotengine.org/)
[![Platform](https://img.shields.io/badge/Platform-Android%20%7C%20Desktop-green.svg)]()

**Crown Rush: Arena Showdown** is an existing 2D top-down mobile arcade vehicle-combat project developed in Godot 4.7 with GDScript for **ITSD 85 – Mobile Game Development with Level Progression and Offline/Online Multiplayer**. See the audit table below for what has and has not been verified.

---

## 🎮 Key Features

1. **Top-Down Arcade Vehicular Physics:** Decomposed forward/lateral velocity kinematics with responsive steering, reverse, acceleration, and tactile drift grip.
2. **Crown Collection & Dynamic Bounty Scaling:** Collect scattered crowns to increase your score; car chassis visually expands up to 1.45x as bounty accumulates.
3. **Combat & Tactical Power-Ups:** Roof-mounted cannon weapon with projectile ballistics, vehicle health, destruction explosions, and mystery boxes granting **Nitro Boost**, **Shield Bubble**, and **Rapid Fire**.
4. **5 Distinct Campaign Levels:** Sequentially unlocked campaign missions, each requiring both a crown target and a target number of rival cars destroyed. Rivals pursue the player from farther away as campaign difficulty rises.
5. **Endless Survival Mode:** A separate arena run with no campaign goal or countdown. Survive increasingly aggressive AI waves that pursue the player, and build separate Endless crown and car-destruction records.
6. **Independent Score Persistence:** `user://save.cfg` stores campaign unlocks/stars/scores separately from Endless best crowns, best player-attributed car destroys, and audio settings.
7. **Local Wi-Fi Multiplayer:** Real-time 2-4 player battles using Godot's High-Level Multiplayer API (`ENetMultiplayerPeer`), with host IP display, manual host start, per-player scoreboards, and host-relayed shots and damage.
8. **Mobile-First UX:** Tailored for Android landscape with a 220x220 virtual joystick, 112x112 FIRE/BOOST touch targets, a 56x56 PAUSE control, and keyboard fallback for PC testing.
9. **Self-Contained Audio Engine:** Fully procedural 16-bit PCM waveform audio synthesis for all sound effects and background music with zero external dependencies.
10. **Result Outcome Audio:** A victory or defeat sound plays as the match summary appears; draws do not trigger either outcome cue.
11. **Car-Only Application Icon:** A centered 512x512 transparent PNG generated from the default player-car SVG without distortion.
12. **Smooth Vehicle Rendering:** 2D physics interpolation keeps moving cars and their attached name labels visually aligned.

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

Choose **ENDLESS MODE** directly from the main menu to start a standalone survival run. There is no campaign objective or countdown. Collect crowns, destroy rival cars, survive as long as possible, and face an additional AI rival every 45 seconds until the four-rival cap. The run ends when the player vehicle is destroyed. The game tracks current-run crowns and player-attributed car destroys, and independently saves the best crown total and best car-destroy total.

The Endless HUD shows current car destroys and both best records; the results screen reports crowns and cars destroyed this run alongside the separate best crown and car totals. Records are saved immediately under `endless.high_score` and `endless.high_cars_destroyed`. Endless runs do not change campaign stars, level unlocks, or campaign high scores. **RUN AGAIN** restarts Endless; returning to the main menu leaves campaign progress unchanged.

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
├── assets/                     # SVG artwork and UI icons (confirm creator/license records)
└── docs/                       # GDD, Credits, changelog, report, and playtest templates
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

## ITSD 85 Audit Status

This status reflects repository inspection, not a completed device test. Details and remaining verification are in [`docs/REQUIREMENTS_CHECKLIST.md`](docs/REQUIREMENTS_CHECKLIST.md).

| ID | Requirement | Status |
|:---:|:---|:---|
| R1 | Five or more progressive levels | PARTIAL — five distinct level scenes exist; gameplay not run. |
| R2 | Clear goal per level | PARTIAL — each campaign level has crown and car-destruction targets; runtime not verified. |
| R3 | Win/loss and result actions | PARTIAL — logic and result UI exist; runtime not verified. |
| R4 | Sequential unlock protection | PARTIAL — central save state and scene-entry guards; runtime not verified. |
| R5 | Persistent local save | PARTIAL — ConfigFile implementation exists; close/reopen not tested. |
| R6 | Offline play | PARTIAL — offline path does not initialize networking; airplane mode not tested. |
| R7 | Real online multiplayer | NOT VERIFIED — ENet implementation exists; two-device match not tested. |
| R8 | Mode and network errors | PARTIAL — lobby and join timeout exist; error cases not run. |
| R9 | Mobile compatibility | PARTIAL — Android export preset and touch UI exist; device not tested. |
| R10 | Basic polish | PARTIAL — core menus, pause, settings, and audio exist; device UX not tested. |

## How to Build

Open this folder in Godot 4.7 and use **Project → Export** with the Android preset in `export_presets.cfg`. Android export templates and SDK/Java setup must be installed in the editor. The preset writes to `build/CrownRush.apk`; the APK is ignored by Git. The current `1.4.2` / code `9` APK is exported as a debug build with Godot 4.7.2; its signature is verified. A release export still requires a configured release keystore.

## Installation

`build/CrownRush.apk` and its signature sidecar are freshly generated for version `1.4.2` / code `9`. APK signature verification passed; installation and gameplay on a physical phone have not been tested. Complete the phone checklist before claiming device compatibility.

## Playtest Results

No playtest results are present. Use the blank templates under [`docs/playtest/`](docs/playtest/) and record real observations only after sessions take place. See [`docs/playtest/action_plan.md`](docs/playtest/action_plan.md).

## Screenshots

No verified gameplay screenshots are currently included.

## Paper

The repository contains a [project and technical report](docs/Crown_Rush_Project_Report.pdf) and a [research paper outline](docs/playtest/ResearchPaperOutline.md). Neither is a completed IEEE-style evaluation paper with real playtest results, 12 cited sources, and analyzed 15-item feedback.

## Documentation

- [Game Design Document](docs/GDD.md)
- [Credits and Attributions](docs/CREDITS.md)
- [Project Structure](docs/PROJECT_STRUCTURE.md)
- [Requirements Checklist](docs/REQUIREMENTS_CHECKLIST.md)
