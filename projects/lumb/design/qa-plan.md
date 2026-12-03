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

One shot per screen: main menu (live 3D stage, default starter state, one shot only; left third must stay clear, character grounded, Ch1 backdrop; no aspect, character-count or slot variants), controls screen, why-do-you-walk card, HUD, pause menu, character menu, loot window, dialogue card, boss restore/kill prompt, shrine rest, objective prompt, chapter end card. The dev console is out of scope.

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
