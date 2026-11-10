# Changelog

## 1.4.2 - 2026-11-10

### Added
- Play the victory or defeat SFX when the match summary appears; draws remain neutral.
- Centralized result outcome audio on the summary screen to avoid playing the cue before the summary transition.

### Verification
- Result-screen audio code passed editor diagnostics and Godot 4.7.2 headless import. The version 1.4.2/code 9 debug APK and project report were regenerated; APK v2/v3 signature, package metadata, PDF content, and project resource-reference checks passed. Physical-device playback remains untested.

## 1.4.1 - 2026-11-10

### Changed
- Made campaign and Endless rivals consistently target the player within an aggression-scaled engagement radius.
- Scaled campaign pursuit distance with current level difficulty and Endless pursuit distance with elapsed-run aggression.

### Verification
- Updated AI pursuit code passes editor diagnostics and Godot 4.7.2 headless import. Exported `build/CrownRush.apk` as a debug-signed APK (version code 8); signature verification and package metadata checks passed. Runtime/device pursuit testing remains pending.

## 1.4.0 - 2026-11-10

### Added
- Added a car-destruction objective to every campaign level; campaign completion now requires both the crown and player-attributed car goals.
- Added Endless car-destruction tracking, independent best-crowns and best-cars records, persistent storage, and run/result summaries.

### Fixed
- Restored player HUD signal wiring during setup so health and crown counters update normally.
- Kept offline player input and vehicle physics active regardless of multiplayer authority state when switching modes.

### Verification
- Godot 4.7.2 headless project import, editor diagnostics, and project resource-reference verification passed.
- A 60-frame headless boot smoke test completed; Godot reported two ObjectDB instances leaked at shutdown.
- Exported a debug-signed Android APK at `build/CrownRush.apk` (version code 7); APK Signature Scheme v2/v3 verification passed. Release signing and physical-device playtesting remain pending.

## 1.3.1 - 2026-11-10

### Changed
- Updated the title-screen creator credit to "Created by Rod Andro Cutillar."
- Enabled 2D physics interpolation and changed vehicle name labels to follow their car without an independent top-level transform.
- Updated the Android package to version 1.3.1 (version code 6).

## 1.3.0 - 2026-11-10

### Changed
- Expanded local Wi-Fi multiplayer from two to 2-4 total players with host-controlled start.
- Added per-peer vehicle authority, host-relayed vehicle state and projectiles, host-authoritative damage, live lobby counts, and multi-player score standings.
- Kept Endless Mode's crown icon grouped and centered with its button label.
- Updated the Wi-Fi lobby and mode selector copy for 2-4 players and host-controlled start.
- Updated the Android package to version 1.3.0 (version code 5).

## 1.2.1 - 2026-11-10

### Added
- Added a crown icon to the Endless Mode main-menu button.
- Generated a centered 512x512 transparent PNG application icon from `assets/art/player_car.svg`, preserving the car's aspect ratio and spacing.
- Applied the car PNG to the project icon and Android main/adaptive launcher icon resources.

### Changed
- Updated the Android package to version 1.2.1 (version code 4).

## 1.2.0 - 2026-11-10

### Added
- Added a standalone Endless Mode button above Campaign Battle on the main menu.
- Added timer-free Endless survival in its own arena scene. AI pressure increases with additional rivals every 45 seconds, up to four active rivals; the run ends when the player vehicle is destroyed.
- Added an Endless-only best score, saved immediately under `endless.high_score` and displayed in the Endless HUD and results screen.
- Added Endless replay routing without entering campaign level selection.

### Changed
- Enlarged the virtual joystick to 220x220 logical pixels, FIRE and BOOST touch areas to 112x112, and PAUSE to 56x56 in the 1280x720 game viewport.
- Kept Endless scores isolated from campaign level scores, stars, unlocks, and campaign result handling.
- Updated the Android package version to 1.2.0 (version code 3).