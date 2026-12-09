> Amended 2026-12-09 (D-139): the pilgrim power is the Draw (Restore or Absorb at a kneeling corrupted person; walk away = Leave); co-op has no first-commit lock; see design/coop-story-plan-final.md. Z01 beats 1-2 follow "follow the light", not the torch choice.

# Zone storyboard

> **OVERRIDE 2026-12-08:** Ch1 now opens with Z00 "Light Out" (`ch1-z00-light-out.md`), which replaces Z01 beat 1 (no scream over the card; the scream follows the Z00 silence) and trims beat 2 (no weave drill 2c, no combo 2e, no second scream). S1 lines: "Took your time." is dropped and "You came when I screamed. Nobody does that." becomes "I said stay dark." Tana lit and carried the torch; why stays unanswered.

> **OVERRIDE 2026-12-06:** the Ch1 plan in `ch1-plan.md` supersedes the rows below where they disagree: player starts with sword and shield; bow gift at W1 (beat 5a is gone); 5b equip teach is a single toast; Z01 ends with a lone wild boar (not a cur); Z02 has no mandatory enemy; Z03 uses boars and a torch-lured ghoul; Z04 gains one edge ghoul; Tana walks beside the player (no far-cliff silhouette, a black cliff scar instead); no hostile dogs, ever. Boss details are in `ch1-plan.md`.


Status: draft 2026-12-02. Content half of the storyboard; the board template (zone and beat fields) comes from the go-board ticket, so nothing here is written into `concept_art/board.json` yet.

Sources: `story.md` (D-050, D-057, D-058, D-062, D-063), `maps/ch1-low-road.scene.json` (zones, markers, shrines), `world.json` and `maps/ch2-climb.scene.json` to `ch7-bastion-gate.scene.json` (Ch2 to Ch7 shrines, branches, lookouts, bosses), `concept_art/board.json` (shot status), `preproduction.md` section 2 (Ch1 shot list).

## How to read this

- Beat types: teach, encounter, deed, shrine, lookout, boss, seed (fair-play seed), card (no-art UI card).
- Shot status uses the board words: approved, draft, needed, rejected. **new** means there is no board entry yet and one must be added.
- Ch1 variants: dark and balanced only. Ch1 has no keep (light) deed by design, so light is shown only by the dev-only state toggle for the fellowship video (D-063).
- Distances are scene metres. Ch1 is about 980 m, 20 to 30 minutes (D-063).

## Chapter 1: The Low Road

Time: dusk. Zone names are carried by waymark stones, not by an automatic card. Route order: Z01, Z02, Z03, Z04, Z05. Z06 is an optional branch off Z02 that rejoins Z03. Shrines S1 to S5. Exit from Z05 to Ch2 The Climb.

### Z01 Road start

- Entry: spawn (60,226), first scene after the chapter card.
- Exit: link to Z02 at about (196,221).
- Shrine: S1 at the opening cairn, about (130,226).
- Variants: dark and balanced. The only zone change is S1 (balanced: dry, worn stones; dark: black film on the pile). The deed does not change the zone, only the guide's reaction.

