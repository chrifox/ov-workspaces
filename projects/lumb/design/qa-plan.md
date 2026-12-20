# QA plan

Status: current as of 2026-12-20 (Ch1 subzone vistas and atlas nodes added; the rest is the 2026-12-09 plan)

Goal: check the feel and layout of the world and the look of every character, NPC, creature and screen. Nothing else. Nobody runs QA to verify a change; the author looks in the editor. Ch1 checks follow the D-165 opening (wake on the river bank, Scruff leads, fixed pilgrims Elias and Alma). This file also holds the Labs plan and the author's playtest log.

## 0. Binding rules (2026-12-08 revision; wins over older rules below)

QA scenarios (binding, full plan in the workspace design/qa-plan.md, 2026-12-08 revision wins over older rules): Assets/Game/QaScenarios (assembly Lumb.QaScenarios, compiled only when the ov QA package is installed). Six suites (Suite strings world, character, cast, creatures, enemies, ui; they match the atlas: cast = Guide and Scruff, creatures = passive wildlife, enemies = hostile archetypes) driven by typed rows in Shared/QaManifest.cs; never add a suite beyond these six, except the `combat` suite of the dev-only combat arena (combat.md section 7 and Q8, 2026-12-16), which lives in QaScenarios/Combat with its own runner and is not driven by QaManifest rows. Thin subset classes are allowed only as named in the 2026-12-08 revision of design/qa-plan.md (ch1-vistas, ch1-beats, player-rest, player-anims, player-weapon-anims, player-views, player-corruption, ch1-creatures, ch1-creature-rest, ch1-enemies, ch1-enemy-rest, ch1-guide, ui-menus, ui-play), each in its suite folder with the same Suite string and shared runners; never add any other scenario class or scenario, and checks are only loaded, not null, shot taken. Add or change a row only when a chapter scene, model or rig, animation clip or UI screen is added or changed; otherwise do not touch QaScenarios; if something else seems to need coverage, ov ask. A row for something not yet in the build is never added. WORLD: one authored vista per zone and one wide per chapter (fixed Position, LookAt, Fov per row, from the qa-plan.md revision), balanced state, plus separate beat rows tagged beat. Animations are always shot at balanced spread 0 (reset PlayerBodyMark before clips). Corruption stage shots (player-corruption) are in the character suite, male only, front and left side. Zones: Ch1 Z01 Road Start, Z02 Riverbend, Z03 Waystation Yard, Z04 Hollow, Z05 Cliff Foot, Z06 Arch Knoll, plus the surface subzones and far bank Z01a Pilgrim Camp, Z01b Hollow-Way Ledge, Z01c Sheepfold, Z02a Cut-Bank Cave, Z03b Roof Ledge, Z04a Rim Fen and Bone Pit, Z06a Tor Chambers, Z07 Far Bank, Z07a Ferryman's Hut, Z07b War Camp, Z07c Corpse-Road Marsh (letters are subsections of a zone; the cellar Z03a and mine Z04b are separate scenes, not in the build, so they have no row). Ch2 Z01 Cliff Foot Ledge, Z02 Lower Switchbacks, Z03 Ledge Settlement, Z04 Chimney Stair, Z05 Resting Shrine, Z06 Nest. Ch3 Z01 Rim Road, Z02 Barred Bridge, Z03 Safe Ground Loop, Z04 Still Valley, Z05 Apprentice, Z06 Failing Arch. Ch4 Z01 Landing Pool, Z02A High Gallery, Z02B Middle Gallery, Z02C Low Sump, Z03 Ferryman's Crossing, Z04 Drowned Cathedral, Z05 Sump Gate, Z06 Upwelling. Ch5 Z01 Collapse Hall, Z02 Fault Stairs, Z03 Crack, Z04 Cistern Climb, Z05 Surge, Z06 Daylight Mouth. Ch6 Z01 Queue Foot, Z02 Stilled Line, Z03 Tithe Stalls, Z04 Gate of Terraces, Z05 Lower Terrace, Z06 Forge, Z07 High Terrace. Ch7 Z01 Gate Court, Z02 Keepsake Hall, Z03 Keeper's Stair, Z04 Arch. CHARACTER and CAST: only front and left side angles (except player-views, D-167: front, left side, back, three-quarter, and face, both hands and feet from 2 angles each) (no third-person, three-quarter or sweeps). Player rest poses male and female x balanced, dark, light. Animations on one balanced body at the clip's peak frame (animated runs record the whole animation as a GIF); only walk and run differ by sex and are shot for both, every other clip once. Creatures and enemies: each archetype in each state its roster row defines, rest pose plus idle, move, telegraphed attack, hit, death. Guide: stage 1, 2, 3, restored, killed, skipped. Other NPCs one rest pose each, added when the model exists. UI: one shot per screen (main menu = live 3D stage in default starter state, one shot only, no aspect, character-count or slot variants, controls, HUD, pause menu, character menu, loot window, dialogue card, boss restore/kill prompt, shrine rest, objective prompt, chapter end card); no dev console. Scenery, gear, loot, traversal and perception scenarios are out of scope and deleted; combat is covered only by the combat arena suite. See SandboxSpawnScenario for the qa.Expect and qa.Shot API.

