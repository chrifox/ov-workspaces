+++
id     = "SPEC-010"
title  = "FB-019 spec: parry readability"
status = "accepted"
+++
Covers FB-019 (Combat and camera). Testers must be able to read and time a parry. Agreed with the author, all three are required: (1) a clear enemy telegraph, a distinct wind-up pose or animation plus a visual cue before a parryable attack; (2) parry window feedback, a visible cue for when to press parry and clear success and fail feedback; (3) better models and animations so attacks read clearly, replacing or reworking the placeholders that make parrying hard to read now.


## RMB parry input
- RMB is already hold-to-block and the parry window (0.2s) opens when the block starts; parry triggers on press, never on release.
- Buffer RMB for 0.12s during late attack or dodge recovery.
- Ignore buffered input during whiff recovery (0.3s to 0.42s, the 18 to 25 frame range at 60fps) so panic-clicking does not chain whiffs. All timings are seconds in CombatTuning, not frames.
- RMB while target locked must not affect the flick accumulator; it already does not.
- Cursor stays locked (CursorLockMode.Locked) so RMB never opens an OS context menu or loses focus.

## Feedback
pass: approved
