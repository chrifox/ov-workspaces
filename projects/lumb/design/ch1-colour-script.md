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

## Held torch in the dark (T-1052)

- Open road (ambient 0.2 or above): 9 m, 3.5, no fill. Very dark (0.06 or below): 14 m, 5.5, warm fill of 7 m at 1.2 [assumed]. Linear between.
- Dark places are the fall cave and the Aquifer. A new underground room (cellar, mine) registers itself with `DarkPlaces`; only the player's own held torch reacts.

## Corruption smoke (T-1082)

- Ribbons `#0A0B0D`, opacity 0.72; ember cracks `#E87A24` cooling to `#B83A14`, intensity 0.7 [assumed], never bright enough to bloom or light anything.
- Ash flecks: 80% charcoal, 20% dim ember. Ember belongs to corruption smoke only; cairns stay teal.

## Shade and Still

`Ch1ValleyState.ShadeLook` and `Ch1ValleyState.StillLook`, applied over the zone look. A new game starts in the Start and leave look (`Ch1ValleyState.Corrupted`, D-253), also kept when the Guide is left.

| | Shade | Start and leave | Still |
|---|---|---|---|
| Fog | x1.5, teal haze | x1.2, light teal haze (weight 0.3) | x0.45, gold haze, flat (no height falloff) |
| Sky | darker, lower teal horizon | slightly toward teal (weight 0.25) | violet top, warm low |
| Ambient | cold, floored at 0.2 | slightly cold, floored at 0.2 | violet shadows |
| Grade | cool, saturation -12, exposure -0.45 | cool, saturation -6, exposure -0.1 [assumed] | warm, saturation +38, contrast +22 |
| Grain | +0.05 [assumed] | +0.02 [assumed] | -0.10 [assumed] |
| Motion | 70 black growths, river darkness 1 | 25 black growths, river darkness 0.5 [assumed] | particles still |

## River reflections (T-1051)

Method: URP screen-space reflections (SSR) traced on transparents. Planar reflection was rejected: river levels run from -4 m to 27 m, so one mirror plane is wrong, and it adds a scene render per camera. Source: the URP 17.7.0 package source shipped with Unity 6000.7 (`ScreenSpaceReflectionRendererFeature.cs`, `ScreenSpaceReflectionVolumeSettings.cs`, `ScreenSpaceReflectionPass.cs`, `SampleScreenSpaceReflection.hlsl`).

- `Ch1Water` writes its ripple normal and smoothness 0.9 in a `DepthNormals` pass. URP traces from those, keeps history per camera (so each split-screen player has their own), and the water samples the result with its own viewport's screen UV.
- T-1097: the SSR colour is blended by its alpha over a river reflection probe (box-projected, 128 px, one per 28 m, `Ch1RiverProbes`), weighted by fresnel with a floor of 0.3, on every tier. The sky term shows only where no probes exist. Terrain never reflects the screen; its dry smoothness is capped at 0.2 and decay patches are matte. Flat ground uses the menu ground (`Ch1GroundCover.hlsl`). `Ch1Look` publishes its horizon, zenith, moon colour and moon direction; `Ch1SkyColour.hlsl` is shared with `Ch1Sky`. No clouds or stars are reflected.
- Flame particles write no depth, so they may not appear. Torch and fire light show as additional-light specular, also when the source is off screen. These highlights are unshadowed.
- `_SkyReflect` on `Ch1_Water` scales the sky term only.

| Tier | SSR | Settings | Minimum / full smoothness | Additional-light specular |
|---|---|---|---|---|
| High | opaques and transparents | half resolution, linear, 32 steps, roughness blur | 0.80 / 0.85 | yes |
| Medium | opaques and transparents | half resolution, linear, 16 steps, no roughness blur | 0.80 / 0.85 | yes |
| Low | off | none | none | no |

The 0.80 threshold keeps terrain out (at most about 0.2 at the waterline with the Ch1 smoothness scale, 0.69 unscaled). The frame costs below predate the river probes and the new ground. Lit materials that multiply a gloss map by 1 (Chapter 4, player skin) would reflect on Medium only where the map is above 0.8; the maps were not measured.

Frame cost against `FrameBudget` (median 16.6 ms, p99 22.2 ms). Median / p99 in ms, best of 3 runs of 10 s, editor batch mode on Direct3D 11, 1920x1080, one synchronous render and GPU readback per frame. These are comparable with each other, not with player-build frame times, and the machine is shared.

| Tier | View | Before | After |
|---|---|---|---|
| High | riverbend-0 | 6.25 / 8.48 | 5.20 / 6.30 |
| High | riverbend-1 | 3.78 / 4.87 | 3.59 / 4.27 |
| High | riverbend-2 | 5.55 / 6.97 | 5.42 / 6.68 |
| Medium | riverbend-0 | 4.40 / 7.19 | 4.85 / 5.96 |
| Medium | riverbend-1 | 2.80 / 3.18 | 2.94 / 3.55 |
| Medium | riverbend-2 | 4.60 / 5.62 | 4.91 / 5.68 |
| Low | riverbend-0 | 4.29 / 5.28 | 4.12 / 5.11 |
| Low | riverbend-1 | 2.56 / 4.09 | 2.48 / 2.92 |
| Low | riverbend-2 | 4.50 / 6.11 | 4.33 / 5.15 |

Every view passes. High shows no measurable increase (differences are within run-to-run noise), Medium adds up to about 0.5 ms median.

Command: `Unity.exe -batchmode -force-d3d11 -projectPath . -executeMethod Lumb.Performance.Editor.Ch1PerfRunner.RunBatch -ch1perf -ch1perf-tier <0|1|2> -ch1perf-only riverbend`.

Not covered:
- Aquifer water (Chapter 4): it has its own `AquiferStream` shader, with no `DepthNormals` pass and no SSR sampling, and its own reflection probes.
- Main menu vignette: it builds no water.

## Main menu and loading screen (T-1050)

Night, not dusk; these replace the Chapter 1 colours on these two screens only. The far plate is shown with no grade (no tonemapping, colour adjustment, lift or vignette). Moonlight is cold (`SharedLook.MoonKey`) from the upper right, fog is the plate's mist `#2A353D`, rocks, ground and tufts are dimmed, and the cairn cracks stay the only strong teal. The handoff to play fades from this night into the Chapter 1 light.

Moving background and horizon (T-1085): the sky drifts and the smoke curls slowly, while moon glow, stars and hills hold still (all still under Reduce Motion). The ground is dim moonlit earth (mud, grass, stone, matte) and ends in a hard edge under the plate's dark hill line; it never fades into the sky.

## Colour difference test

`Ch1ZoneLookTests.EveryPairOfZonesDiffersInColour` grades fog, sky horizon and ambient equator by filter, exposure and saturation, and requires a mean RGB distance of at least 0.02 between every pair of Z01 to Z07 [assumed].
