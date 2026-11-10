# ITSD 85 Requirements Checklist

Statuses below distinguish source inspection from runtime, device, and multiplayer verification. A feature described in source is not marked as device-tested without that test.

## Existing Feature Inventory

| Existing component | Current implementation | Status | Preserve? | Required action |
|---|---|---|---|---|
| Title and menu flow | Title, campaign, endless, Wi-Fi, settings, credits screens under `scenes/ui/` | Present; runtime not verified | Yes | Keep existing visual identity; exercise navigation. |
| Campaign gameplay | `LevelManager`, player vehicle, AI, crown and car-destruction objectives, hazards and power-ups | Present across five level scenes; runtime not verified | Yes | Run each arena and verify both objectives, AI pursuit, and difficulty scaling. |
| Level progression | Five configured crown/car goals, sequential unlock, stars and high scores in `GameState` | Present; guards strengthened during this audit | Yes | Play unlock, retry, replay, and direct-open cases. |
| Local save | `ConfigFile` at `user://save.cfg` stores progression and preferences | Present in source; persistence not run | Yes | Verify after app restart and malformed-save fallback. |
| Offline mode | Campaign enters local gameplay and uses AI without calling `Net` | Present in inspected path | Yes | Test with device in airplane mode. |
| Online mode | `Net` ENet lobby and host-authoritative `OnlineArena` synchronization | Present in source; two-device behavior not verified | Yes | Run the two-device match and disconnect cases. |
| Touch controls | Virtual joystick plus touch fire, boost and pause controls | Present in source; handset fit not verified | Yes | Test multi-touch and safe-screen layouts on phones. |
| Audio and effects | Procedural audio manager, reusable effects and pooling | Present in source; runtime not verified | Yes | Check toggles, scene transitions and performance. |
| Android export | Landscape Android export preset and network permissions | Debug APK exported and signature verified; install/runtime not verified | Yes | Configure release signing, then install and run on a physical device. |

| Requirement | Status | Implementation location | Verification method | Remaining issues |
|---|---|---|---|---|
| R1 — Five playable, progressive levels | PARTIAL | `autoload/GameState.gd`; `scenes/levels/Level01.tscn` through `Level05.tscn` | Inspected five distinct scene configurations, goals, timers, enemy counts, and hazards. | Play all five to verify launch, balance, and completion. |
| R2 — Clear goal per level | PARTIAL | `autoload/GameState.gd`; `scripts/LevelSelect.gd`; `scripts/HUD.gd` | Confirmed crown and player-attributed car-destruction goals are shown in level details and gameplay HUD. | Verify both counters and the combined win rule in a running build on each level. |
| R3 — Win/loss, result, Retry/Next/Menu | PARTIAL | `scripts/LevelManager.gd`; `scripts/ResultManager.gd`; `scenes/ui/Result.tscn` | Inspected both campaign objectives, timer, player destruction, result state, and guarded navigation. | Exercise both-goal win, one-goal timeout, destruction, retry, and menu transitions at runtime. |
| R4 — Sequential unlock and locked-scene protection | PARTIAL | `autoload/GameState.gd`; `scripts/LevelSelect.gd`; `scripts/LevelManager.gd`; `scripts/ResultManager.gd` | Inspected centralized unlock progression; added guards against direct locked-level access and invalid Next navigation. | Run level unlock chain and direct-open attempts in Godot. |
| R5 — Persistent local progress | PARTIAL | `autoload/GameState.gd` (`user://save.cfg`) | Inspected ConfigFile save/load, defaults, and clamping. | Close/reopen an app after a win; test malformed save data on device. |
| R6 — Offline play | PARTIAL | `scripts/MainMenu.gd`; `scripts/LevelManager.gd`; `autoload/GameState.gd` | Offline campaign has no network initialization dependency in the inspected path. | Test campaign and persistence in airplane mode. |
| R7 — Real two-device online multiplayer | NOT VERIFIED | `autoload/Net.gd`; `scripts/Lobby.gd`; `scripts/OnlineArena.gd` | Inspected ENet host/join, state RPCs, host-authoritative scoring, and match result flow. | Requires two devices on the same Wi-Fi; verify join, synchronization, result consistency, and disconnect behavior. |
| R8 — Mode selection and network errors | PARTIAL | `scenes/ui/ModeSelect.tscn`; `scripts/ModeSelect.gd`; `scenes/ui/Lobby.tscn`; `scripts/Lobby.gd`; `autoload/Net.gd` | Inspected host/join controls, IP entry, 12-second join timeout, and failure/disconnect status. | Exercise unreachable host, timeout, no Wi-Fi, and disconnect. Main menu currently has direct campaign and online entries; verify that labels clearly communicate the two choices. |
| R9 — Mobile compatibility | PARTIAL | `project.godot`; `export_presets.cfg`; `scenes/ui/HUD.tscn`; `scripts/VirtualJoystick.gd` | Inspected Android landscape preset, 1280×720 viewport, canvas-items expansion, Internet/network permissions, and touch controls. | Install and inspect on physical Android devices and small-screen layouts. |
| R10 — Basic polish | PARTIAL | `scenes/ui/`; `scripts/PauseMenu.gd`; `scripts/Settings.gd`; `autoload/AudioManager.gd` | Inspected title/menu, HUD, pause, settings, result and credits scenes. | Check back navigation, sound preference behavior, text fit, touch targets, and audio continuity at runtime. |

## Test record

- Source and resource structure inspected. `python tools/verify_project.py` passed scene/resource reference checks; changed scripts passed editor diagnostics; Godot 4.7.2 headless project import and a 60-frame boot smoke test completed on 2026-11-10. The smoke test reported two ObjectDB instances leaked at shutdown; it is not a gameplay playtest.
- Exported `build/CrownRush.apk` as a debug build for version 1.4.2 / code 9; APK Signature Scheme v2/v3 and package metadata verification passed. Release signing, physical-device installation and audio playback, airplane-mode, and device multiplayer tests remain outstanding.
- `adb devices` reported no connected Android devices during this update.
- `build/CrownRush.apk` was regenerated on 2026-11-10 with the latest source and is debug-signed. It has not been installed or played on a physical device.
- `docs/Crown_Rush_Project_Report.pdf` records earlier engine/export details. Those report entries were not independently rerun and do not establish current APK contents, real-phone installation, or gameplay.
- No playtest participants or response data were available. See `docs/playtest/` for blank templates and the remaining action plan.