| # | Beat | What happens | Shot | Status |
|---|---|---|---|---|
| 1 | Card: pre-lap | Chapter card over black. Tana's scream and a snarl play over it. Nothing else explains the scene. No lore and no start menu. | Chapter card (`low_road_area`) | approved |
| 2 | Forest run | The first frame is the player's boots on the dusk road, already running, behind Tana, so the run toward the scream needs no explaining. About 105 m of road through dead forest from spawn (14,226) to the rise (118,226), about 19 s at sprint speed 5.5 m/s. The first 2 to 3 s are a forced sprint, then the player steers at full control and sprint is held automatically. The only HUD is the goal "Find Tana". Stamina is off and no crouch or sneak prompt shows (beat 9 and Z02 3a). Jump is a prompted verb (0.8 s before the log). Weaving is automatic. Beat 2d teaches the real Dodge roll, which looks different from the weave. No dialogue. Tana's scream repeats at 2c and 2e, each closer and shorter. Beats 2a to 2f below. | Boots on the road | new |
| 2a | Run: sprint-in | x 14 to 32. Open dusk road, trees close on both sides, forced sprint for 2 to 3 s. Scruff's bark far ahead, left of the road. Nothing to avoid yet: steering and pace. | Boots on the road | new |
| 2b | Run: jump | x about 36. A fallen log (0.6 m, `JumpClearance.WallHeight`) lies across the whole road. Prompt Jump. Clipping it costs a stumble, it never blocks. | Fallen log across the road | new |
| 2c | Run: weave | x about 52 to 72. Three alders staggered across the road at (52,226), (62,221.9) and (72,224.6). No prompt: while sprinting, a tree within 3 m on the line of travel makes the player sidestep 1.2 m around it over 0.35 s with the DodgeLeft or DodgeRight animation, cosmetic only (no i-frames, no stamina). The scream plays as the player approaches. | Weaving through the trees | new |
| 2d | Run: dodge | x about 72. A rotted tree snaps loose beside the road with a 0.8 s crack and dust telegraph, then crashes across it. The tree falls clear of the road (built: `OpeningTreeFall`, crack then fall sound, camera thud), so it is a set piece, not a hazard. It is the same 0.8 s telegraph the Shade uses, so the fight's first read is already learned. | Tree falling across the road | new |
| 2e | Run: combo | x about 88 to 108. A log, then two staggered alders at (100,224.5) and (108,222.6), so jump flows into weave. Second scream, shorter. | Jump into weave | new |
| 2f | Run: crest | x 100 to 118. Trees thin, dusk light opens, the road climbs. The rise is a blind crest: terrain hides the scene until about 1.5 s before arrival. Then the player sees Tana pinned against a tree beside a cairn, Scruff harrying the creature. The player already carries sword and shield, and Tana's dropped staff lies on the far side of the tree. A knocked-over, snuffed torch lies near her. Control stays with the player. | Pinned at the tree | new |
| 3 | Fight | The player starts with sword and shield (no sword pull). Contextual prompts only: Attack on the grab and Dodge on the first telegraph. The creature, a Shade ghoul, aims its first telegraph and strike at Tana until the player's first weapon action or 3 s. It telegraphs 0.8 s and strikes for about 20% of max HP. As the player arrives it rakes Tana's wrapped arm, the arm that hides her old marks, and the wound is darker than it should be (a second rake lands if the player stalls). The stakes are real: the player can die, and if Tana's grip runs out she goes down, which reads as slipping, not dying. Either failure is a 0.3 s cut to black and a reset in 2 to 3 s: the zone stays loaded, a snapshot is taken when the fight starts, and the creature, Tana's grip, and the player position all reset. The retry starts at the rise with the scream and snarl audio, without the card. After two failures the fight eases silently. Tana never dies for good, since she is the Ch1 boss. The staff is a stat-less keepsake (D-063) and stays Tana's. | Sword in the cairn | new |
| 4 | Settle | Tana looks at the player first, before the creature, with relief that has an edge and no thanks. Scruff goes to Tana, not the player. Wordless: Tana cannot stand, her weight on the player's shoulder as they help her the few metres to lie against the cairn, the S1 waymark, and she flinches when the arm is touched. | Tana against the cairn | new |
| 5 | Shrine | First rest, framed with the cairn and Tana together, no UI until she finishes talking. About four short lines, all deflection, and the player only listens and nods (multiple-choice replies are reserved for key moments). "Took your time." "It's nothing. A scratch." while she tucks the arm away; Scruff presses against it and whines, and she pulls the wrap tighter. "Sit a moment." "You came when I screamed. Nobody does that." The torch and the old marks are shown, never said: the snuffed torch lies in the clearing and the wrap stays tight. The player already knows Tana, so she never introduces herself, and Scruff's name is heard when she shouts it in the fight. She then starts walking beside the player. | Waymark shrine (`low_road_shrine_002`) | approved |
| 5a | (removed) | The sword gift is gone: the player starts with sword and shield. The bow is given at W1 (beat 5c). | - | new |
| 5b | Teach: inventory and equipment | Deferred until the walk resumes, not right after the gift. A prompt opens the inventory and the player equips the new kit, learning the slots, the weapon panel and the equip button. Completes when the kit is equipped. | Inventory and gear (UI concept shot) | new |
| 5c | Waymark W1 | The first waymark stone at (175,214). Tana stops beside it and says "Someone left that for whoever came next." It carries the zone name, arrows and metres to the previous and next stone, and its readable face turns to the road. Stones replace the automatic zone cards (removed 2026-12-06). | Waymark stone | new |
| 6 | Teach: move | Wide, safe road to learn movement, lock-on and stamina | Road start (`low_road_road_start_001`) | approved |
| 7 | Seed: guide | Guide shown calm and unmarked, wraps hide the old marks | Guide travelling, stage 1 (`low_road_guide_014`, three stages) | approved |
| 8 | Deed: dying pilgrim | On the road in Z02 about (236,221.5), after the first waymark stone, so the two moments stay separate. Stay (return, kneel animation, stand when leaving), take their token (change), leave (skip). The token is a stat-less keepsake (D-063). The guide reacts. | Dying pilgrim at the roadside | approved (`road-start` beat 3, 3a) |
| 9 | Teach: crouch | Low rock arch on the road at about (222,226). The Crouch prompt shows within 14 m and completes inside the arch's crawl volume. Standing is blocked by the lintel, a visible log on rock supports 1.5 m up, and the camera ignores the arch colliders so it follows the player underneath. Crouch only: crawl is not in the game yet. Marker `arch-low`. | Low arch on the road | new |

