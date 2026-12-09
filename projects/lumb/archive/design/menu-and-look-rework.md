# Menu scene and shared look rework (2026-12-08)

Source: author pitch, reviewed by a lighting/VFX artist, an art director and a technical artist. The author said: take the art director's vision; keep the glow colour and the pulsing cairn; make the in-game cairns, waymark glows and moonlight match so the look is consistent everywhere.

## Intent

Quiet dread with one wrong, beautiful thing, not generic grimdark. The first screen shows a lone pilgrim stopped at a waymark that is still alive. Light and shade are neither good nor evil: the cairn glow is pale teal-white, never warm gold.

## Shared look constants (single source, used by the menu and by Ch1)

| Constant | Value |
|---|---|
| Moon key colour / intensity | `#8FA3B8` / about 0.9, soft shadows |
| Cairn glow colour / intensity | `#7FD6C8` (cracks and motes `#3FD6C4`) / about 1.2 point light, range 3 m |
| Face fill | `#6E7E8C` about 0.12 (face only) |
| Ambient | flat `#0E1317`, lift about 0.08; shadow floor `#0A0E11`, never pure black |
| Fog | `#1A2428`, exponential, density about 0.07 in the menu; ground mist `#1E2D30` opacity 0.6 |
| Cairn pulse | 7 to 9 s sine, intensity 1.0 to 0.75, 5% noise; ReduceMotion holds the mean |
| Value ceiling | background and ground never above about 28% luminance; lit character edges 55 to 65% |
| Palette (dark to light) | `#0B0E11` blackened slate, `#1A2328` dark slate, `#2E4A4D` smoke teal, `#3FD6C4` cairn teal (cracks only), `#A9B8C2` moon-bone |

Ch1 keeps its own chapter fog, sky and zone variants; only the moon key, the cairn and waymark glow and the shared palette follow the table. Other chapters are untouched.

## Menu composition (art director)

- Character in the right third (about 74% across), three-quarter back view looking down the road toward a tiny warm Bastion dot on the horizon (`#C98A4A`, used once). The character turns slightly toward the cairn so the moon catches the face; keep a 0.12 face fill and a small eye catch light.
- Cairn at the character's left shoulder, a few steps back. Camera eye level or slightly low (about 1.4 m), 50 mm equivalent.
- Moon key from front-three-quarter (about 35 to 45 degrees off the camera axis, raised 30 to 40 degrees). Cairn light from behind or the side as a rim on the shoulder and helmet edge. The cairn is a weak, pulsing source that barely reaches the character: the cost made visible.
- Left third near-black fog with no detail, carrying the title and buttons.
- Depth: foreground out-of-focus black reeds and a half-buried rock at the lower edge; mid: character, cairn, a dead tree; far: the regraded plate (desaturate, multiply `#2A3A40`, remove the orange horizon except a faint cold band).
- The cost shows: offerings on the cairn (a spoon, a scarf, a bone), dead grass at its base, a freshly set stone beside it, the pilgrim's shadow falling toward the dark.
- Remove the warm key and the warm front fill. Remove embers (they imply fire); use a few teal-white motes (10 to 15, rising about 0.05 m/s) and a thin ground mist curl.
- Post: exposure about -0.6 EV, contrast +15, saturation -25, bloom threshold 1.0 (only the cairn and moon-lit edges bloom), vignette 0.3, 0.5 to 1% dithered grain against fog banding. The menu has no Volume today, so add post in code or on the stage camera.

## Menu states

- New game, no save: the cairn is cold and dim, the pilgrim ragged and clean.
- Continue, by Ch1 outcome: restore, a brighter cairn with a second stone and greener grass; kill, a stuttering glow, a missing stone and dead grass. Attunement tint follows D-074: light-leaning, the glow goes colder and whiter and a little rigid; shade-leaning, it dims with a black smoke wisp at the base; balance is the baseline. Co-op: two pilgrims and two shadows around one cairn.

## Cut

Gore, skulls, spikes; orange-and-teal blockbuster grade; a bright rim light on everything; ember particles; lens flares; heavy volumetric shafts (fake with one fog card).

## Tickets (M-026)

1. Menu scene rework and the shared look constants.
2. In-game match: Ch1 moon key (`Ch1LightingProfile`, `Ch1Look`), cairn glow (`Ch1CairnGlow`, `Rendering/CairnGlow`) and waymark glow read the shared constants.