## 1. Suites

Four suites, one scenario class each, all reading `QaManifest.cs` (Assets/Game/QaScenarios/Shared). Suite string equals the lowercase name. Never add a suite or a scenario class. `ov` selects only a `Suite` string or a scenario `Name`, so each subset is a thin class (about 8 lines) in its suite's folder with `Suite` unchanged (otherwise `ov` reports "Misplaced") and a distinct `Name`. Loop bodies live in shared runners; classes pass filtered manifest rows. Rows carry `Id`, `Chapter`, `Tag` (vista, beat, rest, anim, corruption, ramp; T-691) and `ConceptId`; world rows also carry `Position`, `LookAt` and `Fov`. Later chapters add `chN-vistas` and `chN-beats` when their scene ships (D-134).

| Name | Suite | Content | Est. time |
|---|---|---|---|
| `world`, `character`, `cast`, `ui` | self | everything in the suite | under 5 min |
| `ch1-vistas` | world | Ch1 area wide + Z01..Z06 authored vistas + 11 subzone and far-bank vistas (18 shots) | about 4 min |
| `ch1-beats` | world | beat shots B01..B19 (section 3) | 1.5 min |
| `player-rest` | character | Elias and Alma rigs, balanced, dark, light, front + left | 40 s |
| `player-anims` | character | all clips, balanced, spread 0; walk/run both rigs | 1.5 min |
| `player-weapon-anims` | character | review set: every imported `SwordShield_*` and `Longbow_*` clip on Elias with sword, shield or bow in hand (57 rows, front + left, GIF when animated); remove once the clips are wired into the controller | 5 min |
| `player-views` | character | Elias and Alma rigs at rest: front, left side, back, three-quarter (turned to the right of the shot), plus face, right hand, left hand and feet each from 2 angles (24 shots; D-167) | 1 min |
| `proof-worn` | proof | Elias and Alma dressed in the starting clothes: Threadbare Shirt and Trousers front + left, Wrist Wraps (hands) and Strap Sandals (feet) close-ups; runs only in proof mode (D-168) | 1 min |
| `player-scars` | character | Elias and Alma with scar marks: one scar at each site (arm, leg, torso), arm plus torso, and two at the same site for each; front, right side, left side, three quarter, gameplay camera and wound HUD (84 shots); checks the stroke count on the body overlay | 1 min |
| `player-corruption` | character | one shot per stage, male rig (Elias), front + left | 1 min |
| `player-corruption-ramp` | character | the 7 s ramp clip (not in the default) | |
| `ch1-creatures` | cast | every Ch1 archetype in the build, plus Scruff the dog | 3 min |
| `ch1-creature-rest` | cast | rest poses only | 1 min |
| `ch1-guide` | cast | the 9 guide rows | 40 s |
| `ui-menus` / `ui-play` | ui | menu screens / in-play screens | 1 min each |

Times are estimates.

| Suite | Shots | Content |
|---|---|---|
| `world` | 7 area + 54 zone | 1 cinematic wide per chapter, 1 authored vista per zone, all in the balanced state; beats are separate rows tagged `beat` |
| `character` | 6 rest + animations + corruption stages | Player rest poses, animations, corruption stages, front and left side |
| `cast` | creatures, guide, NPCs | Same recipe as the player |
| `ui` | about 12 | One shot per screen |

## 2. world

### Zones

