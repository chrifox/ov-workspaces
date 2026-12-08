# QA plan

Status: 2026-12-02. Replaces the old six-category QA set (Player, Enemy, Combat, World, Scenery, UI), which was built for the Area 1 cave and the smith slice. Goal: check the feel and layout of the world and the look of every character, NPC, creature and screen. Nothing else.

## Suites

Four suites, one scenario class each, all reading `QaManifest.cs` (Assets/Game/QaScenarios/Shared). Suite string equals the lowercase name. Never add a suite or a scenario class.

| Suite | Shots | Content |
|---|---|---|
| `world` | 7 area + 43 zone | 1 cinematic wide per chapter, 1 per zone, all in the balanced state |
| `character` | 6 rest + animations | Player rest poses and animations, front and left side |
| `cast` | creatures, guide, NPCs | Same recipe as the player |
| `ui` | about 12 | One shot per screen |

## world

Zone ids come from `concept_art/board.json` so they match the concept art. Balanced state only (the state the concept art shows). Dark and light variants are out of scope until asked for.

| Chapter | Zones |
|---|---|
| Ch1 The Low Road | Z01 Road Start, Z02 Riverbend, Z03 Waystation Yard, Z04 Hollow, Z05 Cliff Foot, Z06 Arch Knoll |
| Ch2 The Climb | Z01 Cliff Foot Ledge, Z02 Lower Switchbacks, Z03 Ledge Settlement, Z04 Chimney Stair, Z05 Resting Shrine, Z06 Nest |
| Ch3 The Arches | Z01 Rim Road, Z02 Barred Bridge, Z03 Safe Ground Loop, Z04 Still Valley, Z05 Apprentice, Z06 Failing Arch |
| Ch4 The Aquifer | Z01 Landing Pool, Z02A High Gallery, Z02B Middle Gallery, Z02C Low Sump, Z03 Ferryman's Crossing, Z04 Drowned Cathedral, Z05 Sump Gate, Z06 Upwelling |
| Ch5 The Escape | Z01 Collapse Hall, Z02 Fault Stairs, Z03 Crack, Z04 Cistern Climb, Z05 Surge, Z06 Daylight Mouth |
| Ch6 Tithe and Terraces | Z01 Queue Foot, Z02 Stilled Line, Z03 Tithe Stalls, Z04 Gate of Terraces, Z05 Lower Terrace, Z06 Forge, Z07 High Terrace |
| Ch7 Bastion Gate | Z01 Gate Court, Z02 Keepsake Hall, Z03 Keeper's Stair, Z04 Arch |

A chapter's rows are added only when its scene is in the build. Until then they do not exist (no skipped or pending rows).

## character (the player)

- Rest pose: balanced, dark, light, front and left side. Male and female share rig, model scheme and animations, so rest poses are shot for both sexes (6 poses, 12 shots).
- Animations: shot on one balanced body, front and left side, at the clip's peak frame.
  - Walk and run are the only clips that differ by sex: shot for male and female.
  - All other clips are shot once: idle, crouch, crawl, roll, back-jump, dodge left, dodge right, jump, fall, land, freefall, swim, climb, wall-climb, push, loot, block, hit, dead, sword attack, staff attack, bow draw, bow attack.

## cast

