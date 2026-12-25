# Settings sliders

Every slider (brightness, volumes) is `MenuKit.Slider`, built on `SliderInput`, a `Slider` subclass.

- Range 0..1, continuous, applied live through `onValueChanged`. Brightness writes `Brightness.Level` (saved to PlayerPrefs) on every change; the calibration Confirm only sets `Calibrated`.
- Pointer: the row, track and handle are raycast targets. Click or drag anywhere on the row sets the value.
- Keyboard and gamepad: left/right move by 0.01. Holding for 0.6 s steps by 0.02, for 1.5 s by 0.04. A pause over 0.4 s resets the hold.
- Brightness mapping: `Brightness.Exposure` and `Lift` are continuous piecewise lerps around `DefaultLevel` 0.5.
- Before T-913 the pointer never hit the slider (no raycast target) and keys moved 10 percent.
- Tests: `Assets/Game/Menus/Tests/SliderInputTests.cs`.

# Sprint mode (T-1048)

- Two accessibility rows: "Sprint (keyboard)" (`holdSprint`, default Hold) and "Sprint (controller)" (`holdSprintPad`, default Toggle). A settings file without `holdSprintPad` loads Toggle.
- Each press uses the mode of the device pressed; one latch per player.
- A toggled sprint ends on a second click, after 0.15 s without move input, on empty stamina, block, injury, forced-sprint lock, crouch, dodge, climb, knockdown, input lock, death or a lost pad. Jump and swimming keep it.

# Right stick and scrolling in menus (T-1048)

- The right stick only turns the character preview (`Interface.PreviewTurn`, also Z and C; mouse drag stays). A focused item preview would take it through `PreviewTurnRouter`. Triggers no longer turn the preview.
- The default UI input module has its right-stick bindings disabled, so it never moves focus or scrolls.
- Lists scroll to keep the selected row fully in view. Text with no selectable rows scrolls with left stick, d-pad or arrows. Overflowing journal lore: confirm on the entry reads it, cancel returns.
- Passive tree: no stick pan; the view follows the selected node, triggers zoom, mouse drag and wheel stay.