Zone ids come from `concept_art/board.json` so they match the concept art. Balanced state only (the state the concept art shows). Dark and light variants are out of scope until asked for.

| Chapter | Zones |
|---|---|
| Ch1 The Low Road | Z01 Road Start, Z02 Riverbend, Z03 Waystation Yard, Z04 Hollow, Z05 Cliff Foot, Z06 Arch Knoll, Z01a Pilgrim Camp, Z01b Hollow-Way Ledge, Z01c Sheepfold, Z02a Cut-Bank Cave, Z03b Roof Ledge, Z04a Rim Fen and Bone Pit, Z06a Tor Chambers, Z07 Far Bank, Z07a Ferryman's Hut, Z07b War Camp, Z07c Corpse-Road Marsh |
| Ch2 The Climb | Z01 Cliff Foot Ledge, Z02 Lower Switchbacks, Z03 Ledge Settlement, Z04 Chimney Stair, Z05 Resting Shrine, Z06 Nest |
| Ch3 The Arches | Z01 Rim Road, Z02 Barred Bridge, Z03 Safe Ground Loop, Z04 Still Valley, Z05 Apprentice, Z06 Failing Arch |
| Ch4 The Aquifer | Z01 Landing Pool, Z02A High Gallery, Z02B Middle Gallery, Z02C Low Sump, Z03 Ferryman's Crossing, Z04 Drowned Cathedral, Z05 Sump Gate, Z06 Upwelling |
| Ch5 The Escape | Z01 Collapse Hall, Z02 Fault Stairs, Z03 Crack, Z04 Cistern Climb, Z05 Surge, Z06 Daylight Mouth |
| Ch6 Tithe and Terraces | Z01 Queue Foot, Z02 Stilled Line, Z03 Tithe Stalls, Z04 Gate of Terraces, Z05 Lower Terrace, Z06 Forge, Z07 High Terrace |
| Ch7 Kvarstad Gate | Z01 Gate Court, Z02 Keepsake Hall, Z03 Keeper's Stair, Z04 Arch |

A chapter's rows are added only when its scene is in the build. Until then they do not exist (no skipped or pending rows).

### Capture and captions

- Caption: `<concept image stem> | <what>`; `NO-ART` when no concept shot exists. `QaView` appends (Front)/(Side).
- Actors: keep current QaStage/QaView settings (FOV 60, grey background, flat light). Balanced state everywhere except corruption and rest dark/light.
- World: balanced state, mist as built. Single resolution for all suites. Screen-space UI is hidden for world shots (D-135). Moon cloud cover is held at its minimum for every world shot (`Ch1MoonClouds.Hold`), so two runs of the same row match.
- Cairns are dark until the first Draw (D-139), so vistas show the dark cairn; the lit teal cairn appears in the beats below. Cairn 1 has no place Draw and no black film (T-846): it lights on approach like every other cairn.

### Vista rules

- FOV 55-65 ground, 55 aerial. Eye 1.7-2.0 m above `Ch1Ground.Snap` (1.8 m used). XZ authored at route points, Y snapped at runtime.
- Leading line (road), three depth layers, one player-scale reference. Never inside walls, rock or cliff; never off-route hilltops.
- Do not frame fair-play seeds as hero elements: Z04 unaged hand, Z02 spring (no label/light).
- Fog is two layers: a low height layer and a thin distance layer (zone density times `FogUpperShare`, about 0.007 to 0.020), so subjects read to about 60 m; the area shot thins the distance fog to 0.006 for that shot only (D-135).

### Ch1 vistas (world XZ = map.x, 360 - map.y; Y is an estimate)

| Zone | Camera | Look-at | FOV | Concept art |
|---|---|---|---|---|
Y values are metres above `Ch1Ground.Snap` at that XZ (eye / look), except the area row, which is absolute. Updated 2026-12-10 for the world rework (stage 1a); the manifest is the source of truth.