Forest run rules (beat 2): the run has no fail state and never resets. A missed obstacle is a stumble, a 0.6 s stagger with a camera kick, and each stumble takes 8% off Tana's starting grip (80% at the clearing with none, floor 40%) that always leaves a winnable fight. The count is read once at the rise and then forgotten. After 4 stumbles the next obstacle assists the player (auto hop), silently. The first obstacle of each verb is a clean teach; the Ch1 fight and Z02 reuse Jump and Dodge, so beat 6 (teach: move) only covers lock-on and stamina. Crouch stays at beat 9. Open: the tree fall (2d) has no prop or animation yet. Open: whether the forest needs dense tree dressing or fog to stop the player leaving the road (`Ch1Dressing`, D-083). Open: the first hour of play may want a skip for the forced sprint (accessibility, see the opening review).

Auto-weave rules (designer-verified 2026-12-06, opening only for now): sprinting or forced sprint, grounded, not crouching, hopping, stumbling or dodging; a Z01 alder 0.5 to 4.2 m ahead and within 1.6 m of the line; skipped if the player is already steering away (lateral input over 0.3); picks the clear side, never into another tree; 0.8 s between weaves, never the same tree twice; no camera rotation. It may become permanent in forests only through explicit per-zone volumes, never in combat or boss arenas. Slide is removed for now (Ctrl stays Crouch).

Playtest revision 2026-12-06 (director, critic and designer reviews of the first run): the run has no dog and no dialogue, so the timed Z01 lines (ration and Scruff at your heel) are removed from `BeatPlan`; the dog is heard as [Dog barks] and named once, by Tana, in the fight. The pointer arrow is suppressed for the whole opening, since the scream, the road and the goal "Find Tana" carry direction. Forced sprint lasts 3 s. Prompts are short and show late: Jump 0.8 s before contact. The ghoul uses its Bite clip while feeding and as its alternate attack. Tana's health bar is hidden until the fight starts, then shows already at 80% (knocked down) and falls with her grip while the ghoul bites. Open: Tana and the ghoul must read as one tableau at the clearing (ghoul astride her), the ghoul AI should wake at the crest and not at 4.5 m, the "Scruff, back!" shout and a visible dog at the clearing are not built, and the dead tree reported at load-in was not found in the shipped data.

Ledger flags, flags only with one callback each: first weapon (sword, staff, fists), Tana's grip failures, forest-run stumbles (count at the rise only), and the gift choice. Open: the guide is named Tana and her dog Scruff. Open: move the S1 marker to the opening cairn in `mkch1.mjs`. Open: who lit the torch stays unanswered (the dying pilgrim, later, is one option). The Shade ghoul is a person the dark has finished, and Tana becomes one if her corruption keeps running (`creatures.md`). Open: the dying pilgrim's token needs one prop design with the keepsakes list. Decided 2026-12-06: start with sword and shield; Tana gives the bow at W1 ("Take it. I can't draw it any more."), unlimited arrows, weapon swap key; no unchosen weapon. Open: the bow gift has no board shot.

### Z02 Riverbend

