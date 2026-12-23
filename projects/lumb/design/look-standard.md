# Character look standard (T-976)

## Style
Semi-realistic stylised materials; lighting does the heavy lifting (concept.md). Not painterly, not photoreal.
Cloth is matte (smoothness 0.12), skin keeps its mask-map smoothness, no glow on the body.

## Texel density
Measured on the installed assets. Targets are minimums for new or changed character assets.

| Part | Measured (px/cm) | Target |
|---|---|---|
| Head (4096) | Elias 120, Alma 125 | at least 100 |
| Body (4096) | Elias 43, Alma 46 | 40 to 55 |
| Hands (body texture) | Elias 44, Alma 47 | within 10% of the body |
| Garments (1024 tiling fabric) | 64 to 70 | 55 to 80 |
| Wrist wraps (thin strips) | 193 to 211 | exempt: tiling weave on a very small area |

## Canonical body
One body per rig: `PlayerMale.fbx` (Elias) and `PlayerFemale.fbx` (Alma). Every prefab and garment binds to it (`CanonicalBodyTests`).
The T-048 heads are locked: never rebuild or repaint them. Match the body to the head.

## Garment fit gate (`GarmentFitTests`)
Garments are skinned to the body's bones first, as the game does, then measured in rest pose:
- at most 5% of vertices more than 1 cm inside the body;
- median distance from the body at most 5 cm;
- every `mixamorig:` bone exists on the body; skin weights sum to 1.
Not covered: posed clipping and cloth simulation (author checks).

## Skin tone
Neck seam, sampled on both sides of each shared vertex: median CIE76 dE at most 4.
Measured after T-976: Elias 3.6 (was 6.3), Alma 2.9 (was 5.2). Tools: `unity-tools rig skin measure|match`.
Never darken the body by more than 4 L to meet a head pixel: under-chin head pixels are shadowed and leave a patch on the throat.
Comparison render: `compare_pilgrims.py`, output in `refs/player_v2/shots/t976_*`.

## Hands and held items (`HandContactTests`)
With the grip pose applied, the item's mesh is within 6 cm of the palm and of the middle fingertip.