## Menu bug seen on 2026-12-08

Some menu rocks were missing and the background looked different. Not caused by T-684. Likely suspect: `1d28dfad` moved the menu bracken/sedge to the new `Ch1Foliage.shader`. Unverified. Check the console for import errors on `Ch1_Rock_070/100.fbx` and the prefab mesh references.

## Expert review 2 (2026-12-08, six artists on the T-688 build) — supersedes the numbers above where they differ

Verdict: murk, not moonlight. Value planes sit within about 6% of each other, fog is the same value as ground and sky, the moon key is under-lit twice (0.9 intensity and -0.6 EV), there is no rim, the face fill (0.12) does nothing, the cairn lights nothing (emission on whole stones, point light range 3 too weak), the pilgrim faces the camera or is missing, and the 2D plate with a teal multiply reads as dirty rather than as night.

### Lighting (Unity 6 URP, menu stage)
- Moon key directional `#9DB4CC`, intensity about 2.4 (tune 1.6 to 2.4 by eye until the face and tree edge read), pitch 32, yaw 40, soft shadows, strength 0.9. Back-rim directional `#6F8FAF`, intensity about 1.2, pitch 25, yaw 200, no shadows, culled from ground and backdrop. Delete the directional face fill.
- Per-pilgrim face spot `#8FA3B8`, intensity about 3.5, range 4.5, 1.8 m camera-left, aimed at the face, no shadows, plus a tiny eye catch light.
- Cairn point light `#7FD6C8`, intensity about 2.2 to 4, range 5 to 6, 0.35 m above the base core, soft shadows on. Cairn rim point light behind and beside the pilgrim, range 3.5, no shadows. Ground glow quad 1.6 m, additive, `#3FD6C4` alpha 0.18, same pulse.
- Ambient trilight sky `#26364A`, equator `#141C26`, ground `#0A0E12`. Fog exponential density 0.035, colour `#16222B`; ground mist opacity 0.35.
- Post: add Tonemapping (Neutral), exposure about -0.2 EV, contrast +8 to +15, saturation -15, lift cold blue `#0B1014`, bloom threshold 1.2 and intensity 0.35 tinted `#7FD6C8`, vignette 0.22 to 0.3 (centred on the cairn, left third 6 to 8%, never pure black), grain 0.15 to 0.2.

### Value ladder (sRGB luminance after grade)
Sky upper 10 to 12%; horizon and moon halo 20 to 26%; tree body 6 to 9% as a black silhouette against the lighter sky; tree rim edges 35 to 45%; far ground 9 to 11%; cairn-lit ground 14 to 20%; deep shadow 3 to 4%, never below 3%; pilgrim shadow side 5 to 7%, lit planes 30 to 40%, rim edges 55 to 65%; cairn stone 8 to 12%; cairn cracks 75 to 90% (the only highlight above 70%). If the tree still vanishes, raise the sky first.

### Cairn
Stones stay dark with moss, offerings (spoon, scarf, bone) and a fresh stone; zero stone emission (remove the `_EMISSION` loop in `MenuCairn.FindStones`). Use `Lumb/CairnGlow` for crack veins (`_GlowColor #3FD6C4`, intensity about 2.5 at peak, crack scale 4.5, width 0.05, rim 0.1). Real additive HDR motes (12, 0.03 to 0.06 m), mist cards darker than the glow, crow rimmed with moon-bone.

### Sky and environment
Replace the orange plate: a night-sky dome or card with a gradient (`#1F2E38` horizon to `#16222B` overhead), a moon halo about 55 to 60% across and 70% up, torn cloud and a dark tree line or ruin; remove the diagonal ridge; add 2 to 3 dark silhouette layers (ridge, dead trees) each a step darker. Fog in three layers: far 30% band hiding the horizon, mid mist around the tree and cairn, near black reeds and a rock with depth of field. Add a pale road leading to the single warm Bastion dot `#C98A4A`. Add 2 to 3 leaning grave markers and one tattered cloth on a branch. Tree is rim-lit from behind with a bright haze patch behind the crown and is never behind a UI panel. Left third is a dark teal to near-black gradient, not flat black.