- Entry: from Z01 at (254,226). Exit: link to Z03 at (510,195); optional branch to Z06 at (478,97).
- Shrine: S2 (345,226).
- Variants: dark and balanced. Dark: black growth on the bank and the water dark. Balanced: dull river, the same spring clean.

| # | Beat | What happens | Shot | Status |
|---|---|---|---|---|
| 1 | Teach | Forest closes in, first quiet stretch, first guide tell: tremor and a dark vein on the wrist | Riverbend (`low_road_riverbend_001`) | approved |
| 2 | Seed: clean spring | A clean spring on the road edge at about (322,237), in plain sight. Glass-still water, thin pale ice rim, no trickle or birds, black growth stops a pace from the basin; Tana is silent (D-121). The river now runs 15 to 25 m south of the road along Z02 (moved 2026-12-06 from 45 to 70 m, so it can be seen and heard), and its water is dark, so the contrast needs no line. It is a leak, not a blessing (D-062, D-121). | Clean spring | approved (`riverbend`) |
| 2a | River sound | The river bed (`amb_river`) fades in with distance from 95 m and is full at 14 m. Within 75 m Tana says "Listen. It is almost gentle here." At the zone entry she only echoes the dying pilgrim deed. | none | new |
| 3 | Shrine | S2 | Waymark shrine, second use | approved (reuse S1 art) |
| 3a | Teach: sneak | Two sleeping weak creatures 3 to 4 m off the road at about (275,221), marker `E-Z02-sneak` (ambush). Crouching (1.5 m) passes unnoticed, walking (3 m) or sprinting (4.5 m) wakes them. The Sneak prompt shows within 22 m and completes 8 m past them. If they wake they give up at the leash radius and the prompt re-shows on the next approach. | Sleeping creatures beside the road | new |
| 4 | Encounter | First fight, 2 weak enemies at (390,215) | Combat scenario, no board shot | see Open |
| 5 | Branch | Path forks to the arch knoll (Z06) | none | none needed |

Open: the board has no combat shot for the first fight. Decide whether the Combat QA scenario is enough.

### Z03 Waystation yard

- Entry: from Z02 at (510,195); also from Z06 at (549,104). Exit: link to Z04 at (738,147).
- Shrine: S3 (596,200).
- Variants: dark and balanced. This zone is overtaken by dark in both (tag dark-overtaken); the dark variant adds more black growth and extrusions (D-050 overlay).

| # | Beat | What happens | Shot | Status |
|---|---|---|---|---|
| 1 | Teach | First sense of loss: a stone rest-house and well swallowed by black growth | Waystation outside (`low_road_waystation_001`) | approved |
| 2 | Shrine | S3 at the yard edge | Waymark shrine | approved |
| 3 | Encounter | Patrol (1) at (540,225), well (2) at (700,212), ruin (2) at (648,152), all standard | Combat scenario | see Open |
| 4 | Seed: reacting pilgrim | A pilgrim at the ruin (626,134) reacts to what the player did at the dying pilgrim | Pilgrim at the ruin | new |
| 5 | Lore | Inside: bedrolls left in a hurry, a neat row of boots, scratched dates, "Keep going. It is not far." Guide tell: faster, worse | Waystation inside (`low_road_waystation_002`) | approved |

Open: the reacting pilgrim's lines and the three reaction states (stay, take, leave) are not drafted.

### Z04 Hollow (dead ring)

- Entry: from Z03 at (774,129). Exit: link to Z05 at (905,88).
- Shrine: none. S5 sits in Z05.
- Variants: dark and balanced. Balanced: the dead lie among stone waymarks and keepsakes, calm. Dark: black film over the ring.

| # | Beat | What happens | Shot | Status |
|---|---|---|---|---|
| 1 | Teach | Ring of the pilgrims the guide led before, lying among stone waymarks and small objects | Hollow, dead ring (`low_road_hollow_002`) | approved (check it shows the stone marks) |
| 2 | Guide halt | Guide stops at (800,104), corruption at its peak | Guide stage 3 in the ring | approved (`low_road_guide_014`) |
| 3 | Seed: unaged hand | One of the dead, at (790,86), has a hand with no age or decay. Reads as peaceful (D-062). | Unaged hand, close | approved (`hollow`) |
| 4 | Lookout | None here | none | none |
| 5 | Guide turn | Tana halts among the dead at (800,104), bar about 20% and pulsing slowly. At 6 s she says "I brought them this far. Walk on. Do not wait for me." At 16 s: "Go. While I still ask." Walking on hands off to Z05. A second stone, W4b at (797,114.5), stands in the ring. | Guide stage 3 in the ring | new |

