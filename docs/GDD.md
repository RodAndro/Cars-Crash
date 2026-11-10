# Game Design Document (GDD)
# Crown Rush: Arena Showdown

**Course:** ITSD 85 – Mobile Game Development with Level Progression and Offline/Online Multiplayer  
**Engine:** Godot Engine 4.7 (Compatibility Renderer)  
**Platform:** Android (Landscape: 1280 × 720, Canvas Items Expand)  
**Genre:** 2D Top-Down Arcade Vehicular Combat & Crown Survival  
**Target players:** Casual arcade players who enjoy short vehicle-combat and collection matches. Intended controls support touch play, with keyboard input for development checks.

---

## 1. Executive Summary

**Crown Rush: Arena Showdown** is a fast-paced, cartoon-style 2D top-down mobile arcade vehicle combat game. Players navigate nimble combat vehicles inside enclosed competitive battle arenas. The primary objective is to collect golden crowns scattered across the arena, eliminate rival combatants with roof-mounted cannon fire, hijack dropped bounties, pick up tactical mystery boxes, and dominate the arena leaderboard.

The game is engineered for zero-friction mobile demonstration, featuring three separate game modes:
1. **Offline Mode:** Single-player 5-level campaign featuring computer-controlled AI rivals, progressive difficulty, sequential level unlocking, local persistent progress saving, and two objectives per level: collect crowns and destroy a configured number of rival cars. The inspected campaign path does not initialize networking; airplane-mode testing remains outstanding.
2. **Endless Mode:** Standalone survival run with no campaign objective or time limit. Crown count is the run score; additional AI rivals arrive over time. The run ends when the player's vehicle is destroyed.
3. **Local Wi-Fi Mode:** Synchronized real-time 2-4 player multiplayer using Godot's High-Level Multiplayer API (`ENetMultiplayerPeer`) over a shared Wi-Fi network with host IP display, guest IP entry, and host-controlled match start.

---

## 2. Core Game Loop & Mechanics

```
    [ Spawn into Arena ]
            |
            v
   [ Maneuver & Drift ] <------------+
            |                         |
   +--------+--------+                |
   |                 |                |
   v                 v                |
[Collect Crowns]  [Engage Combat]     |
   |                 |                |
   v                 v                |
[Grow Visual Size] [Destroy Rivals]   |
   |                 |                |
   +--------+--------+                |
            |                         |
            v                         |
   [Power-Up Collection]              |
   (Nitro / Shield / Rapid Fire)      |
            |                         |
            +-------------------------+
            |
            v
  [Check Win/Lose Condition]
  - Win: Crown goal AND car-destruction goal completed before timer expires
  - Lose: Timer hits 0 OR Vehicle HP drops to 0
```

### A. Vehicle Movement & Physics
- **Chassis Handling:** Arcade top-down kinematics implemented via `CharacterBody2D` with decomposed forward and lateral velocity vectors.
- **Acceleration & Deceleration:** Responsive forward acceleration (750 px/s²) and braking/reverse (190 px/s² max).
- **Steering:** Angular velocity scaling with vehicle forward speed (3.6 rad/s), preventing unrealistic pivot turning when stationary. Natural reverse steering flip.
- **Arcade Drift Grip:** Lateral drift coefficient (0.88) provides satisfying slip-and-grip arcade vehicular sensation when turning at high speeds.
- **Controls Support:**
  - Mobile Touch: Enlarged 220x220 virtual joystick (left thumb) + 112x112 FIRE and BOOST buttons and a 56x56 PAUSE control (right thumb/top bar), sized in the 1280x720 game viewport.
  - Desktop Testing: Keyboard `WASD` / Arrow keys, `Space` (Fire), `Shift` (Boost), `Esc` (Pause).

### B. Crown Collection & Bounty Scaling
- **Crown Spawning:** Spawns randomly within arena boundaries, maintaining a minimum crown density.
- **Immediate Scoring:** Crowns are collected upon vehicle contact. HUD counter and bounty value update instantaneously.
- **Dynamic Bounty Visual Scaling:** As cars collect crowns, their chassis smoothly scales from `1.0x` up to `1.45x` (`scale = clamp(1.0 + crowns * 0.035, 1.0, 1.45)`). This visual feedback highlights dominant leaders without compromising balance.
- **Destruction Drops:** When a vehicle is destroyed, all collected crowns plus a base scatter drop are ejected around the wreck with outward deceleration vectors for rivals to steal.