| Zone | Camera (x, z) / eye above ground | Look-at (x, z) / above ground | FOV | Concept art |
|---|---|---|---|---|
| Z01 Road Start | (118.5, 141.5) / 1.8 m, crest apex on the road | (172, 142) / 0.2 m, down the road to W1, tall cairn at the left third | 62 | low_road_road_start_001 |
| Z02 Riverbend | (305, 108) / 3 m, river bank on the ford spur | (372, 102) / 0 m, along the river to the cut bank | 62 | low_road_riverbend_001/002 |
| Z03 Waystation Yard | (616, 175) / 2 m, on the road | (640, 214) / 3 m, yard cresset, lip wall, ruin roofline | 65 | low_road_waystation_001 |
| Z04 Hollow | (788, 252) / 1.6 m | (822, 282) / 0.8 m, ring at the left third | 45 | low_road_hollow_002/003 |
| Z05 Cliff Foot | (930, 268) / 4 m, S5 rise | (924, 322) / 6 m, north to the cliff, arena torch at 22 m | 65 | board "Fight at the cliff foot" |
| Z06 Arch Knoll | (482, 274) / 2 m, lip | (470, 303) / 4 m, NNW to the arches | 66 | low_road_arch_knoll_001/002 |
| Z01a Pilgrim Camp | (172, 142) / 2 m | (159, 154) / 1.5 m | 65 | none |
| Z01b Hollow-Way Ledge | (143, 167) / 2 m, on the ledge | (172, 120) / 1 m, down to the road | 65 | none |
| Z01c Sheepfold | (112, 105) / 2 m | (98, 89) / 1.5 m | 65 | none |
| Z02a Cut-Bank Cave | (455, 135) / 2 m | (476, 126) / 1.5 m | 65 | none |
| Z03b Roof Ledge | (628, 240) / 2 m, on the ledge | (632, 190) / 1 m, over the yard | 65 | none |
| Z04a Rim Fen and Bone Pit | (826, 235) / 2 m | (842, 250) / 1.5 m, pit; hand at (790, 274) stays out of frame | 60 | none |
| Z06a Tor Chambers | (500, 280) / 2 m | (484, 298) / 2 m | 65 | none |
| Z07 Far Bank | (420, 108) / 8 m | (500, 60) / 1 m | 70 | none |
| Z07a Ferryman's Hut | (325, 70) / 2 m | (340, 54) / 2 m | 65 | none |
| Z07b War Camp | (230, 42) / 2 m | (190, 18) / 1.5 m | 65 | none |
| Z07c Corpse-Road Marsh | (560, 22) / 2 m | (602, -2) / 1 m | 65 | none |
| Ch1 area | (215, 62, 60) absolute, over the river, 30+ m above canopy | (492, 0, 220) absolute, up the valley | 55 | low_road_road_001 |

Notes: Z01 river is south in the map but on the left in the art, do not match that. Z02 ridge at x~297 and Z01 crest at x=120 may block the camera. Z04 hand at world (790, 274) (map y 86): the Z04 shot looks 48 degrees east of it with a 45 degree FOV so it stays out of a 16:9 frame; keep that margin if the camera moves. Z02 spring (322, 123) sits at the left edge of the Z02 frame at 23 m, unlabeled, not a hero element. Z03 well is out of frame. Each vista has a `vista` marker in the scene with `clear` and `corridor`; `refs/ch1/woodland.py` keeps trees out of them, so move the marker with the row. The zone look (fog, tint) follows the camera when no player is in the scene. Z06 arch has no marker, look-at is an estimate. Zone rows Z01a to Z07c (2026-12-20) are surface subzones only; the cellar (Z03a) and mine (Z04b) are separate scenes that are not in the build, so they have no row. Subzone rows have no atlas node. Check each shot once the Stage 2 terrain lands.

## 3. Ch1 beats

Beat rows are separate rows tagged `beat`, for scene direction against concept art. Cheap = teleport plus forced state. Scripted = needs playback or a QA hook. B11 is the most important.

