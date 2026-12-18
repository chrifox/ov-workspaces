# Ch1 placeholders (monkey art to replace)

| Placeholder | Where | Replace with |
|---|---|---|
| Tana's Map drawing | `Assets/Game/Menus/TanaMapSketch.cs`, a generated 256x160 sketch of the road with a red X at the Low Road end, shown in the inventory Misc tab for keepsake `tana-map` | Hand-drawn map art by the author, imported as a sprite and loaded in place of `TanaMapSketch.Sprite()` |
| Held spade grip (T-915) | `GripTable` row `(spade, Bone)` places the shaft midpoint at the sword bone grip point; numbers were derived without seeing the pose, the author checks the look in hand | Author tweaks the row in `GripTable` if the blade or hand sits wrong |