### Z05 Cliff foot (guide boss)

- Entry: from Z04 at (905,88). Exit: to Ch2 The Climb at (1047,56).
- Shrine: S5 (930,96), close before the boss.
- Variants (the deed): dark, balanced (restored), skip. Kill gives dark, restore gives balanced, skip leaves the valley as it was. No light state in Ch1 (D-063).

| # | Beat | What happens | Shot | Status |
|---|---|---|---|---|
| 1 | Shrine | S5 before the boss | Waymark shrine, dark and balanced | approved (reuse) |
| 2 | Boss | Fight at the cliff foot, three phases, one body at three stages, arena (958,76) | Fight at the cliff foot | approved (`guide`) |
| 3 | Deed: restore | Guide on one knee. Black drains into the ground toward the aquifer. Pale scarred arm, clear eyes. Ability: sense truth. | Restored | approved (`guide`) |
| 4 | Deed: kill | Land stays dark. Vein on the arm, dim eyes, slight shadow. Ability: sense life. | Fallen | approved (`guide`) |
| 5 | Deed: skip | The guide is left kneeling at the cliff foot, no mark, no ability | Left kneeling (skip) | approved (`guide`) |
| 6 | Exit look-back | At the exit the player turns and sees the valley in its new state (D-063). Tana and the world answer in their own words about what each player's deeds did | Exit look-back, three states | new |

Decision to record: D-062 placed the payoff view at the first Ch2 switchback and D-063 added a look-back at the Z05 exit. Both are kept. The exit look-back is short and local, the switchback is the full view (see Ch2).

### Z06 Arch knoll (optional)

- Entry: from Z02 at (478,97). Exit: to Z03 at (549,104).
- Shrine: S4 (520,60). Lookout L-arches (482,46).
- Variants: balanced and dark. The arches are the same in both.

| # | Beat | What happens | Shot | Status |
|---|---|---|---|---|
| 1 | Teach | A knoll with a stone arch off the main path | Arch knoll (`low_road_arch_knoll_001`) | approved |
| 2 | Encounter | One elite at (470,62) | Combat scenario | see Open |
| 3 | Shrine | S4 | Waymark shrine | approved (reuse) |
| 4 | Lookout | A view forward to the Ch3 arches, about 650 m north-north-west, plus the faint Bastion glow on the horizon | Lookout: the arches ahead (`low_road_arch_knoll_002`) | approved |

### Ch1 shots still missing

Checked against `concept_art/board.json` on 2026-12-03.

1. Exit look-back, three states (Z05 beat 6): no board shot.
2. Reacting pilgrim at the ruin (Z03 beat 4): no board shot.
3. Dying pilgrim character sheet (`chars-ch1`): needed.

## Chapter 2: The Climb

Time: dusk deepening to night. Source: `maps/ch2-climb.scene.json` (5 shrines, one shortcut, one branch, one lookout). The cliff trail snakes up a sheer face and each switchback shows more of the forest below.

- Zones: no zone ids exist yet. Open: split the climb into zones when the scene map is drawn.
- Boss or guardian: a creature guardian. Open: undesigned (story.md section 8).
- Shrines: 5 on the map; one at the chapter start, one before the guardian.
- Lookout: first switchback, looks back at the low road in its new state. Shot: first switchback lookout (approved for one state). Needed: dark and light versions, driven by the guide's fate (restore, kill, skip).
- Deeds: the adapted settlement at (772,522), branch off the trail: restore, leave or skip. People living well inside the dark. Callback is **open**.
- Seed: a pilgrim sitting very still at the Ch2 lookout who answers only "rest here" (D-062). Shot: new.
- Shortcut: one, back to an earlier shrine.
- Shots: Area (approved), cliff ledge (approved), settlement (needs a balanced reference; only the dark exists).
- Open: the adapted settlement row, who speaks of the guide's fate, the guardian.

## Chapter 3: The Arches

