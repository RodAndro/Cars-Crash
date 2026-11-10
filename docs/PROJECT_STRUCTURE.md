# Project Structure

This is a Godot 4.7 project. Its existing layout follows Godot's `res://` resource paths; production resources remain at their current paths to avoid breaking scene and script references.

| Path | Responsibility |
|---|---|
| `project.godot` | Startup scene, autoload registrations, display/input/render settings. |
| `autoload/` | Persistent game state and settings, ENet session management, procedural audio. |
| `scenes/ui/` | Title, menus, lobby, HUD, pause, results, settings, credits. |
| `scenes/levels/` | Five campaign arenas, endless arena, online arena, and shared arena scene. |
| `scenes/actors/` | Player and enemy vehicles, projectiles, crowns, mystery boxes. |
| `scenes/effects/` | Reusable explosion and collection effects. |
| `scenes/controls/` | Virtual joystick scene. |
| `scripts/` | Scene controllers, gameplay systems, networking arena behavior, and shared UI logic. |
| `assets/art/` | Vector artwork used by scenes and actors. |
| `assets/icons/` | UI and control icons. |
| `tools/` | Existing project-generation and verification utilities. These are developer tools, not runtime dependencies. |
| `docs/` | Design, credits, change history, structure, audit, and playtest material. |
| `build/` | Local Android build output; the current APK is a debug-signed Godot 4.7.2 export; APK artifacts are ignored by Git. |

## Main flow

`project.godot` starts `scenes/ui/TitleScreen.tscn`. `GameState`, `Net`, and `AudioManager` are autoloads; `SceneTransitions`, `ButtonEffects`, and `EffectPool` are shared autoload helpers. Campaign levels use `scripts/LevelManager.gd` to enforce crown and player-attributed car-destruction goals. Endless uses the same manager for current-run car counts and updates separate best-crown and best-car records through `GameState`; online matches use `scripts/OnlineArena.gd` and `autoload/Net.gd`.

## Reorganization record

No production files were moved or renamed during this audit. The current Godot-native layout is coherent and its scenes contain many direct `res://` references. Required audit documents were added under `docs/` without changing resource paths.
