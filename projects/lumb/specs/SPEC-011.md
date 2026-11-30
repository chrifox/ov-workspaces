+++
id     = "SPEC-011"
title  = "FB-019 spec: Tab target lock"
status = "accepted"
+++
Covers FB-019 (Enemy AI and targeting). The author chose manual lock and dropped auto-lock on aggro. Tab, unlocked: acquire the best target; if none is found, recentre the camera behind the player. Tab, locked: unlock immediately and return to the free-look camera. Horizontal mouse flicks swap between targets while locked. Alt+Tab: suppress the combination while Alt is held, or on losing window focus clear the lock and reset the mouse delta accumulator so returning to the game does not cause a target flick. Cursor: stay locked and hidden (CursorLockMode.Locked) in both states so horizontal deltas stay unbounded for flick detection. Reticle: a screen-space reticle over the target's lock-on socket, pulsing briefly on Tab and on flick swaps. Depends on the perception and aggro ticket for what counts as a valid target.

Note: Tab toggle, TargetSelector and a triangle marker already exist (PlayerTargetLock). This spec adds flick swap, recentre when no target, focus handling and the reticle.

## Feedback
pass: approved