- Creatures: every archetype in the build, in each state its roster row defines (balanced, dark, light; skip "n/a"), front and left side. Ch1: crow, cur, lamprey, stag.
- Creature animations: idle, move, telegraphed attack, hit, death, front and left side, balanced. Dark and light get an extra attack clip only where `creatures.md` gives them a different attack set.
- The guide: stage 1, stage 2, stage 3, restored, killed, skipped. Front and left side.
- Other NPCs (dying pilgrim, reacting pilgrim, and later the smith, apprentice, Counter-Pilgrim, tithe keeper, ruler's agent): one rest pose each plus idle, added only when the model exists. NPCs on the player rig reuse its animations and need only the rest pose.

## ui

One shot per screen: main menu (live 3D stage, default starter state, one shot only; left third must stay clear, character grounded, Ch1 backdrop; no aspect, character-count or slot variants), controls screen, HUD, pause menu, character menu, loot window, dialogue card, boss restore/kill prompt, shrine rest, objective prompt, chapter end card. The dev console is out of scope.

## Rules

1. Four suites only: `world`, `character`, `cast`, `ui`. Never add a suite or a scenario class.
2. Everything is a `QaManifest.cs` row. Checks are limited to: loaded, not null, shot taken.
3. Add or change a row only when a chapter scene, model or rig, animation clip or UI screen is added or changed. Otherwise do not touch `QaScenarios`.
4. World: exactly one wide shot per chapter and per zone, balanced state, no extra angles.
5. Characters, NPCs and creatures: exactly front and left side. No third-person, three-quarter or sweep shots.
6. Animations: one shot per angle at the clip's peak frame.
7. If something else seems to need coverage, `ov ask`; do not add it.
8. Each suite must finish in under 5 minutes. If it will not, split it by chapter inside the manifest, never by adding categories.
9. Combat, scenery, gear, loot, traversal and perception scenarios are out of scope and deleted.

---

# Revision 2026-12-08 (PROPOSED, not binding until approved)

Supersedes rules 1, 3, 4, 5 and 7 above once approved. Then copy the binding parts into the QA paragraph of `project.toml` notes.

## Goals

1. Authored vistas: one fixed camera per zone and per chapter, where a player would stand.
2. Beat shots: key moments, for scene direction against concept art.
3. Corruption stage shots: one per stage, player model only.
4. Animations shot in the default (balanced, spread 0) state.
5. Small named subsets, runnable on their own.

## Bugs found

- Animations corrupted: `CharacterScenario` applies `PlayerBodyMark.AttachFixed` for the dark and light rest rows and never resets it, then `Freeze` locks it in. All male clips (after the male light rest) and female walk and run (after the female light rest) are shot at light spread 0.3. Fix: clips first in each gender block, and reset to `Ch1Outcome.None` before any clip row.
- `CorruptionSpreadScenario` is in no suite and only runs with `-ovQaScenario corruption-spread`. It moves into the `character` suite as `player-corruption`, stages in the manifest.
- Zone shots are auto-placed (6 m above the zone centroid, looking at the next zone), so angles are arbitrary. Replaced by authored rows.

## Structure

`ov` selects only a `Suite` string or a scenario `Name`, so each subset is a thin class (about 8 lines) in its suite's folder, with `Suite` unchanged (otherwise `ov` reports "Misplaced") and a distinct `Name`. Loop bodies move to shared runners; classes pass filtered manifest rows. Rows gain `Id`, `Chapter`, `Tag`, `ConceptId`, and world rows gain `Fov`.

| Name | Suite | Content | Est. time |
|---|---|---|---|
| `world`, `character`, `cast`, `ui` | self | everything in the suite | under 5 min |
| `ch1-vistas` | world | Ch1 area wide + Z00..Z06 authored vistas | 1.5 min |
| `ch1-beats` | world | beat shots B01..B16 (below) | 1.5 min |
| `player-rest` | character | male/female balanced, dark, light, front + left | 40 s |
| `player-anims` | character | all clips, balanced, spread 0; walk/run both sexes | 1.5 min |
| `player-corruption` | character | one shot per stage, male, front + left | 1 min |
| `ch1-creatures` | cast | crow, cur, lamprey, stag, dog | 3 min |
| `ch1-creature-rest` | cast | rest poses only | 1 min |
| `ch1-guide` | cast | the 9 guide rows | 40 s |
| `ui-menus` / `ui-play` | ui | menu screens / in-play screens | 1 min each |

Later chapters add `chN-vistas`, `chN-beats` when their scene ships. Times are estimates.

## Capture and captions

- Caption: `<concept image stem> | <what>`; `NO-ART` when no concept shot exists. `QaView` appends (Front)/(Side).
- Actors: keep current QaStage/QaView settings (FOV 60, grey background, flat light). Balanced state everywhere except corruption and rest dark/light.
- World: balanced state, dusk, mist as built. Single resolution for all suites.

## Vista rules (cinematographer)

- FOV 55-65 ground, 55 aerial. Eye 1.7-2.0 m above `Ch1Ground.Snap`. XZ authored at route points, Y snapped at runtime.
- Leading line (road), three depth layers, one player-scale reference. Never inside walls, rock or cliff; never off-route hilltops.
- Do not frame fair-play seeds as hero elements: Z04 unaged hand, Z02 spring (no label/light).

## Ch1 vistas (world XZ = map.x, 360 - map.y; Y is an estimate)

| Zone | Camera | Look-at | FOV | Concept art |
|---|---|---|---|---|
| Z00 Toll-house | (16.5, 2.0, 135.5) NW inside, below 3.2 m wall, 2.5 m off west wall | (33, 1.0, 130.5) hearth, east door | 60 | none (brief ch1-z00-light-out.md) |
| Z01 Road Start | (108, ~4.3, 135) | (140, ~2.0, 129) cairn lower third | 62 | low_road_road_start_001 |
| Z02 Riverbend | (298, ~3.3, 134) | (336, ~1.2, 121) | 62 | low_road_riverbend_001/002 |
| Z03 Waystation Yard | (588, ~7, 148) | (645, ~7, 204) ruin, backlit | 65 | low_road_waystation_001 |
| Z04 Hollow | (762, ~7.8, 227) | (803, ~6.5, 278) ring, W4b | 65 | low_road_hollow_002/003 |
| Z05 Cliff Foot | (924, ~12.8, 262) | (952, ~17, 298) arena, cliff, scar | 65 | board "Fight at the cliff foot" |
| Z06 Arch Knoll | (480, ~12.8, 270) | (487, ~19, 310) obelisk, lookout | 60 | low_road_arch_knoll_001/002 |
| Ch1 area | (330, 170, 40) estimate | (620, 10, 230) | 55 | low_road_road_001 |

Notes: Z01 river is south in the map but on the left in the art, do not match that. Z02 ridge at x~297 and Z01 crest at x=120 may block the camera. Check each Y in the editor once, then fix the XZ if needed. Z03 well is out of frame. Z06 arch has no marker, look-at is an estimate.

## Ch1 beats (ranked, B11 most important)

Cheap = teleport plus forced state. Scripted = needs playback or a QA hook.

| ID | Beat | Zone | Stage | Framing |
|---|---|---|---|---|
| B01 | Light Out: hand on the plank | Z00 | scripted | low shoulder, wide |
| B02 | The torch choice | Z00 | scripted | over-shoulder, rack |
| B03 | The scream | Z00-Z01 | scripted | wide, low |
| B04 | Cairn tableau, Tana pinned | Z01 | scripted | wide from crest |
| B05 | Settle at the cairn | Z01 | cheap | two-shot |
| B06 | Bow gift at W1 | Z01 | cheap | two-shot, stone behind |
| B07 | Boar tell | Z01 | needs boar model | low, side-on |
| B08 | Clean spring | Z02 | cheap | wide, no text |
| B09 | Waystation yard | Z03 | cheap | wide establishing |
| B10 | Dead ring, Tana halts | Z04 | cheap | two-shot, wide |
| B11 | Boss arena, Tana transformed | Z05 | needs phase force hook | wide from behind player |
| B12 | The kneel | Z05 | scripted | over-shoulder, low, no UI |
| B13 | Restore aftermath | Z05 | cheap (deed flag) | two-shot |
| B14 | Kill aftermath | Z05 | cheap (deed flag) | wide, low |
| B15 | Skip, left kneeling | Z05 | cheap (deed flag) | over-shoulder back |
| B16 | Exit look-back, 3 deed variants | Z05 exit | scripted | wide back |

Traps: no hostile dogs (Scruff friendly), no inspect text at the spring, no highlight on the unaged hand, shoot Z00 beats solo (co-op shares the camera). Z06 knoll beat optional. B07 and B11 depend on art/code (T-658 boar, phase force); add their rows only when they exist (rule: no rows for things not in the build).

## Corruption stages (`player-corruption`, male, idle pose, nothing else)

`CorrosionOverlay.Attach(..., SpreadPlan.Heart)`, `SetLight`, `SetSpread`. Spread to bones: 0.00 chest, 0.08 neck, 0.14 head, 0.30 shoulders, 0.38 spine, 0.50 hips, 0.56 upper arms, 0.66 upper legs, 0.76 lower arms, 0.86 lower legs, 0.95 hands, 1.00 feet.
- Dark: 0.00, 0.15, 0.30, 0.40 (in-game Killed), 0.45, 0.60, 0.80, 1.00
- Light: 0.00, 0.15, 0.30 (in-game Restored), 0.45, 0.60, 0.80, 1.00
- The 7 s ramp clip is dropped from the default and kept under `player-corruption-ramp`.

## Amended rules

1. Suites stay `world`, `character`, `cast`, `ui`. Subset classes are allowed only as thin classes in the suite folder with the same `Suite`; no new scenario logic outside shared runners.
2. Checks stay: loaded, not null, shot taken.
3. Add or change rows when a scene, model, clip, screen or beat is added or changed.
4. World: one authored vista per zone and one area wide, balanced. Beats are separate rows tagged `beat`.
5. Characters/NPCs/creatures: front and left side only.
6. Animations: one shot per angle at peak frame, always at balanced spread 0.
7. Anything else: `ov ask`.
8. Each name finishes in under 5 min.
9. Nobody runs QA to verify; the author looks in the editor.