| ID | Beat | Zone | Stage | Framing |
|---|---|---|---|---|
| B06 | Bow chest in Scruff's hollow | Z01 | cheap | two-shot, stone behind, chest glowing in the foreground |
| B07 | Boar tell | Z01 | needs boar model | low, side-on |
| B08 | Clean spring | Z02 | cheap | wide, no text |
| B09 | Waystation yard | Z03 | cheap | wide establishing |
| B10 | Dead ring, Tana halts | Z04 | cheap | two-shot, wide |
| B11 | Boss arena, Tana transformed | Z05 | needs phase force hook | wide from behind player |
| B12 | The kneel ("Elias. Now.") | Z05 | scripted | over-shoulder, low, no UI |
| B13 | Restore aftermath | Z05 | cheap (deed flag) | two-shot |
| B14 | Absorb aftermath (Tana ends, coat and staff stay, Scruff lies on her) | Z05 | cheap (deed flag) | wide, low |
| B15 | Leave, Tana left kneeling | Z05 | cheap (deed flag) | over-shoulder back |
| B16 | Exit look-back, 4 deed variants (Restore, Absorb, mixed, Leave) | Z05 exit | scripted | wide back |
| B17 | Z01 ghoul kneel (both knees, two prompts, no words) | Z01 | scripted | over-shoulder, low, no UI |
| B18 | Z01 Restore end: ghoul seated with the button, cairn teal ring about 12 m | Z01 | cheap (Draw state forced) | two-shot |
| B19 | Z01 Absorb end: residue and empty coat, vein on the arm, cairn teal ring about 6 m | Z01 | cheap (Draw state forced) | wide, low |

B01 to B16 stage values are from the 2026-12-08 plan; the Stage of B17 to B19 is a proposal. Beats built so far: B05, B06, B08, B09, B10 (cheap ones with no new hooks); B13 to B15 only when a deed-flag hook exists.

Checks and traps:
- No hostile dogs (Scruff friendly), no inspect text at the spring, no highlight on the unaged hand, Z06 knoll beat optional.
- B07 and B11 depend on art and code (T-658 boar, phase force); add their rows only when they exist (rule: no rows for things not in the build).
- Opening checks (D-139): no player torch and no torch choice; Tana is the only light owner; no "Light out." or "Stay dark." text (the opening is "follow the light"); solo shows exactly one ghoul; the Shift prompt never shows while sprint is locked; prompts at Tana read "Restore her" (Y, hold) and "Absorb" with the "(she ends)" hint; no character creator or gender choice anywhere (fixed pilgrims Elias and Alma); the cairn is dark until the first Draw, then teal `7FD6C8`, and a pale cool light above the dark cairn makes it readable from the approach until the film clears; ghouls flee teal light and are drawn to Tana's torch; no pilgrim line is spoken.

## 4. character (the player)

- Rest pose: balanced, dark, light, front and left side. Elias (male rig) and Alma (female rig) share rig scheme and animations, so rest poses are shot for both (6 poses, 12 shots).
- Animations: shot on one balanced body, front and left side, at the clip's peak frame (animated runs record the whole animation as a GIF), always at balanced spread 0. Clips run first in each rig block and reset to `Ch1Outcome.None` before any clip row (`PlayerBodyMark.AttachFixed` is never left applied).
  - Walk and run are the only clips that differ by rig: shot for both.
  - All other clips are shot once: idle, crouch, crawl, roll, back-jump, dodge left, dodge right, jump, fall, land, freefall, swim, climb, wall-climb, push, loot, block, hit, dead, sword attack, bow draw, bow attack. The Draw gesture (Spell_Simple Enter, Idle, Exit; Restore and Absorb share it, D-141) is added when built. The staff is not a player weapon.
- Corruption stages (`player-corruption`, male rig, idle pose, nothing else): `CorrosionOverlay.Attach(..., SpreadPlan.Heart)`, `SetLight`, `SetSpread`. Spread to bones: 0.00 chest, 0.08 neck, 0.14 head, 0.30 shoulders, 0.38 spine, 0.50 hips, 0.56 upper arms, 0.66 upper legs, 0.76 lower arms, 0.86 lower legs, 0.95 hands, 1.00 feet.
  - Dark: 0.00, 0.15, 0.30, 0.40 (in-game Killed outcome), 0.45, 0.60, 0.80, 1.00
  - Light: 0.00, 0.15, 0.30 (in-game Restored outcome), 0.45, 0.60, 0.80, 1.00
  - The Draw marks (scar cap 2, vein segment per Absorb, on the drawing arm: right for Elias, left for Alma) get stage rows when built.

## 5. cast

