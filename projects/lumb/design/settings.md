# Settings sliders

Every slider (brightness, volumes) is `MenuKit.Slider`, built on `SliderInput`, a `Slider` subclass.

- Range 0..1, continuous, applied live through `onValueChanged`. Brightness writes `Brightness.Level` (saved to PlayerPrefs) on every change; the calibration Confirm only sets `Calibrated`.
- Pointer: the row, track and handle are raycast targets. Click or drag anywhere on the row sets the value.
- Keyboard and gamepad: left/right move by 0.01. Holding for 0.6 s steps by 0.02, for 1.5 s by 0.04. A pause over 0.4 s resets the hold.
- Brightness mapping: `Brightness.Exposure` and `Lift` are continuous piecewise lerps around `DefaultLevel` 0.5.
- Before T-913 the pointer never hit the slider (no raycast target) and keys moved 10 percent.
- Tests: `Assets/Game/Menus/Tests/SliderInputTests.cs`.
