# Ch1 zones: The Low Road

Status: current as of 2026-12-10 (terrain and landmarks reworked per `ch1-world-rework-plan.md` stage 2b)

> **AMENDMENT 2026-12-14 (T-808, author feedback in `ch1-feedback-2026-12-14.md`). Wins over every amendment and line below that mentions the Snett, Z00, the opening run or the Tana fight.**
> - There is no Snett and no Z00. A new game starts on the river bank at the west end of Z01 (spawn about (34,297)), wounded, with no weapons, torch or gear; Player 2 wakes a little way down the river (`spawn-p2`). A worn path runs from the bank up to the road at about (84,226) and on to cairn 1.
> - The pilgrims came to fish and have never met Tana. No names are spoken at the wake. A fishing rod, a bait tin and two creels lie on the bank as props (marker kind `glimpse`, props `rod`, `bait-tin`, `creel`) with one line each: "Split cane. The line is still wet." / "Worms, mostly alive." / "One of you was luckier." No fishing mechanic.
> - The Tana opening fight, the forced-sprint run, the run obstacles (`run-jump-1`, the tree fall), the pinned-guide crest and the chipped blade are deleted. Beats 2 to 2f and the Z01 fight beats below describe code that no longer exists; the Scruff lead (T-807), the dog guide (T-814) and the boss intro (T-815) replace them.
> - Road ruts: the Mud texture has warped, broken, shallow ruts instead of evenly spaced stripes.

