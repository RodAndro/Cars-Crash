# Playtest Action Plan

No tester responses or device results have been recorded yet. Complete and date each item after performing the test; do not infer results from source inspection.

## Priority 1 — Runtime progression

- [ ] Import and launch the project in Godot 4.7; record errors and the exact engine build.
- [ ] Confirm Level 1 is available and Levels 2–5 are locked on a fresh save.
- [ ] Complete Levels 1 and 2; confirm each next level unlocks.
- [ ] In each campaign level, complete both the crown and player-attributed car-destruction goals; verify that completing only one does not win the level.
- [ ] Observe rival pursuit in Levels 1–5 and confirm higher-difficulty levels engage from farther away.
- [ ] Lose and retry; confirm the next level does not unlock and Retry restarts the same level.
- [ ] Open a locked level scene directly; confirm it returns to Level Select.
- [ ] Re-clear a previous level; confirm Next is available only when the following level is unlocked.
- [ ] Force-close/reopen after a win and verify saved progress.
- [ ] Run Endless, destroy enemy cars, and verify current counts plus independent best crown and car totals on the HUD/results.
- [ ] Observe an Endless run long enough for later waves; verify rivals continue pursuing and engagement distance rises with their aggression.
- [ ] Force-close/reopen and verify both Endless best records persist.

## Priority 2 — Mobile and offline

- [ ] Install the Android export on a physical phone and record model, OS, orientation, and resolution.
- [ ] Check safe edges, text fit, touch targets, simultaneous joystick/fire/boost input, frame pacing, and audio.
- [ ] Test the offline campaign in airplane mode, including persistence after closing and reopening.
- [ ] Return to the main menu from gameplay, start a different offline mode, and verify movement and controls still respond.
- [ ] Complete `PhoneTestingChecklist.md` and attach dated screenshots to `docs/screenshots/` if available.

## Priority 3 — Two-device Wi-Fi match

- [ ] Connect two Android devices to the same Wi-Fi; record router/network conditions.
- [ ] Host on device 1 and join from device 2 using the displayed host IP.
- [ ] Verify both devices load the same match and observe each other's vehicle movement and score.
- [ ] Finish the match and compare results on both devices.
- [ ] Disconnect either device during lobby and during match; record recovery behavior.
- [ ] Try an invalid IP and an unavailable host; confirm the timeout/error message and return path.

## Feedback collection

- [ ] Use `FeedbackForm.md` and `ObservationTemplate.md` with actual participants.
- [ ] Store completed, consented records in the appropriate playtest subfolder.
- [ ] Summarize findings and fixes in `docs/playtest/results/` only after data is collected.