### C. Combat System
- **Vehicle Health:** Vehicles possess 100 HP. Current health is displayed on vehicle HUD and overhead indicators.
- **Roof Cannon Weapon:** Rapid projectile cannon with 0.42s base cooldown.
- **Projectiles:** High-velocity energy bolts (850 px/s) dealing 25 damage per hit. Projectiles ignore the firing vehicle and despawn on wall or obstacle collision.
- **Destruction & Respawning:** Vehicle destruction triggers an arcade blast wave, sound effect, and crown scatter. In campaign mode, AI rivals respawn after 3.2 seconds at designated spawn anchors.

### D. Mystery Boxes & Temporary Power-Ups
Mystery boxes float in strategic arena corridors. Picking up a box grants one of three randomized 8-second power-ups:
1. **Nitro Boost:** +55% top speed, +80% acceleration, trailing booster flames.
2. **Shield Bubble:** Hexagonal forcefield absorbing all incoming projectile and hazard damage.
3. **Rapid Fire:** Reduces cannon cooldown by 60% (2.5x fire rate).

Active power-ups display a dedicated HUD badge and real-time depletion countdown bar.

Match summaries play the victory or defeat SFX after the result screen has been populated and displayed. Draws do not play either outcome cue.

### E. Enemy Targeting & Difficulty
- **Player Pursuit:** When the player is alive and within engagement range, AI rivals consistently target the player instead of randomly switching back to a nearby crown every physics frame.
- **Campaign Scaling:** Each campaign level sets AI aggression from its level index. Higher aggression expands the distance at which rivals commit to pursuing and attacking the player, up to the configured detection radius.
- **Endless Scaling:** New rivals receive aggression and speed based on elapsed run time; later waves pursue from farther away and move faster.
- **Other Priorities:** Outside player engagement range, rivals continue to hunt crowns or wander. They do not target a destroyed player vehicle.

---

## 3. Five Campaign Levels Progression

| Level | Name | Crown Goal | Cars to Destroy | Time Limit | AI Rivals | Difficulty | Environment & Hazard Feature |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|:---|
| **1** | **Training Arena** | 5 | 1 | 90s | 1 | Easy | Open asphalt course with soft perimeter cushions and novice AI. |
| **2** | **Desert Clash** | 7 | 1 | 85s | 2 | Easy | Sandy dunes with 4 large rock obstacles restricting movement. |
| **3** | **Neon Streets** | 8 | 2 | 80s | 3 | Medium | Cyberpunk street grid with an oscillating continuous laser beam hazard. |
| **4** | **Junkyard Battle** | 10 | 2 | 75s | 3 | Hard | Narrow arena bounds packed with scrap barricades and hyper-aggressive AI. |
| **5** | **Champion Arena** | 12 | 3 | 70s | 4 | Very Hard | Grand competitive showdown with 4 elite cars and a center rotating laser hazard. |

### Win / Lose Conditions & Star System
- **Win Condition:** Collect the required crowns AND destroy the required number of AI cars before time expires. Only cars destroyed by the player count toward the destruction objective.
- **Lose Condition:** Vehicle HP reaches 0 OR timer expires before both campaign objectives are complete.
- **3-Star Rating Formula:**
  - ★★★ (3 Stars): Cleared with $\ge$ 50% time remaining.
  - ★★☆ (2 Stars): Cleared with $\ge$ 25% time remaining.
  - ★☆☆ (1 Star): Cleared before time runs out.

### Endless Survival Mode
- **Entry:** Dedicated main-menu button launches `EndlessArena.tscn`; it does not pass through campaign level selection.
- **Objective:** Collect crowns, destroy AI cars, and survive indefinitely. There is no campaign goal and no countdown. The HUD tracks player-attributed car destroys alongside current crowns.
- **Difficulty:** Starts with one AI rival. An additional rival spawns every 45 seconds up to four active rivals, with aggression and speed increasing over time. Aggression increases the distance from which rivals consistently pursue the player.
- **End condition:** The run ends when the player's vehicle is destroyed. Results show crowns and cars destroyed this run, survival time, and the best crown and car-destroy totals; replay starts another Endless run.
- **Score isolation:** The independent Endless records are stored at `endless.high_score` and `endless.high_cars_destroyed` in `user://save.cfg` and updated only by Endless play. They do not change campaign high scores, stars, unlocks, or results.