Time: first light. Source: map (5 shrines, one shortcut, one branch toward the light valley, lookout p3 "light shafts below").

- Zones (board): 1 overlooks, 2 gorge and old bridge, 3 light valley, 4 apprentice, 5 fall.
- Boss or guardian: the smith's apprentice, a person. The player restores, kills or skips. The apprentice walked down from the terraces with the smith's hammer and was stilled here (D-062). The map lists no boss marker for Ch3. Open: whether the apprentice is a fight or only a deed.
- Shrines: 5 on the map. Open: placement in the board zones.
- Lookout: light shafts below, foreshadows the fall and Ch4.
- Deeds: the apprentice (restore, kill, skip). Callback: the smith in Ch6.
- Shots: Area, Overlook, Barred bridge, Light shafts below, Light valley, Person among the flowers, Collapsing arch, Rubble slope and chute, Into the water (all approved). Apprentice: draft, redraw in a leather apron, stilled, with hanging dust and frozen birds.
- The fall: both players fall together, about 60 m, in three drops (D-065). One-way and co-op safe.
- Open: the Ch3 balance (dark failing arches, light valley, D-050 "first light pocket"), and the soluble layer name.

## Chapter 4: The Aquifer

Time: timeless. Source: map (3 parallel routes that rejoin, 5 shrines, one shortcut).

- Zones: none drawn. Parallel routes rejoin, no party split.
- Boss or guardian: a creature guardian. Open: undesigned.
- Shrines: 5 on the map.
- Lookout: **none on the map**. The only lookout near it, p4 at (690,440), is on the Ch5 route. Open: give Ch4 a lookout or confirm there is none.
- Deeds: not drafted (story.md section 6). Open: the Ch1 restore drains the black toward the aquifer, so Ch4 should show where it went.
- Shots: Water's edge (approved). Everything else is open.
- Cue: small light-wrongness (stilled water pockets, repeating creatures) to keep the Ch3 turn alive (D-050).

## Chapter 5: The Escape

Source: map (one route climbing from (575,500) to (790,292), 5 shrines, one shortcut, lookout p4 "forward: the queue above").

- Zones: none drawn. It must not be a corridor.
- Set pieces: a rising-water chase (the aquifer swells with the dark drift), a collapsing section, a view of the queue overhead.
- Boss or guardian: a creature guardian. Open: undesigned.
- Shrines: 5 on the map.
- Lookout: the queue above, from (690,440).
- Deeds: not drafted. Open.
- Shots: Collapsing ledge (approved).

## Chapter 6: The Tithe and the Terraces

Time: low, still, golden late afternoon (D-062). Source: map (longest route, 5 shrines, branch to the terraces and forge at (950,262), 2 lookouts, boss at (790,206)).

- Zones: no ids. Two halves: the queue gauntlet, then the terraces hub where the smith lives.
- Boss or guardian: the smith, a person, in a duel. Offered as a test, or forced if the apprentice was killed (D-062).
- Shrines: 5 on the map.
- Lookouts: two on the map, at (790,236) the Bastion wall and glow, and (840,168) looking back at the arches from above. Open: confirm both are wanted.
- Deeds: the tithe (pay, fight, speak, sneak; the city keeps a keepsake and the memory tied to it), and the smith's reaction (four states).
- Shots: Tithe table, Terraces and forge (approved). Tithe queue needs stilled figures in the line (draft).
- Open: Ch6 is 1.8 km against a 2 to 3 hour budget; the p6 look-down needs more height (story.md map notes).

## Chapter 7: The Bastion Gate

Time: still golden late afternoon. Source: map (990 m route, 5 shrines, lookout at (476,112), boss at (330,150), branch to the gate).

- Zones: the gate district only. One dense level.
- Boss or guardian: the ruler's agent, a person. Open: the final fight and who the agent is (story.md section 8).
- Shrines: 5 on the map. Open: five is many for a short level, check against the 4 to 6 rule.
- Lookout: the road beyond the gate, p7. This is the "oh": rings of kept streets, standing citizens, a road running on toward the centre (D-062).
- Deeds: none drafted. The kept memory from the tithe is seen again here.
- Shots: City from afar, Gate arch (approved). Gate arch needs the cross removed from the banners and a small crowd (draft). Ring diagram needs the invented name removed.
- Open: the Bastion name and game title.