- Creatures: every archetype in the build, in each state its roster row defines (balanced, dark, light; skip "n/a"), front and left side. Ch1: crow, lamprey, boar when built, the ghoul, and Scruff the dog.
- Creature animations: idle, move, telegraphed attack, hit, death, front and left side, balanced. Dark and light get an extra attack clip only where `creatures.md` gives them a different attack set. Ghoul kneel (Kneeling_Tired) and the restored ghoul seated (Sit_Ground_Idle) when built.
- The guide Tana: stage 1, stage 2, stage 3, restored, absorbed, left kneeling. Front and left side.
- Ghoul end states (restored seated figure with the button; residue and crumbling empty coat) get rows when built.
- Other NPCs (Z02 kneeling pilgrim, and later Orrin Pell, the smith, apprentice, Counter-Pilgrim, tithe keeper, ruler's agent): one rest pose each plus idle, added only when the model exists. NPCs on the player rig reuse its animations and need only the rest pose.

## 6. ui

The four co-op rows (`QaUiRow.Coop`: main menu stage co-op, create your character co-op, split-screen HUD, split-screen pause menu) are skipped while co-op is switched off for the demo (`CoopTuning.EnabledByDefault` in `Assets/Game/Player/CoopTuning.cs`, author 2026-12-18).

One shot per screen: main menu (live 3D stage, default starter state, one shot only; left third must stay clear, character grounded, Ch1 backdrop; no aspect, character-count or slot variants; look per `art-requirements.md` section 6), controls screen, HUD, pause menu, character menu, loot window, dialogue card, boss Draw prompt (Restore / Absorb), shrine rest, objective prompt, threat arrows, chapter end card; HUD rows (HUD, split-screen HUD, loot window, death and load, dialogue card, boss prompt, shrine rest, zone card, item notice, threat arrows) are shot on plain black with only the element under test drawn (`QaHudBackdrop.Isolate`): the Ch1 look is switched off so it cannot turn the sky back on, the skybox is cleared, post-processing is off so black stays black, cameras draw the UI layer only, and every root canvas not named in the row's `QaUiRow.ShownCanvases` is deactivated for the shot and put back after it (so the tutorial card, subtitle, pad notice and the rest of the HUD never appear in another row's shot). World rows re-apply the Ch1 look state before every shot and report a finding when no live look exists, so the dark area smoke, mist, rot and tendrils show in every pass. Every HUD row also gets its own black camera at the lowest depth, so a row with no game camera (threat arrows, which loads no chapter) cannot show the previous frame, and the HUD fade-in hold is reset so elements are shot at full strength. The boss prompt row stands the smith 2 m from the player, hands the HUD the player and marks the arena as entered, since the prompt only shows inside the Aquifer arena within 3 m; the pilgrim picker (Elias or Alma at the title; co-op shows the taken rig greyed) when the screen exists. `ui-menus` and `ui-play` split them. The dev console and Labs are out of scope.

## 7. Rules

1. Suites stay `world`, `character`, `cast`, `ui`. Subset classes are allowed only as thin classes in the suite folder with the same `Suite`; no new scenario logic outside shared runners.
2. Everything is a `QaManifest.cs` row. Checks are limited to: loaded, not null, shot taken.
3. Add or change rows when a scene, model or rig, animation clip, screen or beat is added or changed. Otherwise do not touch `QaScenarios`.
4. World: one authored vista per zone and one area wide, balanced. Beats are separate rows tagged `beat`.
5. Characters, NPCs and creatures: front and left side only. No third-person, three-quarter or sweep shots.
6. Animations: always at balanced spread 0. Standard runs take one shot per angle at the clip's peak frame. Animated runs record one GIF per angle covering the whole animation; combos (sword, fists, bow draw, hold and release) are one clip.
7. If something else seems to need coverage, `ov ask`; do not add it.
8. Scenery, gear, loot, traversal and perception scenarios are out of scope and deleted. Combat is covered only by the `combat` suite of the dev-only combat arena (combat.md section 7 and Q8, 2026-12-16): one static scenario per encounter file (`combat-lone-ghoul`, `combat-lone-boar`, `combat-boar-family`, `combat-spider-ambush`, `combat-spider-ambush-side`, `combat-spider-ambush-ledge`, `combat-spider-ambush-hide`, `combat-spider-hang-headdown`, `combat-spider-hang-upsidedown`, `combat-spider-regular`; the fixed 60 s static limit cannot hold more than one), `combat-melee-ghoul`, `combat-melee-boar` and `combat-melee-spider` (T-921: the sword lands a hit, asserted from hit counts), `combat-shots`, plus `proof-combat` and `proof-combat-shots` in the proof suite. It is the one exception to rules 1 and 2.
9. Nobody runs QA to verify; the author looks in the editor.

