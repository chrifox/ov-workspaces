# Ch1 zones: The Low Road

Status: current as of 2026-12-20 (terrain and landmarks reworked 2026-12-10; optional zones, cellar, mine and far bank added by D-211 to D-215, see `ch1-zone-briefs.md`)

> **AMENDMENT 2026-12-14 (T-808, author feedback in `archive/design/ch1-feedback-2026-12-14.md`). Wins over any line below that conflicts.**
> - There is no Snett and no Z00. A new game starts on the river bank at the west end of Z01 (spawn about (34,297)), wounded, with no weapons, torch or gear; Player 2 wakes a little way down the river (`spawn-p2`). A worn path runs from the bank up to the road at about (84,226) and on to cairn 1. Both pilgrims spawn at yaw 35, looking up that path toward the road glimpses (T-1030; `Ch1SpawnFacingTests`).
> - The pilgrims came to fish and have never met Tana. No names are spoken at the wake. A fishing rod, a bait tin and two creels lie on the bank as props (marker kind `glimpse`, props `rod`, `bait-tin`, `creel`) with a line on the rod only: "Split cane. The line is still wet." No fishing mechanic.
> - The Tana opening fight, the forced-sprint run, the run obstacles (`run-jump-1`, the tree fall), the pinned-guide crest and the chipped blade are deleted. The Scruff lead (T-807), the dog guide (T-814) and the boss intro (T-815) replace them.
> - Road ruts: the Mud texture has warped, broken, shallow ruts instead of evenly spaced stripes.
> - River, fall pool and cave (2026-12-17, built on branches, not in the game until the author rebuilds the level): the river has a core 0.85 m deep along its centre line and is never deeper, so it is waded everywhere and never swum (swimming starts at 0.9 m, `SwimMotion.EnterDepth`). `unity-tools scene check-water` fails the map if any reach gets that deep. The river-head fall (`fall-river-head`, foot at (870,274.5), a drop of about 22 m off the plateau) lands in a plunge pool centred on (861,274.5), 18 m by 15 m and 2.5 m deep. The pool is the only swim in Ch1. Behind the falling sheet a dry ledge 0.4 m above the pool is the mouth (5 m wide, 3.2 m high) of a cave that runs about 21 m into the hill and bends north to one room. The cave holds one lore find (`find-fall-cave`, `ch1-finds.md`) and nothing else: no gate, no enemy, no Draw. It lies about 170 m south of the road and no route, marker or line points at it.
> - Fishing spots: a set rod on a forked rest stands at the water's edge nearest each wake-up point (`spawn`, `spawn-p2`), with its float over the river core. Player 2 so has their own rod; their creel is `prop-creel-2`. Props only, no fishing mechanic. The wake-up points did not move.
> - Scruff swims where the water is deeper than 0.55 m (the river core and the pool) and wades the rest. After a swim of a second or more he stops on the first dry ground and shakes off (clip `shake_off`).
> - Scruff's place (T-1101): he heels beside the nearest player on the side facing the next goal and sneaks only while that player crouches. No leading ahead, wandering or boar sneak demonstration. Scripted beats still take him away and return him.
> - Scruff's leash (T-1046): on a scripted beat he stays within 16 m of the nearest living player and waits there for any point further off (6 m while heeling). States: Follow, Lead, Wait, Return (left behind, he runs back to 10 m), Vigil, Flee, Swim. Stuck while returning, he replans, then walks back along the player's recent trail. Last resort: beyond the leash with no progress for 10 s he is set down on dry, clear ground with a path to the player, out of every camera's view. Amends T-916 (no position set): only this last resort and the on-load placement beside the player may set his position.
> - Z05 arena (rebuilt 2026-12-12): cliffs close the west and south-west; one 16 m entry from S5 on the west at about (905,82-98); the east exit pass is 18 m at about (1018,52-70); 3 m ridges rim the north and south; arena marker (960,76) radius 30; a landmark spruce at (986,94) for the Scruff fling.