---

## 4. Save System & Local Persistence

- **Path:** `user://save.cfg` utilizing Godot's robust `ConfigFile` API.
- **Sequential Unlocking:** Clearing Level $N$ unlocks Level $N+1$. Locked levels remain strictly disabled with visual lock icons.
- **Preserved State:**
  - Highest unlocked level (`unlocked_level` $\in [1, 5]$).
  - Star ratings per level (`level_stars[1..5]`).
  - High scores per level (`level_high_scores[1..5]`).
  - Endless best score (`endless.high_score`), independent from campaign progress.
  - Audio settings (Music toggle/volume, SFX toggle/volume).
  - Touch control opacity.
- **Persistence intent:** Progress is written to `user://save.cfg` through `ConfigFile`. Persistence across application restarts and force closure still requires device verification. Endless scores and online multiplayer matches are isolated from campaign progression in the inspected implementation.

---

## 5. Online Wi-Fi Multiplayer Architecture

- **Protocol:** Godot High-Level Multiplayer API with `ENetMultiplayerPeer`.
- **Topology:** Peer-to-Peer Listen Server (Host on port 7777) with 1-3 guests, for 2-4 total players.
- **IP Discovery:** System queries non-loopback IPv4 addresses using `IP.get_local_addresses()` and displays them on the host UI.
- **Match Rules:** 90-second synchronized timer, 2-4 players, host-authoritative crown generation, validated collection, host-relayed projectiles, host-authoritative damage, per-player scores, and final standings. The host starts the match after at least one guest joins.
- **Fault Tolerance:**
  - Connection failed dialog: *"Unable to connect. Check that both devices are connected to the same Wi-Fi network and verify the host IP address."*
  - Disconnect handling: roster and scores update when a guest leaves. If the host leaves or fewer than two players remain, peers are disconnected and returned to the lobby.

## 6. Goals, Outcomes, and Input

- **Campaign goal:** Collect the configured number of crowns and destroy the configured number of rival cars before the level timer expires.
- **Campaign loss:** The vehicle is destroyed or the timer expires before both goals are reached.
- **Online goal:** Collect crowns and survive; the host calculates the winner from remaining players and final crown scores.
- **Endless goal:** Collect crowns and destroy rival cars for independent best totals; only player-attributed destroys count. Vehicle destruction ends the run.
- **Touch input:** Left virtual joystick steers, accelerates, and reverses. FIRE and BOOST are right-side touch buttons; PAUSE is in the HUD.
- **Desktop development input:** WASD/arrows, Space, Shift, Escape.

## 7. Offline and Online Modes

The campaign uses local AI and local save data; its inspected entry path does not initialize ENet. Online mode is a same-Wi-Fi host-and-join match. The host displays available local IP addresses, guests enter an address, and both enter the online arena after the host starts. Actual airplane-mode and two-device behavior remain unverified.

## 8. Screens

Title Screen, Main Menu, Mode Select, Level Select, Wi-Fi Lobby, campaign/endless/online gameplay HUD, Pause Menu, Result, Settings, and Credits. Scene files are under `scenes/ui/` and `scenes/levels/`.

## 9. Art, Sound, and Asset Licenses

The project contains SVG art and procedural audio implementation. The repository does not provide source URLs, per-asset creators, or license records. See `CREDITS.md`; confirm provenance and license terms with the creators before submission rather than assuming a license.

## 10. Risks and Fallback Plans

| Risk | Fallback |
|---|---|
| Android SDK/export templates or device are unavailable | Demonstrate in Godot desktop and document the missing device/export verification; do not report mobile tests as passed. |
| Wi-Fi client isolation or local firewall prevents ENet discovery/reachability | Verify both devices share a reachable LAN, allow the game through local network controls, and demonstrate offline campaign if the router blocks peer traffic. |
| Network is unstable during a match | Exercise the lobby timeout and disconnect return path; record the observed behavior and keep offline campaign available. |
| Save file is missing or malformed | Confirm first-run defaults and safe load fallback before claiming progress persistence. |
| Asset ownership/license cannot be confirmed | Identify the source and permission, replace only the unverified asset if required, and update credits. |
