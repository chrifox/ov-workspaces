# Character look standard (T-976)

## Style
Semi-realistic stylised materials; lighting does the heavy lifting (concept.md). Not painterly, not photoreal.
Cloth is matte (smoothness 0.12), skin is matte (mask-map smoothness x 0.6, no environment or screen-space reflections), no glow on the body.

Hair and worn gear have their own standard: `hair-and-gear.md`.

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

## Skin shading (T-1117, `SkinLitTests`)
Body, head and lid materials use `Lumb/SkinLit`: URP Lit plus a red-shifted wrap at the light-to-shadow edge and a faint second, sharper highlight. Hair (scatter map G) gets neither. Low tier draws plain lit.
Tested: at the edge, red/green is at least 1.3x URP Lit and the ramp at least 1.2x wider; front-lit mid-tones are within 5% of URP Lit.
Thin skin (scatter map R: ears, nose, fingers) lets the sun and the torch through from behind, tinted red and gone in shadow (T-1118, `SkinTransmissionTests`). This is transmitted light, not emission: "no glow on the body" still bans emission.

## Hair shading (T-1128, `HairLitTests`)
Hair strips use `Lumb/HairLit`: URP Lit cut out by the albedo alpha (no blending, two-sided), with casts and receives shadows.
On top: two broad highlights across the strands (a pale one and a hair-coloured one) that move with the light, and a rim from lights behind, which is how the moon rim reads. Nothing is emissive. Low tier draws plain lit.
V runs root to tip, as in `hair-and-gear.md`; the highlight direction comes from it. `_MaskMap`: R shifts the highlight per clump (white = no shift), G occlusion, A smoothness. B (root-to-tip) is not used yet.

## Ground and water (T-1097)
Flat ground in Chapter 1 and the main menu share `Ch1GroundCover.hlsl`. Terrain is matte: smoothness at most 0.2 outside the waterline, Shade decay patches stay black and matte, and no screen-space reflections on the ground. Ground fog stays. Only water reflects: screen, then river probe.

## Hands and held items (`HandContactTests`)
With the grip pose applied, the item's mesh is within 6 cm of the palm and of the middle fingertip.