> **AMENDMENT 2026-12-20 (D-211 to D-214, T-967). Wins over any line below that conflicts. Optional areas, depth and the chapter standard.**
> - Rules: optional areas may hold authored enemies and larger rewards; the old "detours add no enemies" rule is dropped. The critical path is completable without any of them, the Z02 road stays enemy-free apart from the two sleeping boars, and optional time is about 9 to 11 min. Every boss and mini-boss is a kneeling Draw target (Restore or Absorb), so each is a corrupted person.
> - Backstory order the areas tell: the war (iron, camps); the plague ends it and the dead outrun the burying; the city quarantines then abandons the sick; the bargain; later pilgrims. The war is forgotten because it was removed, shown only by objects (a cut-out ledger page, a chiselled-off name, missing flags). Plague areas differ: cellar is city policy, mine is who profited, marsh is who was dumped, bone pit is what happened, the seven stones are the later proper burials.
> - Z03a plague cellar under the Z03 waystation (the reference level): a collapsed yard floor or well-shaft ladder, two rooms, a loop out through a cracked cellar wall into the hollow-way. Nailed doors with dated nails, an orderly's ledger that stops mid-routine, a rota board with names scratched out, one cut page. Mini-boss: the orderly, a Shade ghoul; the room is dark and a torch can be snuffed. Rest stone at the exit.
> - Z04b drift mine on the Z04 to Z05 approach, before the arena (the arena stays clear): a loop that opens a gate onto the Z04 rim path. Ghouls in the burial adit among the bodies, web spiders (a webbed doorway) in the web gallery and one ceiling-drop spider with a visible tell at the deep end; the ore gallery is quiet. Mini-boss: the mine steward (`ch1-zone-briefs.md`). Ladders and one ledge climb; a unique weapon variant and a larger essence cache.
> - Z07 far-bank group (Z07a ferryman's hut, Z07b war camp, Z07c corpse-road marsh) across the Z02 river, on map ground extended south: ferryman's hut (a coin jar holding only city-minted coins, a window light visible from the road), war camp (flags removed, a name chiselled off a stone, tally marks by two hands), corpse-road marsh (plank walkway, cart ruts that lead in and not out, peat-preserved dead, a small Still leak). Mini-boss: a marsh walker that moves only in fog. A ghoul among the war camp's field-hospital footing and a boar group in the far-bank woods. Two crossings: the Z02 ford and a plank bridge that can only be dropped from the far side, landing near the Z03 hollow-way. Rest at the hut.
> - Z04a rim fen and bone pit (the unaged hand is never touched or framed); Z01a pilgrim camp in the Z01 windthrow hollow (a sleeping ghoul that wakes if the body is looted, with a visible tell).
> - Small zones (Z01b hollow-way ledge, Z01c sheepfold, Z02a cut-bank cave, Z03b roof ledge, Z06a tor chambers), each with one odd specific detail or cut: hollow-way ledge at about (143,193); Z01 sheepfold (a sheep tally that stops); Z02 cut-bank cave at about (478,228) with a one-way drop and a spider pair; Z03 roof ledge with the scar view and a co-op boost; Z06 tor chambers with the war remnants and the passive-tree shard.
> - Enemy placement (D-215): enemies go where they make sense. Boars in wooded areas and plateaus, spiders in caves and dark hiding holes, ghouls where bodies would be (graveyards, burial pits, camps and wards where people died). The Z01c sheepfold holds a boar, not a spider.
> - Every optional area: a cue visible from the road, a cue at the entrance, then the payoff (no markers or glows; the guide dog reacts); under about 60 s each way; exits 50 to 150 m downstream of the entrance; a rest stone at each anchor; one twist per area; tells visible on approach; per-player rewards; per-player light and camera in caves; enemy count scales by players present when the encounter triggers.
> - Polish bar for every area and chapter: 5 m or more of readable relief, 6 or more prop types in any 40 m of path at 3 scales, one to three light accents, a fog change at every zone border, 3 or more blended ground materials, a distinct sound bed, per-zone budget caps, and the swap test. The cellar must pass it before the mine and the others copy it.

Per-zone geography, beats and shots for Chapter 1. Rules, boss, stones, keepsake lines and co-op rules are in `ch1-plan.md`. The beat sheet for the boss and later zones with exact lines is `coop-story-plan-final.md` section 5 (canonical for lines). Ch2 to Ch7 zones are in `zones.md`.

## How to read this

- Beat types: teach, encounter, deed, shrine, lookout, boss, seed (fair-play seed), card (no-art UI card).
- Shot status uses the board words: approved, draft, needed, rejected. **new** means there is no board entry yet and one must be added.
- Ch1 starts corrupted by darkness (D-253). Deed variants: dark and balanced only. Ch1 has no keep (light) deed by design, so light is shown only by the dev-only state toggle for the fellowship video (D-063). Time of day: no cycle; dark zones are lit by a fixed moon (D-097).
- Distances are scene metres. Ch1 is about 980 m: main path about 18.5 min, optional about 9 to 11 min (D-212; no timed playthrough on record).

## Overview

Zone names are carried by waymark stones, not by an automatic card. Route order: Z01, Z02, Z03, Z04, Z05. Z06 is an optional branch off Z02 that rejoins Z03. Shrines (10 in `ch1.scene.json`): S1, S1b, S2, S2b, S2c, S3, S3b, S3d, S4, S5; the five numbered cairns are the main stops and the rest are sub-cairns (verify spacing against the cairn rule in the full-game level pass). Exit from Z05 to Ch2 The Climb. Main path about 18.5 min; optional about 9 to 11 min (D-212). Detours rejoin the road and may hold authored enemies and larger rewards.

| Zone | Min | Main path | Enemy (purpose, tell, verb) | Optional | Teaches |
|---|---|---|---|---|---|
| Z01 | 4.5 | River wake; Scruff greets and heels to cairn 1; S1 rest and gear; walk with road glimpses; W1 stone; boar | Lone boar roots by the blood trail; tell: snort, scrape, 1.5 s head-low freeze; verb lock-on, dodge, swap | Scruff's hollow (bow, per-player caches); road fork cache | Dodge, block, swap, lock-on |
| Z02 | 3 | Crouch arch; dying pilgrim deed; bloom gate; S2 rest; clean spring | None on the road (D-212); the bank spiders now live in the Z02a cut-bank cave | Two sleeping boars (sneak, shoot or fight; more than 60 m before the spring, out of its sight) | Crouch, sneak, aimed shot |
| Z03 | 4.5 | W2; patrol boar; yard sounder of 3 boars (the one group); S3 rest; reacting pilgrim (Orrin Pell); ruin ghoul | Patrol boar: stealth pass, gap-closer. Sounder: guards the yard, shield and lock-on cycling, co-op adds exactly one. Ruin ghoul: lured by a burning torch, shoot the torch to snuff it; kill only, no kneel | Waystation interior (boots, ledger), hearth holdout | Pick-off, swap under pressure |
| Z04 | 2.5 | Near-silence ring (music keeps playing and dips to 0.35 at the ring, bed is the room tone or a quiet AmbTone; see ch1-plan.md Audio rules); 3-body Remembrance deed; Scruff halts and looks at the ring (guide turn, T-807); one lone edge ghoul | Edge ghoul breaks the silence; shield timing plus bow kiting (first cut if time runs short: count becomes 7) | none | Remembrance |
| Z05 | 4 | S5 rest and one lit torch at the arena edge (no explanation of who lit it); boss; look-back | Tana | none | Exam |
| Z06 | +4 | Branch from Z02 | One spider guard (`X-Z06-knoll`) | Lookout, knoll chest | Mastery |

## Z01 Road start

- Lone boar `E-Z01-boar` (T-925): it used to spawn awake only after the W1 flag, once a one-point on-screen test (40 m) said it was unseen, so it popped in within 14 m of the player when the camera turned or it cleared cover. Rule: every encounter exists, and the lone boar sleeps, from zone activation (`SpawnAheadMeters` 80 m before the zone outline), long before it can be seen; nothing spawns on a flag or on camera view. The W1 flag only wakes it (`EnemyBrain.Wake`) so it roots by the blood trail. After a rest it respawns asleep, or awake if W1 is already set. EditMode: `Ch1BoarEncounterTests`.

- Entry: the river bank, spawn marker `spawn` at about (34,297). Exit: link to Z02 at about (198,224).
- Geography: moraine. Four drumlin rolls of 2 to 4 m (the blind crest at x118, a north roll, a south roll, and the hollow-way roll at x about 208). A 3 to 4 m erratic stands by the road before S1 and a tall cairn marks S1. The road is cut 2 m deep through the x 208 roll (hollow way). A drystone wall runs through the south forest.
- Shrine: S1 at the opening cairn, about (130,226).
- Variants: dark and balanced. S1 has no black film (T-846).

| # | Beat | What happens | Shot | Status |
|---|---|---|---|---|
| 1 | Card | Chapter card over black, no scream: wind, a coal ticking, Scruff breathing. No lore, no start menu | Chapter card (`low_road_area`) | approved |
| 5 | Shrine | S1, first rest, with the sword and shield leaning on the cairn (D-182). No Draw and no speech; beats in `coop-story-plan-final.md` section 5 rows 16-20. Scruff heels beside the player | Waymark shrine (`low_road_shrine_002`) | approved |
| 5b | Teach: inventory and equipment | Equipping the bow is a single toast after the walk resumes; journal cards wait for S2 | Inventory and gear (UI concept shot) | new |
| 5c | Waymark W1 | The first waymark stone at (175,214). The bow and its arrows are in the hidden chest in Scruff's hollow, about 4 m from the lean-to (letter on the mat, torch beside the mat; a "Filleting knife" dagger lies by the fishing basket at the start; D-175). The chest shows the standard loot glow and nothing is picked up automatically: each player opens it with Interact and takes their own bow (T-847). W1 carries the zone name, arrows and metres to the previous and next stone, and its readable face turns to the road. Stones replace the automatic zone cards | Waymark stone | new |
| 6 | Teach: move | Wide, safe road to learn movement, lock-on and stamina | Road start (`low_road_road_start_001`) | approved |

Road glimpses on the way: cart, boot ("One boot, a woman's. The lace is still tied. Scruff whines at it.", the first sign of Tana, about 85 m from the river wake), banner. The lone wild boar is the last beat of Z01 (60 to 90 s of silence after the S1 rest, then the boar; lock-on prompt exists). Hollow (optional, off the road after the first rest): Scruff stops at the treeline, looks back and whines, gives up after 8 s, no glow, no marker; layout pulls the player instead: a trodden track leaves the road toward it, a broken fence line stands across its approach, a pale dead tree marks its mouth, and a ledge rock above the road at about (143,193) gives a view down onto the road; contents and lines in `coop-story-plan-final.md` section 5 row 21.

Open: the dying pilgrim's token needs one prop design with the keepsakes list.


## Z02 Riverbend

- Entry: from Z01 at (253,221). Exit: link to Z03 at (513,199); optional branch to Z06 at (490,100).
- Geography: meander. The road descends about 3 m over about 35 m from the hollow-way roll to the floodplain, runs 15 to 25 m north of the river, then climbs the terrace shoulder (terrace about 1.5 m, 28 to 36 m back from the river) toward Z03. The outer bend at about (478,228) has a 2 to 3 m cut bank, the inner bank a gentle gravel bar. The river is 13 m wide: a shelf about 0.4 m deep with a core 0.85 m deep along the centre line, wadable everywhere. Optional ford: a spur leaves the road near (300,231), crosses a straight reach on a 13 m cobble bar (stones, 0.3 to 0.5 m deep on the shelf, 0.85 m in the core) at about (308,262) and ends on the far bank at about (315,281), which looks back at the spring.
- Shrine: S2 (345,226).
- Variants: dark and balanced. Dark: black growth on the bank and the water dark. Balanced: dull river, the same spring (reads clean).
- River lampreys (T-1166, T-1217): four, not mandatory. Chapter 1 starts corrupted by darkness, so they are hostile and lunge at waders and people on the bank until the restored valley has been shown; then they are harmless eels. They sit at map (300,264) and (316,261) either side of the ford's cobble bar, and (420,241) and (466,227) at the bend. They appear with Z02 and return after a rest. Rules: `creatures.md`.

| # | Beat | What happens | Shot | Status |
|---|---|---|---|---|
| 1 | Teach | Forest closes in, first quiet stretch | Riverbend (`low_road_riverbend_001`) | approved |
| 2 | Seed: spring (reads clean) | A clean spring at marker (322,237), moved toward the road to at most 6 m from the road centre line (`Ch1SpringLayout.SpringRoadOffset`) so it sits at the road edge, in plain sight. A leak of the Still (D-047 light is stasis, D-090 ice look), not clean water and not a blessing (D-062, D-121): liquid but glass-still with a thin pale ice rim, no trickle or birds while the river murmurs, black growth stops in a ring a pace from the basin, cress evenly green. No inspect text, no stone line, no cause stated. The river runs 15 to 25 m south of the road along Z02 so it can be seen and heard, and its water is dark, so the contrast needs no line. Z04 unaged hand is the second leak | Clean spring (board name) | approved (`riverbend`) |
| 2b | Teach: weak point | Bloom gate at marker `bloom-gate-z02` (about (310,230)) across the main road, wall width = road width + 1.5 m shoulder each side. Within 15 m of an unbroken bloom the prompt "The pale bloom holds the growth together. Strike it or shoot it." shows; any damage to the pale bloom opens the gate: `Cue.BloomOpen` plays, the collider drops at once and the spikes wither over 2.5 s. The lesson completes when the bloom breaks. An open gate on load shows the withered state silently | none | new |
| 2a | River sound | The river bed (`amb_river`) fades in with distance from 95 m and is full at 14 m. | none | new |
| 3 | Shrine | S2 | Waymark shrine, second use | approved (reuse S1 art) |
| 3a | Teach: sneak | Two sleeping boars 3 to 4 m off the road, marker `E-Z02-sneak` (ambush) at x about 262 or less (more than 60 m from the spring and out of its sight). Crouching (1.5 m) passes unnoticed, walking (3 m) or sprinting (4.5 m) wakes them. The Sneak prompt shows within 22 m and completes 8 m past them. If they wake they give up at the leash radius and the prompt re-shows on the next approach. Scruff (T-916): inside the 22 m radius and before the player is within `EnemyTuning.HuntWakeRadius` (10 m) of the boars, Scruff walks ahead crouched (`DogStage.Sneak`, `DogTuning.SneakSpeed`) to `ScruffSneakBeat.HoldMargin` (3 m) outside wake range and holds; the Crouch prompt ignores the pilgrim card, dialogue and subtitle once the player is within wake range + `PromptMargin` (6 m). The beat ends once the Sneak lesson is reported or skipped (`RoadLessons.IsResolved`) and never runs again. Scruff pace (T-916): `DogTuning.WalkSpeed` and `RunSpeed` are `PaceOfPlayer` (0.95) of the player's walk and sprint speed; when ahead he slows to a stop across `LeashSlowBand` (4 m) before `ScruffTuning.LeashDistance` (16 m), capped to the player's speed; leash recovery walks; his position is set only by the T-1046 last resort and the on-load placement | Sleeping creatures beside the road | new |
| 5 | Branch | Path forks to the arch knoll (Z06) | none | none needed |
| 8 | Deed: dying pilgrim | At the roadside, left of the road, at about (231,217), after the first waymark stone, so the two moments stay separate. Not a Draw target (no power, no cost). Within 3.5 m (hidden past 4 m) each player sees, per player, his lines one at a time as a grey-white subtitle with a carved dash, no plate, 20 px, distinct from the guide's (`PilgrimLines`): "Water. Please.", "Don't leave me cold.", "It was hers. Keep it warm.", "Take it. Someone should."; once the token is gone only "Water. Please." and "Stay. Only a while.". Under it a prompt row with active-device glyphs (`Interface/Option1..3`: keys 1, 2, 3 or d-pad left, up, right): Sit with him (return: hold about 8 s, kneel animation, stand when leaving), Take the token (change; slot hidden once taken), Walk on (skip). Killing him with a weapon or arrow is unchanged (change, the same lean as taking the token; 1 health, struck only while still dying; Orrin Pell reads it as a kill). No narration card. The token is a stat-less keepsake (D-063). Orrin Pell reacts in Z03 | Dying pilgrim at the roadside | approved (`road-start` beat 3, 3a) |
| 9 | Teach: crouch | At the sleeping boars, marker `E-Z02-sneak` at (260,218). The Crouch prompt (key only) shows within 22 m and completes 8 m past them without waking them. The low arch and its lintel are removed (T-744); its spot at about (223,222.5) is the road fork marker `fork-z01-road`, and the cache `cache-arch` stays beside it. Crouch only: crawl is not in the game. Slide is removed (Ctrl stays Crouch) | none | new |

No mandatory enemy in Z02 (marker `E-Z02` removed). Open: the board has no combat shot for the first fight; decide whether the Combat QA scenario is enough.

## Z03 Waystation yard

- Entry: from Z02 at (513,199); also from Z06 at (549,104). Exit: link to Z04 at (738,147).
- Geography: a rock hillock 6 to 8 m above the yard with a gentle west stoss ramp and a 3 to 3.5 m lee face broken by offsets, facing south. The ruined house stands on a flat terrace at the foot of the lee face, the yard floor 1.5 to 2 m below it; a drystone wall runs along the terrace lip. The road reaches the yard through a 1.5 m hollow way cut across a low bank at x about 565. A ledge rock under the lee face is the roof detour: it looks east to the Z05 scar. An iron cresset (fire basket on a post, no lanterns per D-057) burns at the well and a second at the yard lip, black vines on the ruin and the well.
- Shrine: S3 (596,200).
- Variants: dark and balanced. This zone is overtaken by dark in both (tag dark-overtaken); the dark variant adds more black growth and extrusions (D-050 overlay).

| # | Beat | What happens | Shot | Status |
|---|---|---|---|---|
| 1 | Teach | First sense of loss: a stone rest-house and well swallowed by black growth | Waystation outside (`low_road_waystation_001`) | approved |
| 2 | Shrine | S3 at the yard edge (scripted silent rest at the ring rim) | Waymark shrine | approved |
| 3 | Encounter | Patrol boar route near (540,225) (marker `E-Z03-patrol`); well yard (700,212) is a 3-boar sounder (`E-Z03-well`); ruin (648,152) is one ghoul plus a shootable torch (`E-Z03-ruin`) | Combat scenario | see Open |
| 4 | Seed: reacting pilgrim | Orrin Pell at the ruin (626,134) reacts to what the player did at the dying pilgrim (lines: `coop-story-plan-final.md` section 5, Orrin Pell). In the build he is a stand-in: the tinted female player rig with a flat cloak slab (debug label `ReactingPilgrim: NpcCloak`); he needs his own model | Pilgrim at the ruin | new |
| 5 | Lore | Inside: bedrolls left in a hurry, a neat row of boots, scratched dates, "Keep going. It is not far." | Waystation inside (`low_road_waystation_002`) | approved |

Open: the board has no combat shot for the Z03 fights.

## Z04 Hollow (dead ring)

- Entry: from Z03 at (774,129). Exit: link to Z05 at (905,88).
- Geography: a true bowl, floor 3.5 m below the rim, rim lip 1.5 m above the surround, 20 to 25 degree walls, flat floor about 30 m across. The road climbs about 4 m over the last 60 m to the rim, then descends into the bowl so the ring reads at once.
- Shrine: none inside the ring; S3d sits east of it. S5 sits in Z05.
- Variants: dark and balanced. Balanced: the dead lie among stone waymarks and keepsakes, calm. Dark: black film over the ring.
- Grave markers (`Ch1GraveMarkers`): seven leaning tombstones (`Ch1Tombstone`, the model also used on the main menu) ring the dead at 12.8 to 15.2 m from the ring centre (800,78), more than 20 m from the road, each facing the centre with an earth or moss mound in front, 0.5 to 0.7 m showing and 0.3 m sunk, lean 5 to 15 degrees, not solid so Scruff and the edge ghoul are never blocked; three plank stakes with a hung boot or rag stand at 16.5 m.

| # | Beat | What happens | Shot | Status |
|---|---|---|---|---|
| 1 | Teach | Ring of earlier pilgrims, lying among stone waymarks and small objects. Three remains on markers `body-1..3`, each with its keepsake prop beside the hand (Bootlace, a 12 cm coiled cord mesh built in code; Whistle; Wooden horse), glowing while that player is undecided. Interact (Kneel, opens within 3 m, closes past 3.5 m) opens one prompt row with device glyphs: Take it (prop hidden for that player, `PickupKeepsake`), Lay it back (prop set on the chest, `StoneScratch`), Leave (soft cue only); deeds `ch1-z04-body-N` with options `take`, `return`, `leave`, unchanged. The unaged hand body is not one of the three | Hollow, dead ring (`low_road_hollow_002`) | approved (check it shows the stone marks) |
| 2 | Guide halt | Scruff stays at the player's side (T-1101); the halt is at marker `guide-halt` (800,104), facing the ring | none | new |
| 3 | Seed: unaged hand | One of the dead, at (790,86), has a hand with no age or decay. Reads as peaceful (D-062). Never inspected or touched | Unaged hand, close | approved (`hollow`) |
| 4 | Lookout | None here | none | none |
| 5 | Guide turn | Scruff halts among the dead at (800,104) and looks at the ring (T-807). After the halt Scruff walks to the nearest body the nearest player has not decided, sits 1.5 m from it and moves on when it is decided or that player is 25 m away (`ScruffRingVisit`), then returns to the player's side and the route runs on to Z05; the route ends at the boss arena (960,76). The ring has one waymark stone, W4 at (770.4,125.9); W4b is removed (T-746) | Guide stage 3 in the ring | new |

## Z05 Cliff foot (guide boss)

- Entry: from Z04 at (905,88). Exit: to Ch2 The Climb at (1047,56).
- Geography: tiered bedrock cliff about 20 m (7 m face, ledge, 11.5 m face) round the north and east of the arena, broken by a gully about 30 m wide on the west side where the scar runs, with a talus apron at 35 degrees at its mouth and boulders at the foot. The road climbs to S5 with one short switchback.
- Shrine: S5 (930,96), close before the boss.
- Variants (the deed): dark, balanced (restore), leave. Absorb gives dark, restore gives balanced, leave leaves the valley in its starting look. No light state in Ch1 (D-063).
- Starting look (D-253): the valley and river look corrupted by darkness from the first frame (river darkness 0.5, 25 black growths, between neutral and dark; the player stays neutral). Restore lifts it (no dark water, no growth), dark goes further (river darkness 1, 70 growths including the starting ones). Growth stays 1.5 m off path edges and 3 m from markers.

| # | Beat | What happens | Shot | Status |
|---|---|---|---|---|
| 1 | Shrine | S5 before the boss | Waymark shrine, dark and balanced | approved (reuse) |
| 2 | Boss | Fight at the cliff foot, three phases, one body at three stages, arena (960,76); details in `ch1-plan.md` | Fight at the cliff foot | approved (`guide`) |
| 3 | Deed: restore | Guide on one knee. The black drains into the ground (the Ch1 black sinks upslope and surfaces in Ch4 as a dark seep, D-065). Pale scarred arm, clear eyes | Restored | approved (`guide`) |
| 4 | Deed: absorb | Land stays dark. Vein on the arm, dim eyes, slight shadow | Fallen | approved (`guide`) |
| 5 | Deed: leave | The guide is left kneeling at the cliff foot, no mark, no ability | Left kneeling (leave) | approved (`guide`) |
| 6 | Exit look-back | At the exit the player turns and sees the valley in its new state (D-063); full spec in `coop-story-plan-final.md` section 5 row 29. Tana and the world answer in their own words about what each player's deeds did. Once seen, the outcome look is saved (quest flag `ch1.lookback.seen`) and reapplied when the chapter loads; before that a reload shows the chapter's starting look | Exit look-back, three states | new |

The look-back is short and local; the full payoff view is the first Ch2 switchback (D-062, see `ch2-climb.md`). Both are kept.

## Z06 Arch knoll (optional)

- Entry: from Z02 at (490,100). Exit: to Z03 at (549,104).
- Geography: a 6.5 m knoll ridge about 40 m long running north to south, gentler east flank (about 25 degrees) and steeper west flank (about 35 degrees); the obelisk, a tor of three erratic blocks and the lookout sit on the crest. A spur climbs the east flank with one switchback to the lookout lip. The arch silhouette stands at the lookout. Arches and Kvarstad glow are the view; fog sits below this zone.
- Shrine: S4 (520,60). Lookout L-arches (482,46).
- Variants: balanced and dark. The arches are the same in both.

| # | Beat | What happens | Shot | Status |
|---|---|---|---|---|
| 1 | Teach | A knoll with a stone arch off the main path | Arch knoll (`low_road_arch_knoll_001`) | approved |
| 2 | Encounter | One spider guard (`X-Z06-knoll`); the stag and the deer were cut (T-901); the knoll chest is optional | Combat scenario | see Open |
| 3 | Shrine | S4 | Waymark shrine | approved (reuse) |
| 4 | Lookout | A view forward to the Ch3 arches, about 650 m north-north-west, plus the faint Kvarstad glow on the horizon | Lookout: the arches ahead (`low_road_arch_knoll_002`) | approved |

## Table encounter groups (T-901)

T-962 retired `Ch1ExtraEncounters`: every fight is now a scene marker and the zone ramp is Z01 1, Z02 0 (two sleeping boars, avoidable), Z03 8, Z04 7, Z05 8 main-road bodies, with Z03 under 35 percent; the Z04 quiet ring (30 m around `remains-ring` and `guide-halt`) holds no enemy and no cairn, and cairn `S3c` is gone (`S3d` sits east of the ring, `S4b` was removed). The Z06 guard is the marker `E-Z06-knoll`. The text below records the retired table. The Z02 bank spiders and ford ghoul were removed 2026-12-20 because D-212 keeps the Z02 road enemy-free: the spiders belong to the Z02a cut-bank cave (`E-Z02-cutbank`) and the ghoul to the Z07 far-bank camp (D-215). One scripted exception: taking both the spade note and the spade raises a single ghoul at the Z02 spade grave (T-962), placed from existing anchor markers plus a map offset, 15 to 25 m off the main road (Z06 is off the road), aggro 14 to 20, within 60 m of a cairn, 30 m or more from S1 to S5 and the secrets, ghouls 25 m or more from any cairn. They respawn on rest and each body pays one first-kill award. The Z06 stag and the deer are cut.

| Group | Zone | Bodies | Purpose | Tell | Verb |
|---|---|---|---|---|---|
| `X-Z03-stones` | Z03 | 1 spider | One spider on the ruin approach before the yard groups | Dead brush and a pale web strung between two cairn stones | Leave it, or dodge its leap and answer the recovery |
| `X-Z03-well` | Z03 | 2 ghouls | Two ghouls west of the well make the player choose which to pull | Wet footprints in and out of the dry well yard | Pull one with a shot, finish it, take the second |
| `X-Z04-hand` | Z04 | 1 spider | A spider over the preserved hand: Z04 loot is watched | A web hanging over the clearing with a bundle in it | Approach from the side the web does not cover, fight it in the open |
| `X-Z06-knoll` | Z06 | 1 spider | Z06 keeps a guard now the stag is gone, so the knoll chest is earned | Gnawed bones and silk on the tor stones below the knoll | Fight it away from the chest or loot later |

## Ch1 shots still missing

Checked against `concept_art/board.json` on 2026-12-03.

1. Exit look-back, three states (Z05 beat 6): no board shot.
2. Reacting pilgrim at the ruin (Z03 beat 4): no board shot. Orrin Pell also has no model or character sheet; the build uses a player-rig stand-in.
3. Dying pilgrim character sheet (`chars-ch1`): needed.
4. Bow at W1: no board shot.

## Sightlines, landmarks and the Z04 rim (T-985)

Checked against the built `Ch1.unity` terrain and structure colliders by `Ch1SightlineTests`. Foliage is not counted. Choices marked [assumed] were made by the agent.

- Opening: from the spawn, at 1.6 m, some road within 60 m is visible. [assumed reading of "opening sightline"]
- Ford: `cue-z02-ford` (308,262) is on the river centre line, a path crosses it, and the banks are within 2 m of its bed.
- Z03 scar: visible from within 12 m of `vista-z03-scar`. At the marker itself, standing height, the ground just east rises and hides it; the author should check the roof ledge in play.
- Hero landmarks [assumed], each seen from a road point 15 to 250 m away: the Windthrow Stone (`lm-z01-erratic`), the Long Wall (`lm-z01-wall`), the Burnt House (`lm-z03-ruin`), the Yard Well (`lm-z03-well`), the Knoll Arch (`lm-z06-arch`), the Tor (`lm-z06-tor-1`).
- Z04 [assumed]: an earth rim 0.9 m high at 19.5 m from the ring centre, without a collider, open for 64 degrees toward the approach. Three slabs stand on its crest, each with one grave offering at its inner foot (clay bowl, candle stub, jug). The offerings cannot be collected; the collectible keepsakes stay on the bodies only. Inside is a dark floor disc 9 m in radius. The terrain itself is not lowered; the depression reads from the rim. The unaged hand is outside every Z04 vista frame.
