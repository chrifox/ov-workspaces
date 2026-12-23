# Ch1 colour script

Source for the `Ch1ZoneLook` table (`Assets/Game/Regions/LowRoad/Look`). Numbers marked [assumed] were chosen by the agent (T-985) and await the author's visual check. Z00 is not used.

## Base (shipped `Ch1_Dusk`)

- Split fog [assumed]: distance fog 0.014 (was 0.020), low layer 0.0084 (was 0.012), layer cap 0.009. Both are 30% lower.
- Ambient floor 0.22 grayscale.

## Zones

Fog scales are distance / layer, applied to the base. Grade is the colour filter multiplied onto the base filter. All [assumed].

| Zone | Palette (fog, sky, ambient) | Key light | Saturation / exposure | Fog scale | Grade RGB | Mood beat |
|---|---|---|---|---|---|---|
| Z01 Road Start | violet-blue fog, cool blue sky, blue ambient, lifted | low sun x0.85, faint rim | -8 / 0 | 0.71 / 0.85 | 0.96 0.99 1.06 | first breath, cold evening |
| Z02 Riverbend | teal fog and sky, wet teal ambient | sun x0.65 | -10 / 0 | 0.60 / 1.00 | 0.94 1.03 1.02 | water, open, uneasy |
| Z03 Waystation Yard | ash-warm fog, blue sky, neutral ambient | sun x0.65, sick green rim | -16 / -0.05 | 0.83 / 0.98 | 1.04 0.99 0.92 | people were here |
| Z04 Hollow | dull grey-green fog, flat ambient | sun x0.55, no rim | -22 / -0.10 | 1.07 / 1.06 (thickest) | 0.94 0.96 0.93 | silence; flat, motionless |
| Z05 Cliff Foot | deep violet-blue fog, cold ambient | sun x0.35, strong moon rim | -20 / -0.10 | 0.74 / 0.71 | 0.88 0.93 1.10 | threat before the boss |
| Z06 Arch Knoll | pale blue fog, clear sky | sun x1.05 | +2 / +0.04 | 0.43 / 0.35 (clearest) | 1.03 1.00 1.04 | release, the long view |
| Z07 Far Bank | base look, no zone delta | base | base | 1 / 1 | 1 1 1 | the same dusk, unclaimed |

## Underground (no sky)

| Room | Palette | Key light | Saturation / exposure | Mood beat |
|---|---|---|---|---|
| Cellar | cold grey-blue, ordered | torches only | low / -0.1 | kept, counted, cold |
| Mine | near-black, rust ore flecks, lantern amber | lantern pools | low / -0.15 | dark, deep, listening |

These two are direction only [assumed]; their rooms are not built into the game yet, so no code reads them.

## Shade and Still

`Ch1ValleyState.ShadeLook` and `Ch1ValleyState.StillLook`, applied over the zone look.

| | Shade | Clear (no deed) | Still |
|---|---|---|---|
| Fog | x1.5, teal haze | zone value | x0.45, gold haze, flat (no height falloff) |
| Sky | darker, lower teal horizon | zone value | violet top, warm low |
| Ambient | cold, floored at 0.2 | zone value | violet shadows |
| Grade | cool, saturation -12, exposure -0.45 | none | warm, saturation +38, contrast +22 |
| Grain | +0.05 [assumed] | 0 | -0.10 [assumed] |
| Motion | black growth, river darkens | normal | particles still |

## Colour difference test

`Ch1ZoneLookTests.EveryPairOfZonesDiffersInColour` grades fog, sky horizon and ambient equator by filter, exposure and saturation, and requires a mean RGB distance of at least 0.02 between every pair of Z01 to Z07 [assumed].
