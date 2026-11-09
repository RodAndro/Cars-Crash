# Game Design Document (GDD)
# Crown Rush: Arena Showdown

**Course:** ITSD 85 – Mobile Game Development with Level Progression and Offline/Online Multiplayer  
**Engine:** Godot Engine 4.7 (Compatibility Renderer)  
**Platform:** Android (Landscape: 1280 × 720, Canvas Items Expand)  
**Genre:** 2D Top-Down Arcade Vehicular Combat & Crown Survival  

---

## 1. Executive Summary

**Crown Rush: Arena Showdown** is a fast-paced, cartoon-style 2D top-down mobile arcade vehicle combat game. Players navigate nimble combat vehicles inside enclosed competitive battle arenas. The primary objective is to collect golden crowns scattered across the arena, eliminate rival combatants with roof-mounted cannon fire, hijack dropped bounties, pick up tactical mystery boxes, and dominate the arena leaderboard.

The game is engineered for zero-friction mobile demonstration, featuring two core game modes:
1. **Offline Mode:** Single-player 5-level campaign featuring computer-controlled AI rivals, progressive difficulty, sequential level unlocking, and local persistent progress saving. Operates 100% offline in Airplane Mode.
2. **Online Mode:** Synchronized real-time 2-player local multiplayer using Godot's High-Level Multiplayer API (`ENetMultiplayerPeer`) over a shared Wi-Fi network with host IP discovery.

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
  - Win: Goal Crowns Collected before Timer Expires
  - Lose: Timer hits 0 OR Vehicle HP drops to 0
```

### A. Vehicle Movement & Physics
- **Chassis Handling:** Arcade top-down kinematics implemented via `CharacterBody2D` with decomposed forward and lateral velocity vectors.
- **Acceleration & Deceleration:** Responsive forward acceleration (750 px/s²) and braking/reverse (190 px/s² max).
- **Steering:** Angular velocity scaling with vehicle forward speed (3.6 rad/s), preventing unrealistic pivot turning when stationary. Natural reverse steering flip.
- **Arcade Drift Grip:** Lateral drift coefficient (0.88) provides satisfying slip-and-grip arcade vehicular sensation when turning at high speeds.
- **Controls Support:**
  - Mobile Touch: On-screen virtual analog joystick (left thumb) + dedicated FIRE and BOOST buttons (right thumb).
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

---

## 3. Five Campaign Levels Progression

| Level | Name | Crown Goal | Time Limit | AI Rivals | Difficulty | Environment & Hazard Feature |
|:---:|:---|:---:|:---:|:---:|:---:|:---|
| **1** | **Training Arena** | 5 | 90s | 1 | Easy | Open asphalt course with soft perimeter cushions and novice AI. |
| **2** | **Desert Clash** | 7 | 85s | 2 | Easy | Sandy dunes with 4 large rock obstacles restricting movement. |
| **3** | **Neon Streets** | 8 | 80s | 3 | Medium | Cyberpunk street grid with an oscillating continuous laser beam hazard. |
| **4** | **Junkyard Battle** | 10 | 75s | 3 | Hard | Narrow arena bounds packed with scrap barricades and hyper-aggressive AI. |
| **5** | **Champion Arena** | 12 | 70s | 4 | Very Hard | Grand competitive showdown with 4 elite cars and a center rotating laser hazard. |

### Win / Lose Conditions & Star System
- **Win Condition:** Accumulate required crown goal before timer reaches zero.
- **Lose Condition:** Vehicle HP reaches 0 OR timer expires before meeting crown goal.
- **3-Star Rating Formula:**
  - ★★★ (3 Stars): Cleared with $\ge$ 50% time remaining.
  - ★★☆ (2 Stars): Cleared with $\ge$ 25% time remaining.
  - ★☆☆ (1 Star): Cleared before time runs out.

---

## 4. Save System & Local Persistence

- **Path:** `user://save.cfg` utilizing Godot's robust `ConfigFile` API.
- **Sequential Unlocking:** Clearing Level $N$ unlocks Level $N+1$. Locked levels remain strictly disabled with visual lock icons.
- **Preserved State:**
  - Highest unlocked level (`unlocked_level` $\in [1, 5]$).
  - Star ratings per level (`level_stars[1..5]`).
  - High scores per level (`level_high_scores[1..5]`).
  - Audio settings (Music toggle/volume, SFX toggle/volume).
  - Touch control opacity.
- **Persistence Guarantee:** Saved data survives scene transitions, application restart, and force closure. Online multiplayer matches are isolated and never modify campaign progression.

---

## 5. Online Wi-Fi Multiplayer Architecture

- **Protocol:** Godot High-Level Multiplayer API with `ENetMultiplayerPeer`.
- **Topology:** Peer-to-Peer Listen Server (Host on port 7777).
- **IP Discovery:** System queries non-loopback IPv4 addresses using `IP.get_local_addresses()` and displays them on the host UI.
- **Match Rules:** 90-second synchronized timer, 2 players, host-authoritative scoring and crown generation.
- **Fault Tolerance:**
  - Connection failed dialog: *"Unable to connect. Check that both devices are connected to the same Wi-Fi network and verify the host IP address."*
  - Disconnect handling: *"The other player has disconnected."* Cleans up peer state and returns safely to menu without hanging or crashing.