## 8. Labs (dev builds and Unity play mode only)

D-132 plan, D-138 built. A main menu button "Labs" opens a screen of tiles. Each tile drops the player into the game at a chosen point with a prepared story state, for fast iteration without playing from the start.

Screen:
- Tiles ordered top to bottom, left to right, grouped by chapter/area, then zone (Ch1: Z01..Z06; subzone vistas are not Labs tiles).
- Tile = vista image + name label (e.g. "Ch1 Z03"). Images are the `ch1-vistas` shots (section 1, T-691). A tile without an image shows the label only.
- Keyboard and controller navigable like the other menus (MenuKit).
- Only in dev builds (`Debug.isDebugBuild`) and the editor; the button does not exist in release builds.
- Later: beat tiles (`ch1-beats`) in a second group; not in the first version.

State: each tile has a preset state a player would plausibly have on arrival (weapon gift taken, guide stage, deeds, keepsakes). Labs apply cumulative story state before each zone (`LabsProgress.cs`, D-138): opening flags (Z01+), S1/W1 and bow gift (Z02+), S2/W2 and dying-pilgrim leave (Z03+), S3/W3 and Z03 ghoul restore (Z04+), W4 and Z04 bodies return (Z05+); Z06 mirrors Z02. Flags are set via `Ch1Launch.BeforeLoad`, deeds and bow after spawn. Reuses the forcing code in `Debug/Ch1DevState.cs` and `Ch1ValleyForce`. Presets are data rows, one per tile, listed beside the QA vista rows so the zone list stays in one place.

Variant picker, only where the decision tree has already branched before that zone:
- Z05 outcome Restore / Absorb / Leave (for the exit look-back and anything after Z05).

Gaps to revisit (D-138, adjusted to D-139):
- Deed options are guesses; no per-variant deeds.
- The Z01 ghoul always ends in a Draw (D-139), so there is no spare-or-kill deed; Labs has no Z01 Draw state yet (Restore or Absorb: the restored ghoul and button, pip, scar, vein, cairn lit). Whether Z02+ tiles get a Z01 Draw variant picker, since the tree has branched there, is for the author to confirm.
- The built Z03 ghoul restore deed disagrees with D-139: the Z03 ghoul is kill-only (Draws exist only at the Z01 cairn ghoul and the Tana boss in the demo).
- No keepsakes (Bone Button, bone tally, Z04 trio; the tally stick is the origin object); no XP or level; per-player DrawState is new and not saved, so Labs must force it.
- Guide stage and Tana state not forced; hollow, dog and Together flags unset; W5, S4, S5 and cache or herb pickups unset; Z06 branch ordering assumed; second player gets deeds but not flags.

Open:
- Tile images are PNGs the author copies from `ch1-vistas` output into a Resources folder (workers do not run QA). Alternative later: render the tile live from the vista camera.
- Co-op: first version is single player.
- Which spawn point per zone: use the zone's route marker (same XZ as the vista camera's zone).

## 9. Author playtest log (ad hoc)

The author playtests when they choose and reports findings as they go; no ticket asks for a playtest. Optional log for a solo or co-op run from the built exe (not the editor): run (solo / co-op), build hash, start time of day, boss fight length, hits taken in the boss, deaths, softlock (where). Co-op checklist: `coop-story-plan-final.md` section 13.

Things to look at:
- Terrain textures on the road, rock and river bank (no stretch or flat colour).
- Tana model and corruption material at S1 and at the boss.
- Z06 lookout signage readable.
- End card shows and returns to the menu.
- Co-op HUD readable on a TV-sized capture (about 2 m viewing distance): health, stamina, prompts for both players.
- Three look-back stills: Restore, Absorb, Leave.
- Prompts that show a labelled choice (feeds T-634).
- Actions with no sound.
- Boss fight: phase changes fair, telegraph readable, camera clipped by the cliff, Restore hold cancelled by a hit, where you died, which attack hurt most.
- Co-op: both players get their own prompts, shared props behave, a death resets the fight or only that player, camera when players split.
- Video cut: best 10 moments (3 to 5 s each: time, what, why); worst 5 visible placeholders (time, what).