### Pilgrims
Three-quarter back, turning toward the cairn, never facing the camera. Solo: x about 0.70, head at 34% down, cairn x about 0.82, overlap at most 15% and never the glow core. Co-op: P1 x about 0.50 and P2 about 0.78 with one cairn centred between them, a few metres back, nobody within 1 m of it, the same depth so the scale matches, yaw about 205 and 155 facing the cairn. Drop the full-screen co-op scrim and use side gradients only; keep x 0.34 to 0.74 clear of UI. Costume: cloth `#4A4638`, skin `#8A6A55`, belts darker, one distinct silhouette item per pilgrim (hood or sword, bow or staff).

### UI
Selected state uses cairn teal `#7FD6C8`, not amber (amber is reserved for the Bastion dot); player 2 uses desaturated `#8FA3B8` plus an icon, not saturated blue; panel scrim alpha about 0.55 in `#0B1015`.

### Revised constants
Moon key `#9DB4CC` / about 2.4; cairn light `#7FD6C8` / about 2.2 to 4, range 5; ambient and fog per above; palette dark end `#0B1015`, `#1A2630`, `#2E5058`, cairn `#3FD6C4`, moon-bone `#B4C6D6`. Ch1 follows the moon key and cairn colour only.

### Review rule
Show the experts the new screenshots (solo, Continue states, co-op) before this is called done.

### Code pointers from the technical artist (read-only analysis, untuned)
- Solo pilgrim missing: with no save, `MainMenuCharacters.cs:125` sets `hasCharacter = info.filled || _hasPending[slot-1]` to false, so `MainMenuStage.Show` (line 118) and `Build` (line 171) skip `BuildCharacter`. Build a default pilgrim for the no-save case, as `CharacterCreation.cs:132` does (`hasCharacter = true`).
- Cairn blob: delete the `_cracks`/`FindStones`/`CrackEmission` loop in `MenuCairn.cs`; add `Lumb/CairnGlow` as an extra material (`_CrackWidth` 0.05, `_CrackScale` about 3.2 to 4.5). `MenuStageLook.Apply` never applies `SharedLook.AmbientLift` or `ShadowFloor`; use a teal-blue ambient lift.
- Dark scene: `MenuPost` has no Tonemapping override; exposure -0.6 and contrast +15 crush darks. The plate is also multiplied to about 10% and fogged. `MenuLightRig.FogDensity` 0.07 to 0.035; make the backdrop ignore fog or brighten the plate.
- Co-op: `MainMenuStageSlide.PairX` 0.64 lands player 2 on the cairn. In `Layout()` set the cairn at x 0 between the two pilgrims, `PairX` about 1.6, `Players.YawOf` about +/-25 inward, `PairExtraDistance` about 2.6. The co-op screenshot is dimmed everywhere; check for a UI dim layer.

## Backdrop plate brief (for the replacement painting)
- Purpose: the far plane behind the 3D menu. No figures, no cairn, no tree in the foreground (those are 3D). Painted night, not a darkened sunset.
- Format: 21:9, 6144 x 2560 px, PNG, sRGB, painterly but low-frequency (it sits behind fog and soft focus). Keep the lower 25% quiet and dark so the 3D ground blends into it; horizon at about 62% down.
- Sky: gradient `#1F2E38` at the horizon to `#16222B` overhead, never above 26% luminance. A cold moon halo (bone `#B4C6D6`, soft, about 8 to 12 degrees wide) at about 58% across and 70% up, torn cloud lit from behind, a faint cold band along the horizon. No orange.
- Land: one far ridge with a distant dark tree line and a ruined spire or bastion silhouette on the right, 12 to 16% luminance, at least one step darker than the sky at the horizon so the dead tree reads against the sky. A thin pale road winding to the horizon with a single 4 to 6 px warm dot `#C98A4A` (the Bastion fire) as the only warm pixel.
- Mood: quiet dread, lonely and sacred, not gore. Reference feel: Bloodborne and Elden Ring night vistas, Blasphemous skies; avoid orange-and-teal, lens flares, a bright moon disc, strong rays.
- Delivery: also a 1536 x 640 draft first for approval. Leave the left 36% less detailed (UI sits there). Code regrades it (desaturation, multiply), so paint it in final values and tell us if it should skip the regrade.