> **AMENDMENT 2026-12-12 (D-161, author answers after the opening review). Wins over D-155 and every older line where they conflict.**
> - Walk from the Snett to the fight: no protagonist inner text. Only inspectable item text (bread bundle, child's cup at the cart, boot) plus the five `OpeningWalkBeats`.
> - Draw ending is restored: the cairn lights after the first Draw and Tana says one dry line in her own voice (six words or fewer, no explaining). The line is "That's a new one." (D-163). The first time she sees another cairn light she asks once, "It's you lighting them?", the only question she asks.
> - Solo opening has three ghouls (G1 plus two extras), messy and gritty on purpose; Tana must read as capable and overpowered, not weak. `z01-ambush-final.md` is the tuning source.
> - Kit: solo player holds a torch only. Co-op P2 has sword and shield equipped and a torch in the bag. After Tana is knocked down the player picks up her gear and fights with it.
> - Torch hit: lit torch staggers and does small damage; unlit torch does small damage and never staggers.
> - Dodge is taught by a prompt on the first ghoul lunge. No forced fail state.
> - Z05 arena (rebuilt 2026-12-12): cliffs close the west and south-west; one 16 m entry from S5 on the west at about (905,82-98); the east exit pass is 18 m at about (1018,52-70); 3 m ridges rim the north and south; arena marker (960,76) radius 30; a landmark spruce at (986,94) for the Scruff fling.
> - Staff: Tana starts without one. After the fight the player helps her to the cairn; once she has recovered she stands and snaps a branch off a nearby tree, and that is her staff. No staff lies at the crest.

> **AMENDMENT 2026-12-10 (D-155, after the author's solo playtest). Where this conflicts with the text below, the amendment wins.**
> - Kit: Tana starts with a lit torch, a shield and a sheathed sword and no staff. The solo player starts with a lit torch only (no sword, no shield). Co-op P1 matches solo; co-op P2 starts with sword and shield and a torch in their inventory (not held). A player holding a torch drops it, lit if it was lit, only when they take Tana's sword, and can pick it up again from the ground.
> - Z00: Tana leaves for a staged reason (not a vanish) and the player follows the scream. No forced sprint; the Hold Shift prompt only shows when sprint works.
> - Z01 fight: until the player arrives Tana trades blows with the ghoul in view (it bites and she reels, she swings her sword and it flinches); then the ghoul tears off Tana's shield, she draws her sword, it knocks her down, she has already dropped her torch on the road to draw her sword, the ghoul then turns on the player, and her sword flies to the player, who takes her gear and wins. The Draw ending is unchanged. Solo has one ghoul and no second shade. A targeting tutorial teaches lock-on.
> - Cairn: Tana tells the player to keep her sword and shield, then snaps a branch from a nearby tree as her staff for the rest of the chapter. Her dropped torch stays on the road and is removed once she rests; no torch relights at the cairn.
> - Ghoul jump slam: 1 in 5 and only as a gap closer after a long run; never in melee or as the first attack.
> - Light: only torches and cairns emit light. The Cave PlayerGlow never applies in Ch1 (TorchFire, T-729).
> - Menus: pilgrim cards show the names Elias and Alma. Captions default off.

Per-zone geography, beats and shots for Chapter 1. Rules, boss, stones, keepsake lines and co-op rules are in `ch1-plan.md`. The Z00 to boss beat sheet with exact lines, timings and 1P/2P columns is `coop-story-plan-final.md` section 5 (canonical for lines). Ch2 to Ch7 zones are in `zones.md`.

## How to read this

- Beat types: teach, encounter, deed, shrine, lookout, boss, seed (fair-play seed), card (no-art UI card).
- Shot status uses the board words: approved, draft, needed, rejected. **new** means there is no board entry yet and one must be added.
- Ch1 variants: dark and balanced only. Ch1 has no keep (light) deed by design, so light is shown only by the dev-only state toggle for the fellowship video (D-063). Time of day: no cycle; dark zones are lit by a fixed moon (D-097).
- Distances are scene metres. Ch1 is about 980 m, 20 to 30 minutes (D-063).

## Overview

Zone names are carried by waymark stones, not by an automatic card. Route order: Z01, Z02, Z03, Z04, Z05. Z06 is an optional branch off Z02 that rejoins Z03. Shrines S1 to S5. Exit from Z05 to Ch2 The Climb. Main path about 18.5 min plus Z00 about 1 min; optional about 12 to 14 min (Z06 about 4 min, plus the Z01 hollow, the Z02 ford and far bank, the Z03 roof ledge and scar view, about 8 to 10 min together). Detours rejoin the road, add no enemies and give views, lore and keepsakes only.

| Zone | Min | Main path | Enemy (purpose, tell, verb) | Optional | Teaches |
|---|---|---|---|---|---|
| Z01 | 4.5 | Run with road glimpses; ghoul fight and the first Draw; S1 rest; walk; W1 stone and bow; boar | Ghoul hunts Tana, lured by her torch; tell: wet rasp, hunched sway, 0.8 s crouch and crack; verb dodge, block. Lone boar roots by the blood trail; tell: snort, scrape, 1.5 s head-low freeze; verb lock-on, dodge, swap | Scruff's hollow (per-player caches); crouch arch cache | Dodge, block, the Draw, swap, lock-on |
| Z02 | 3 | Crouch arch; dying pilgrim deed; bloom gate; S2 rest; clean spring | NONE | Two sleeping boars (sneak, shoot or fight; more than 60 m before the spring, out of its sight) | Crouch, sneak, aimed shot |
| Z03 | 4.5 | W2; patrol boar; yard sounder of 3 boars (the one group); S3 rest; reacting pilgrim (Orrin Pell); ruin ghoul | Patrol boar: stealth pass, gap-closer. Sounder: guards the yard, shield and lock-on cycling, co-op adds exactly one. Ruin ghoul: lured by a burning torch, shoot the torch to snuff it; kill only, no kneel | Waystation interior (boots, ledger), hearth holdout | Pick-off, swap under pressure |
| Z04 | 2.5 | Near-silence ring; 3-body Remembrance deed; Scruff halts and looks at the ring (guide turn, T-807); one lone edge ghoul | Edge ghoul breaks the silence; shield timing plus bow kiting (first cut if time runs short: count becomes 7) | none | Remembrance |
| Z05 | 4 | S5 rest and one lit torch at the arena edge (no explanation of who lit it); Tana grinds out her own torch at the ring edge (`coop-story-plan-final.md` section 5 row 27); boss; look-back | Tana | none | Exam |
| Z06 | +4 | Branch from Z02 | Dark stag elite, one telegraphed mutation | Lookout, deer deed, knoll chest | Mastery |

## Z01 Road start

- Entry: the river bank, spawn marker `spawn` at about (34,297). Exit: link to Z02 at about (198,224).
- Geography: moraine. Four drumlin rolls of 2 to 4 m (the blind crest at x118, a north roll, a south roll, and the hollow-way roll at x about 208). A 3 to 4 m erratic stands by the road before S1 and a tall cairn marks S1. The road is cut 2 m deep through the x 208 roll (hollow way). A drystone wall runs through the south forest. The Z00 toll-house has a torch on a post by the door, the only warm point outside the hearth.
- Shrine: S1 at the opening cairn, about (130,226).
- Variants: dark and balanced. The only zone change is S1 (balanced: dry, worn stones; dark: black film on the pile). The deed does not change the zone, only the guide's reaction.

| # | Beat | What happens | Shot | Status |
|---|---|---|---|---|
| 1 | Card | Chapter card over black, no scream: wind, a coal ticking, Scruff breathing. No lore, no start menu | Chapter card (`low_road_area`) | approved |
| 2 | Z00 and forest run | Z00 is `coop-story-plan-final.md` section 5 rows 1-9. The forest run (rows 10-11) is trimmed to three obstacles: the first fallen log (2b), the tree fall (2d) and the blind crest (2f); no weave drill, no combo, no second scream. Sprint speed 5.5 m/s; the rise is at (118,226). Beats 2b, 2d, 2f below | Boots on the road | new |
| 2b | Run: jump | First fallen log (0.6 m, `JumpClearance.WallHeight`, marker `run-jump-1`) lies across the whole road, east of the Snett. Prompt Jump 0.8 s before contact. Clipping it costs a stumble, it never blocks | Fallen log across the road | new |
| 2d | Run: dodge | A rotted tree snaps loose beside the road with a 0.8 s crack and dust telegraph, then crashes across it, falling behind the player (built: `OpeningTreeFall`, crack then fall sound, camera thud). It is a set piece, not a hazard. Same 0.8 s telegraph the ghoul uses, so the fight's first read is already learned | Tree falling across the road | new |
| 2f | Run: crest | Trees thin, the road climbs (x 100 to 118). The rise is a blind crest: terrain hides the scene until about 1.5 s before arrival. Then the player sees Tana pinned at a dark moonlit cairn, ghoul astride, Scruff harrying the creature. Tana's dropped staff lies near; her snuffed torch smokes on the road. Control stays with the player | Pinned at the tree | new |
| 3 | Fight | The solo player has a torch only and takes Tana's sword and shield once she is knocked down (D-164). Contextual prompts only: Attack on the grab and Dodge on the first telegraph. The Shade ghoul aims its first telegraph and strike at Tana until the player's first weapon action or 3 s. It telegraphs 0.8 s and strikes for 30 HP of the player's 60 (T-806: two to three hits kill; nothing regenerates, only cairn rest heals). As the player arrives it rakes Tana's wrapped arm, the arm that hides her old marks, and the wound is darker than it should be (a second rake lands if the player stalls). There is no timer: Tana's grip only sets her starting health and never drains. The stakes are real: the player can die, and then sees themselves die, gets a "You died" panel with "Try again", and only after that a 0.3 s cut to black and a reset in 2 to 3 s: the zone stays loaded, a snapshot is taken when the fight starts, and the creature, Tana's grip and the player position all reset. The retry starts at the rise with the scream and snarl audio, without the card. After two failures the fight eases silently. Tana never dies for good, since she is the Ch1 boss. The staff is a stat-less keepsake (D-063) and stays Tana's. The fight ends at the kneel and the first Draw (`coop-story-plan-final.md` section 6). The ghoul uses its Bite clip while feeding and as its alternate attack. Tana's health bar is hidden until the fight starts, then shows already at 80% (knocked down) and falls with her grip while the ghoul bites | Sword in the cairn | new |
| 4 | Settle | After the first Draw the cairn lights and Tana gets up on the second try (`coop-story-plan-final.md` section 5 rows 15-18). Scruff goes to Tana, not the player. She never thanks | Tana against the cairn | new |
| 5 | Shrine | S1, first rest, framed with the cairn and Tana together, no UI until she finishes talking. The player only listens (protagonists never speak). Lines in `coop-story-plan-final.md` section 5 rows 16-20. The torch and the old marks are shown, never said. The player already knows Tana, so she never introduces herself; Scruff's name is heard when she shouts it in the fight. She then starts walking beside the player | Waymark shrine (`low_road_shrine_002`) | approved |
| 5b | Teach: inventory and equipment | Equipping the bow is a single toast after the walk resumes; journal cards wait for S2 | Inventory and gear (UI concept shot) | new |
| 5c | Waymark W1 | The first waymark stone at (175,214). Bow and quiver lie on the stone; Tana looks away (line in `coop-story-plan-final.md` section 5 row 22). It carries the zone name, arrows and metres to the previous and next stone, and its readable face turns to the road. Stones replace the automatic zone cards | Waymark stone | new |
| 6 | Teach: move | Wide, safe road to learn movement, lock-on and stamina | Road start (`low_road_road_start_001`) | approved |
| 7 | Seed: guide | Guide shown calm and unmarked, wraps hide the old marks | Guide travelling, stage 1 (`low_road_guide_014`, three stages) | approved |

Road glimpses on the way: cart, boot ("One boot. The lace is still tied."), banner. The lone wild boar is the last beat of Z01 (60 to 90 s of silence after the S1 leave, then the boar; lock-on prompt exists). Hollow (optional, off the road after the first rest): Scruff stops at the treeline, looks back and whines, gives up after 8 s, no glow, no marker; layout pulls the player instead: a trodden track leaves the road toward it, a broken fence line stands across its approach, a pale dead tree marks its mouth, and a ledge rock above the road at about (143,193) gives a view down onto the road; contents and lines in `coop-story-plan-final.md` section 5 row 21.

Run and fight rules: the run has no fail state and never resets. A missed obstacle is a stumble, a 0.6 s stagger with a camera kick, and each stumble takes 8% off Tana's starting grip (80% at the clearing with none, floor 40%) that always leaves a winnable fight. The count is read once at the rise and then forgotten. After 4 stumbles the next obstacle assists the player (auto hop), silently. The first obstacle of each verb is a clean teach; the Ch1 fight and Z02 reuse Jump and Dodge, so beat 6 (teach: move) only covers lock-on and stamina. Crouch stays at Z02 beat 9. The run has no timed Z01 lines, only five distance-keyed beats from the cairn (`OpeningWalkBeats`: Scruff bark at 85 m, Tana grunt at 70 m, Tana "Come on, then." at 55 m, Scruff growl at 40 m, ghoul rasp at 28 m), each fired once; the pointer arrow is suppressed for the whole opening, since the scream and the road carry direction. Prompts are short and show late. Open: the ghoul AI should wake at the crest and not at 4.5 m. Open: the dying pilgrim's token needs one prop design with the keepsakes list.

Ledger flags, flags only with one callback each: player deaths in the fight, forest-run stumbles (count at the rise only).

## Z02 Riverbend

- Entry: from Z01 at (253,221). Exit: link to Z03 at (513,199); optional branch to Z06 at (490,100).
- Geography: meander. The road descends about 3 m over about 35 m from the hollow-way roll to the floodplain, runs 15 to 25 m north of the river, then climbs the terrace shoulder (terrace about 1.5 m, 28 to 36 m back from the river) toward Z03. The outer bend at about (478,228) has a 2 to 3 m cut bank, the inner bank a gentle gravel bar. The river is 13 m wide and 0.5 m deep at most. Optional ford: a spur leaves the road near (300,231), crosses a straight reach on a 13 m cobble bar (stones, 0.3 to 0.5 m deep) at about (308,262) and ends on the far bank at about (315,281), which looks back at the spring.
- Shrine: S2 (345,226).
- Variants: dark and balanced. Dark: black growth on the bank and the water dark. Balanced: dull river, the same spring (reads clean).

| # | Beat | What happens | Shot | Status |
|---|---|---|---|---|
| 1 | Teach | Forest closes in, first quiet stretch, first guide tell: tremor and a dark vein on the wrist | Riverbend (`low_road_riverbend_001`) | approved |
| 2 | Seed: spring (reads clean) | A spring on the road edge at about (322,237), in plain sight. A leak of the Still (D-047 light is stasis, D-090 ice look), not clean water and not a blessing (D-062, D-121): liquid but glass-still with a thin pale ice rim, no trickle or birds while the river murmurs, black growth stops in a ring a pace from the basin, cress evenly green. No inspect text, no stone line, no cause stated; Tana is silent (hand tightens on the staff). The river runs 15 to 25 m south of the road along Z02 so it can be seen and heard, and its water is dark, so the contrast needs no line. Z04 unaged hand is the second leak | Clean spring (board name) | approved (`riverbend`) |
| 2a | River sound | The river bed (`amb_river`) fades in with distance from 95 m and is full at 14 m. Tana says nothing here | none | new |
| 3 | Shrine | S2. Tana rests here if she has said she will (lines in `ch1-plan.md`, Tana's urgency curve): she sits by the cairn a short while, speaks, stands and leads on | Waymark shrine, second use | approved (reuse S1 art) |
| 3a | Teach: sneak | Two sleeping boars 3 to 4 m off the road, marker `E-Z02-sneak` (ambush) at x about 262 or less (more than 60 m from the spring and out of its sight). Crouching (1.5 m) passes unnoticed, walking (3 m) or sprinting (4.5 m) wakes them. The Sneak prompt shows within 22 m and completes 8 m past them. If they wake they give up at the leash radius and the prompt re-shows on the next approach | Sleeping creatures beside the road | new |
| 5 | Branch | Path forks to the arch knoll (Z06) | none | none needed |
| 8 | Deed: dying pilgrim | At the roadside, left of the road, at about (231,217), after the first waymark stone, so the two moments stay separate. Not a Draw target (no power, no cost). Stay (return: hold about 8 s, kneel animation, stand when leaving), take their token (change), leave (skip). The token is a stat-less keepsake (D-063). Tana is silent; Orrin Pell reacts in Z03 | Dying pilgrim at the roadside | approved (`road-start` beat 3, 3a) |
| 9 | Teach: crouch | At the sleeping boars, marker `E-Z02-sneak` at (260,218). The Crouch prompt (key only) shows within 22 m and completes 8 m past them without waking them; Tana whispers, crouches first and stands once she is past their 12 m perception range. The low arch and its lintel are removed (T-744); its spot at about (223,222.5) is the road fork marker `fork-z01-road`, and the cache `cache-arch` stays beside it. Crouch only: crawl is not in the game. Slide is removed (Ctrl stays Crouch) | none | new |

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
| 5 | Lore | Inside: bedrolls left in a hurry, a neat row of boots, scratched dates, "Keep going. It is not far." Guide tell: faster, worse | Waystation inside (`low_road_waystation_002`) | approved |

Open: the board has no combat shot for the Z03 fights.

## Z04 Hollow (dead ring)

- Entry: from Z03 at (774,129). Exit: link to Z05 at (905,88).
- Geography: a true bowl, floor 3.5 m below the rim, rim lip 1.5 m above the surround, 20 to 25 degree walls, flat floor about 30 m across. The road climbs about 4 m over the last 60 m to the rim, then descends into the bowl so the ring reads at once.
- Shrine: none. S5 sits in Z05.
- Variants: dark and balanced. Balanced: the dead lie among stone waymarks and keepsakes, calm. Dark: black film over the ring.

| # | Beat | What happens | Shot | Status |
|---|---|---|---|---|
| 1 | Teach | Ring of the pilgrims the guide led before, lying among stone waymarks and small objects; three bodies with keepsakes (bootlace, whistle, wooden horse) | Hollow, dead ring (`low_road_hollow_002`) | approved (check it shows the stone marks) |
| 2 | Guide halt | Guide leaves the road and stops at (800,104) facing the ring, corruption at its peak, speaks, then walks on about 30 m ahead up the road without waiting or turning to watch the player | Guide stage 3 in the ring | approved (`low_road_guide_014`) |
| 3 | Seed: unaged hand | One of the dead, at (790,86), has a hand with no age or decay. Reads as peaceful (D-062). Never inspected or touched | Unaged hand, close | approved (`hollow`) |
| 4 | Lookout | None here | none | none |
| 5 | Guide turn | Tana halts among the dead at (800,104); veins at her neck, Scruff lies down (lines: `ch1-plan.md`, Tana's urgency curve; body states: `coop-story-plan-final.md` section 5 row 25). She then leads on to Z05; her route ends at the boss arena (960,76) and the boss starts only once she stands there. The ring has one waymark stone, W4 at (770.4,125.9); W4b is removed (T-746) | Guide stage 3 in the ring | new |

## Z05 Cliff foot (guide boss)

- Entry: from Z04 at (905,88). Exit: to Ch2 The Climb at (1047,56).
- Geography: tiered bedrock cliff about 20 m (7 m face, ledge, 11.5 m face) round the north and east of the arena, broken by a gully about 30 m wide on the west side where the scar runs, with a talus apron at 35 degrees at its mouth and boulders at the foot. The road climbs to S5 with one short switchback.
- Shrine: S5 (930,96), close before the boss.
- Variants (the deed): dark, balanced (restore), leave. Absorb gives dark, restore gives balanced, leave leaves the valley as it was. No light state in Ch1 (D-063).

| # | Beat | What happens | Shot | Status |
|---|---|---|---|---|
| 1 | Shrine | S5 before the boss | Waymark shrine, dark and balanced | approved (reuse) |
| 2 | Boss | Fight at the cliff foot, three phases, one body at three stages, arena (960,76); details in `ch1-plan.md` | Fight at the cliff foot | approved (`guide`) |
| 3 | Deed: restore | Guide on one knee. The black drains into the ground (the Ch1 black sinks upslope and surfaces in Ch4 as a dark seep, D-065). Pale scarred arm, clear eyes | Restored | approved (`guide`) |
| 4 | Deed: absorb | Land stays dark. Vein on the arm, dim eyes, slight shadow | Fallen | approved (`guide`) |
| 5 | Deed: leave | The guide is left kneeling at the cliff foot, no mark, no ability | Left kneeling (leave) | approved (`guide`) |
| 6 | Exit look-back | At the exit the player turns and sees the valley in its new state (D-063); full spec in `coop-story-plan-final.md` section 5 row 29. Tana and the world answer in their own words about what each player's deeds did | Exit look-back, three states | new |

The look-back is short and local; the full payoff view is the first Ch2 switchback (D-062, see `ch2-climb.md`). Both are kept.

## Z06 Arch knoll (optional)

- Entry: from Z02 at (490,100). Exit: to Z03 at (549,104).
- Geography: a 6.5 m knoll ridge about 40 m long running north to south, gentler east flank (about 25 degrees) and steeper west flank (about 35 degrees); the obelisk, a tor of three erratic blocks and the lookout sit on the crest. A spur climbs the east flank with one switchback to the lookout lip. The arch silhouette stands at the lookout. Arches and Kvarstad glow are the view; fog sits below this zone.
- Shrine: S4 (520,60). Lookout L-arches (482,46).
- Variants: balanced and dark. The arches are the same in both.

| # | Beat | What happens | Shot | Status |
|---|---|---|---|---|
| 1 | Teach | A knoll with a stone arch off the main path | Arch knoll (`low_road_arch_knoll_001`) | approved |
| 2 | Encounter | One dark stag elite at (470,62), one telegraphed mutation; no Draw on the stag; deer deed and knoll chest are optional | Combat scenario | see Open |
| 3 | Shrine | S4 | Waymark shrine | approved (reuse) |
| 4 | Lookout | A view forward to the Ch3 arches, about 650 m north-north-west, plus the faint Kvarstad glow on the horizon | Lookout: the arches ahead (`low_road_arch_knoll_002`) | approved |

## Ch1 shots still missing

Checked against `concept_art/board.json` on 2026-12-03.

1. Exit look-back, three states (Z05 beat 6): no board shot.
2. Reacting pilgrim at the ruin (Z03 beat 4): no board shot. Orrin Pell also has no model or character sheet; the build uses a player-rig stand-in.
3. Dying pilgrim character sheet (`chars-ch1`): needed.
4. Bow gift at W1: no board shot.
