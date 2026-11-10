# Real Device Phone Testing Checklist
## Crown Rush: Arena Showdown – Android QA Checklist

**Tester Name:** ________________________  
**Device Make & Model:** _________________  
**Android OS Version:** __________________  
**Display Size & Aspect Ratio:** _________  
**Date Tested:** _________________________  

---

### Section 1: Installation & Launch
- [ ] APK installs successfully without parse errors or missing permission alerts.
- [ ] Game boots into Landscape orientation automatically.
- [ ] Boot splash displays cleanly without letterboxing distortion.
- [ ] Title Screen music starts smoothly without audio pops or clipping.
- [ ] Tap to Play button responds instantaneously.

---

### Section 2: UI & Multi-Resolution Display
- [ ] HUD elements (Health Bar, Crown Count, Cars Destroyed, Timer, Pause) remain fully within safe screen boundaries.
- [ ] Notch / Camera Cutout does not obscure buttons or critical gameplay info.
- [ ] Text labels remain crisp and readable across different screen densities.
- [ ] Level Select scroll container scrolls smoothly without touch conflict.
- [ ] Back buttons on all menus return correctly to the previous screen.

---

### Section 3: Touch Controls & Responsiveness
- [ ] Virtual analog stick tracks thumb movements accurately without sticking.
- [ ] Virtual stick deadzone prevents unintended drifting when thumb is at rest.
- [ ] Multi-touch support: Player can steer with left thumb while simultaneously pressing Fire or Boost with right thumb.
- [ ] Touch control opacity setting in Settings adjusts visibility properly.
- [ ] Touch buttons provide immediate visual and audio feedback.

---

### Section 4: Gameplay & Performance
- [ ] Game maintains stable 60 FPS during heavy combat with multiple AI vehicles.
- [ ] Crowns collect reliably upon contact.
- [ ] Campaign crown and car-destruction counters both advance; a level completes only when both goals are met.
- [ ] Only cars destroyed by the player count toward campaign/Endless destruction totals.
- [ ] Endless HUD and results show current cars destroyed and separate best crowns/best cars records.
- [ ] Endless best crown and car records persist after closing and reopening the app.
- [ ] Returning to the main menu and starting another offline mode leaves player movement responsive.
- [ ] Vehicle scales up visibly as crown count increases.
- [ ] Enemy vehicles drop collected crowns upon destruction.
- [ ] Campaign rivals pursue the player at every level and their pursuit distance increases with level difficulty.
- [ ] Endless rivals pursue the player, with later waves engaging from farther away.
- [ ] Mystery boxes grant Nitro, Shield, and Rapid Fire as expected.
- [ ] Moving laser hazard in Level 3 and rotating laser in Level 5 deal accurate contact damage.
- [ ] 3-star calculation awards stars accurately based on remaining time.

---

### Section 5: Persistence & Save Resilience
- [ ] Clearing Level 1 unlocks Level 2 immediately.
- [ ] Locked levels remain disabled with visible lock icons.
- [ ] Best stars and high scores display on level cards.
- [ ] Sound settings (Music/SFX toggle and sliders) persist after force-closing the app (`Swipe away` in Android Recents).
- [ ] Reopening the app confirms unlocked level state is preserved from `user://save.cfg`.

---

### Section 6: Local Wi-Fi Multiplayer (2-4 Devices)
- [ ] Host displays its local IPv4 address and supports 1-3 guests on the same Wi-Fi.
- [ ] Each guest enters the host IP and joins the lobby.
- [ ] Host sees the live player count and starts the match only when ready.
- [ ] All 2-4 cars spawn at distinct positions and only their owner controls each car.
- [ ] Every player's movement and crown score synchronize on all devices.
- [ ] Firing from each device shows the projectile on every peer; only the host applies hit damage and broadcasts health/elimination.
- [ ] Final standings list every connected player.
- [ ] Disconnect test: a guest leaving updates remaining players; fewer than two players ends the session cleanly.
