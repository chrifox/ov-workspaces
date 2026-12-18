# Ch1 placeholders (monkey art to replace)

| Placeholder | Where | Replace with |
|---|---|---|
| Tana's Map drawing | `Assets/Game/Menus/TanaMapSketch.cs`, a generated 256x160 sketch of the road with a red X at the Low Road end, shown in the inventory Misc tab for keepsake `tana-map` | Hand-drawn map art by the author, imported as a sprite and loaded in place of `TanaMapSketch.Sprite()` |
| Held spade grip | `WeaponModels.BoneSpade` uses the sword bone grip; the spade model (`Weapons/Ch1_Spade`, moved from the Ch1 props in T-895 and shared with the grave prop) has no Wood/Steel material names, so the auto grip cannot fit it | A spade grip row in `GripTable`, set by the author or the animation expert |
