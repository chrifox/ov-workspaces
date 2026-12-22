# Changelog

## v0.15.1: Full game 1: Foundations (2026-12-22)
Make data, saves, input, localisation, UI and settings safe and data-driven so the rest of the full game can be built on them.

- T-034 Camera collides only with structure: CameraBlocker layer
- T-037 Every collectable and gear item shows its own rendered icon, with real files checked by tests
- T-047 Menu UI rework to the concept art
- T-048 Wire the locked Elias and Alma heads into the player models
- T-944 Save safety: tombstone renames, essence refund, integrity, async saves, golden saves
- T-946 Replace global singletons with per-session context; seeded RNG, fixed tick, instance services
- T-948 Localisation pipeline with keys, glossary and a pseudo-locale, plus the new-terms copy pass
- T-951 Purge primitives and PlaceholderLabel from release builds with a CI exclusion check
- T-962 Rebalance Chapter 1 encounters to a ramp, thin cairns, remove the Z04 cairn, move S3b
- T-968 Input rebinding, versioned settings file, revert-on-apply, safe area, UI scale, colour-blind, subtitles, HUD opts

## v0.15.0: Demo polish: first minute, scars and enemy wounds (2026-12-20)
Make the first 60 seconds of the demo AAA-polished and finish the wound and scar systems after the demo code freeze.

- T-021 Tabbed menu frame and UI skin: slot sprites with drawn fallback, tab bar, footer, embers
- T-022 Character tab: three-column layout, five attributes and a scrolling derived stats list
- T-023 Character tab: Corruption bar with the Still to Shade lean, no numbers
- T-024 Character tab: wounds line with boxes and a Scars row for Draw scars and death scars
- T-025 Inventory tab: item grid with five sub-tabs and teal focus brackets
- T-026 Inventory tab: item detail panel with rotatable preview, weight, remembers and a Replaces line
- T-027 Inventory tab: Equipped panel with nine worn slots, the build row and the counter
- T-028 Passives tab: framed tree panel, compass background, essence readout and detail panel with Apply
- T-029 Passives tab: node visuals by state and shape with no split by attunement
- T-033 Dying pilgrim takes melee and arrow hits; both weapon types land (D-207)
- T-928 Main menu hero frame
- T-931 Scars on the body: shader version
- T-932 Enemy wounds instead of health
- T-934 Refresh rights registers and credits
- T-935 Blood decal colour per species, Z04 grave variants
- T-937 Fix Elias and Alma hands, fingers and other body artefacts
- T-939 Wire the unity-tools item icon and silhouette renderer into Lumb

## v0.14.0: Bigger jobs and nice to haves 2026-12-18 (2026-12-18)
Boss polish, more spiders and ghouls, remove stag and deer from the demo, bloom gate and clean spring clarity, performance graphs

- T-899 Boss fight polish: telegraphed attacks, animation and mechanics pass
- T-901 Ch1 encounters: remove hostile stag and passive deer, add six spider and ghoul groups
- T-902 Bloom gate and clear spring: explain what they are and why they are there
- T-904 Performance graphs in settings: frame time and memory overlay, toggleable
- T-905 Fix the existing EditMode failures and open health warnings
- T-906 Fix the combat and combat-spider QA scenarios that time out after 60 seconds
- T-907 Fix FingerPose.Awake duplicate-key exception in the player views QA scenario
- T-908 Fix small text and low contrast flagged by QA in the HUD, main menu and journal tab
- T-909 Fix spider ambush QA scenarios: no enemy hit lands on a standing player in 20 s
- T-910 Fix the QA ui scenario timing out after 60 seconds
- T-911 Fix remaining QA contrast findings and the main menu bracket drawn partly off screen
- T-913 Brightness slider is not clickable and does not change brightness smoothly
- T-914 Notice plates keep Charcoal RGB; wound and scar notices wrap and fit their box
- T-915 Spade: place beside the grave, fix held grip with axe animations, add lore note about ghouls
- T-916 Scruff: leash pace, goal walking, and sneak-ahead beat before the boars wake
- T-917 Chest does not open, has no open/close audio and no loot window; regression
- T-918 Block and parry must require a shield
- T-919 Player starts with 12 arrows instead of 22
- T-920 Torch animations do not show the correct combo
- T-921 Melee weapons still cannot hit anything: expert hitbox review and fix
- T-922 Boar leaks white squares onto the ground
- T-925 First boar pops in out of nowhere when the player reaches the area
- T-926 Spiders fear fire: back off and screech when the player wields or swings the torch
- T-927 Play the shrine_rest bell when the player rests at a cairn

## v0.13.2: Playtest feedback 2026-12-18 (2026-12-18)
Fix the 12 playtest items: music, arrows, Mend HUD, spade model, heartbeat, passive tree text, dying pilgrim, prayer cord, weapons in chests, ring of the dead, dialogue pass, collection tracker

- T-887 Music cuts out mid-play
- T-888 Arrow supply: running out must never soft-lock the player
- T-892 Passive tree: remove the Select to add text
- T-895 Hide the other weapons in hidden chests around Ch1

## v0.13.1: Playtest feedback 2026-12-16 B (2026-12-16)
Fix the second 2026-12-16 playtest feedback: Scruff guidance, intro fade, menu smoke, enemy awareness, blood, jump, waymark and bow, HUD and tree, Elias and Alma pose

- T-870 Scruff guidance: boot stop, teal marker, cairn glow, catch-up (L)
- T-871 Intro cards: one black from chapter card to wake fade (S)
- T-872 Main menu smoke and corruption tendrils from the in-game builders (M)
- T-873 Enemy awareness and debug: shot enemies hunt, hitboxes dev-only, no stray spider, right tutorial (M)
- T-874 Blood: textured droplets, mist and decals instead of red quads (M)
- T-875 Jump hang time with coyote and buffer (S)
- T-877 HUD shows only essence; passive node cost in tree detail (S)
- T-880 Enemy rim light so enemies read by silhouette in the darkest zones (S)

## v0.13.0: Architecture cleanup (2026-12-16)
Lumb modules follow the shared, feature, content, entry layers and the architecture score has no dependency direction or size findings

- T-861 Move the shipping main menu out of Sandbox into a MainMenu module (M)
- T-862 Clear upward imports of Regions.Aquifer and Sandbox from shared and feature modules (M)
- T-863 Split Regions.LowRoad into Look, Rest, Encounters, Guide, Dressing and a level root assembly (L)
- T-864 Invert Save with an ISaveSection registry and add version migration (M)
- T-865 Separate gameplay from interface: Hud observes Player, Enemies and Creatures models (M)
- T-866 Add an input actions asset and generated wrapper, replace direct device reads (L)
- T-868 Replace public static hooks and scene searches with a per-player context (L)
- T-879 First-run brightness calibration screen that sets the Brightness setting (S)

## v0.12.1: Playtest feedback 2026-12-16 (2026-12-16)

- T-845 Ch1 Z01 scene: Scruff leash, Tana glimpse, first cairn visible, bow pickup
- T-849 Remove leftover dialogue lines from the old story
- T-852 Review boar packs and combat against the spawn rules

## v0.12.0: Ch1 rework playtest (2026-12-15)
Update the playtest bot and design/playtest.md for the M-035 Ch1 rework, run the automated playtest, and turn failures into bugfix tickets

- T-817 Update playtest bot checks and playtest.md for the reworked Ch1 opening, Scruff and guide

## v0.11.0: Ch1 rework 2026-12-14 (2026-12-15)
Rework Ch1 from the 2026-12-14 author feedback: wake injured at the river, Scruff leads, no regen, ghouls that rise unless the spade ends them, circling enemies, the Draw as a power over balance, darker corrupted look, dog guide and the sick-guide boss reveal

- T-806 Remove health regen, lower player health, make blows near-fatal, show wounds instead of health bars
- T-807 Scruff comes out of the dark with glowing eyes and leads the player to cairn 1
- T-809 Look pass 1: darker, bruised violet-teal haze per zone using the existing Ch1 look tables
- T-810 Ghoul Downed/revive state and the gravedigger's spade that ends ghouls for good
- T-811 First Draw on cairn 1 as a place: Restore, Absorb or Leave, with a hidden ledger shift
- T-813 Enemy circling AI: non-attackers orbit and token holders are exposed after each swing
- T-815 Guide boss intro: found sick, dialogue, transformation scene and the Scruff throw

## v0.10.0: Player feedback 2026-12-13 (2026-12-14)
Address the first outside player's feedback: freedom from the guide, world believability, and more to find and fight

- T-785 NEWGAME-STALE-CAIRN failed: last visited cairn S4 is left over from the previous game: a new game...
- T-786 Tana leaves after the opening and marks the Low Road end as the meeting point, freeing exploration
- T-788 Audit Ch1 respawn cairn spacing and add cairns where the run back exceeds a set distance
- T-789 Limit walkable slope for player, guide, dog and enemies, sliding back down steep faces
- T-791 Fix the dog's twitchy, glitching animation: audit its rig and import, then correct it
- T-792 Add Ch1 lore finds and new weapons and armour pieces to discover off the road
- T-794 Add an intro backstory telling the player who they are and what they are doing

## v0.9.0: Ch1 automated gate tests and test report (2026-12-13)
Gate tests for every unverified Ch1 transition, run in batchmode, with a report the author can read

- T-759 Director advice: chaotic Z01 ambush and weapon-swap tutorial
- T-762 Z01 chaotic ambush, Tana without scream, 3-slot swap lesson
- T-763 Z01 ambush follow-up: close gaps left by T-762
- T-764 Torch stays visible in hand after swapping to another slot
- T-765 Ambush ghouls rise from the ground facing the closest player
- T-766 Torch swing attack: sword animation (first 2 attacks), low damage, impact effects
- T-781 Add and run Ch1 gate tests for the UNVERIFIED audit rows, and write a test report
- T-001 Confirm Unity editor version and render pipeline (HDRP/URP) for the project
- T-002 Create Unity project skeleton with feature asmdefs and Tests asmdefs
- T-003 Balance and Attunement model (light/shadow lean, region balance) in pure C#
- T-004 Character creation data: name, origin, temperament, appearance, Brand
- T-005 Third-person player controller and camera
- T-006 Shadow command system: Hide, Strike, Devour, Reach orders
- T-007 Brand light power: reveal, restore, protect, burn
- T-009 Combat core: health, damage, hit detection, short readable fights
- T-010 Creature archetypes: light/shadow-warped, one rule each, cure or kill
- T-011 Region restoration: fragments, shrine, restored state unlocks routes
- T-012 NPC memory and reaction: address by name/title, remember deeds and Brand
- T-013 Save and load profile, Attunement, region and NPC memory state
- T-014 Install Unity editor and create the empty project
- T-015 Input Manager deprecation
- T-016 Playable sandbox: press Play to test player, camera and shadow commands
- T-017 Overgrown Hollow region data: 3 fragments, 2 creatures, 3 NPCs, shrine, perceived vs real
- T-018 Hollow palette model: balanced vs imbalanced colours driven by restoration progress
- T-019 Install URP and assign render pipeline asset in Unity 6
- T-020 Keeper, Forager, Wanderer dialogue and fragment 1 favor
- T-428 Fellowship: confirm eligibility for submission and payment
- T-429 Fellowship: draft the application text
- T-430 Fellowship: draft the roadmap and funding case from the chapter plans
- T-431 Rights audit: inventory every Ch1 asset with source and licence
- T-433 Video capture mode: scripted camera paths and state toggles
- T-499 Fix play falling into the void: Ch1 has no spawn marker, a Behaviour script is missing
- T-500 Start enters Ch1 on the Z01 road instead of the old cave
- T-501 Intro card and chapter card play before Ch1
- T-502 Why do you walk? card at the start of Ch1
- T-503 Ch1 reacting pilgrim lines and the dying pilgrim's token prop
- T-504 Ch1 UI screens: pause and settings, shrine rest, death and load, zone name card, item gained notice
- T-505 Full gamepad support: movement, camera, combat, interact and menus
- T-506 Import intro card concept art into Assets for the Ch1 intro card
- T-507 Three save slots: per-slot save files, last-chapter record and slot listing
- T-508 Main menu live 3D scene: grounded active character in front of the last chapter's concept art
- T-509 Main menu character switching across the 3 slots
- T-510 Main menu second player: join shows their character on the same stage
- T-511 Main menu scene QA: menu-scene scenarios in the ui suite
- T-512 Ch1 crouch-and-sneak teaching section: low overhang then sneak past creatures
- T-513 Ch1 jump teaching: a gap or low wall the player must jump
- T-514 Ch1 guide gives the player a sword, then the Attack and Block lessons follow
- T-515 Ch1 dodge teaching: a projectile or telegraphed hit that must be dodged
- T-516 Main menu: Characters button disabled with no saved characters; no model without a character
- T-517 Dev input: remove Enter hotkey; only / opens commands
- T-518 Dialogue choices: Q for the dark option, mouse-clickable choices with key labels
- T-519 Scene items pop in on the Ch1 road: find cause and push visible distance out
- T-520 Guide compass: edge marker points to the guide when she is off screen
- T-521 Guide: new model and staff, replacing the oversized prop
- T-522 Main menu background: use concept main_menu_main_menu_bg_002.png
- T-524 Gather the UI and HUD concept art into the repo for the screen rework
- T-525 Controls window: Keyboard (default) and Controller tabs
- T-526 Intro: hide HUD and tutorials during intro; fade HUD in after landing in game
- T-528 Made with Unity logo: move to bottom-left, centred under the menu items
- T-529 Character menu: default animation matches the idle animation
- T-530 Intro options clickable with the mouse as well as the keyboard
- T-531 Character creation screen after Start: spinnable model on the right, Male and Female
- T-534 Rework menus and HUD to the new UI concept art, screen by screen
- T-536 Intro still shows the WASD control hints
- T-537 Main menu: opened menus draw behind the left fade
- T-538 Intro: HUD and Move prompt gated on the real intro, once
- T-539 No audio plays in Unity play mode
- T-540 Editor and debug runs use the demo flow; main menu matches ui_ui_hud_001
- T-541 UI skin: font, frames, focus; match main menu, HUD and dialogue concepts
- T-542 UI QA shots stage in the old cave, not Ch1
- T-543 Redo the player model swap from the raw Tripo meshes, no mesh edits
- T-552 Main menu: full-screen background, layout fixes, menu music, character framing
- T-553 Fix intro flow: drop old 'It's cold' popup and 'Why do you walk' card, restore reworded Intro
- T-555 Menu vignette: real 3D foreground (artist prefab), perched crow, attunement look, flicker
- T-556 Finish UI polish to the concept images
- T-561 One-click Rebuild Everything menu item
- T-564 Rename Area1 and ShadeAquifer code to Cave so it stops reading as the first area
- T-565 Loading screen with flippable 3D light/dark coin on Begin, respawn and late AreaGate
- T-566 Guide's dog: companion in Ch1, cast aside in the boss fight, take, leave or kill choice after
- T-608 Rights: close every unresolved Ch1 asset for the fellowship
- T-609 Ch1 outcome and body mark read per player, not from one global
- T-610 Ch1 boss: shorter fight, fair phase 3, health bar, real end card
- T-611 Reword Mend and co-op claims to match the build
- T-613 Save reads never crash the Ch1 ending; corrupt saves are quarantined
- T-614 Windows player build smoke test script
- T-615 Accessibility quick wins: captions on, volume sliders
- T-617 Ch1 zone mood: per-zone fog, grade, vignette and grain arc Z01 to Z06
- T-618 Ch1 emotional beats: tender early moments, pilgrim stay or leave, prompt-only restore or kill
- T-619 Rename lean and Shadow to attunement and Shade in code, and the Shade enemy to Shade ghoul
- T-622 Co-op: Tendrils and Pulse only hit the tracked player; the attack pool is a fixed round-robin
- T-624 No credits screen exists; CC BY audio and CGTrader assets need on-screen credit
- T-628 No clean-PC checklist, and no quick way to reach the boss to test softlocks
- T-631 Tripo, CGTrader, Mesh2Motion and nano banana terms are not read; several asset origins unknown
- T-681 Six loose author notes: jump knockdown, guide pose, sit/stand locks, waymark line, parry slow-mo
- T-682 Apply D-118, D-121 and D-119 to the build: boss inputs, Z02 spring, Z01 boar, Ansel letter
- T-691 QA rebuild: authored vistas, beats, corruption stages, animation reset, named subsets
- T-692 Labs: dev-only main menu screen that drops into a chosen Ch1 zone
- T-693 Ch1 vista polish: ring stones, per-zone sky disc, toll house look, Z03-Z06 ground cover, Z02 reeds
- T-694 Draw story: sweep docs and player strings to D-139 (Restore/Absorb, follow the light, the Snett)
- T-695 Draw core: per-player DrawState, kneel, X/Y inputs, co-op resolution, strike and rest rules
- T-696 Fixed pilgrims: bypass the creator, Elias/Alma picker, a locked pick is unavailable to the other
- T-704 Restructure lumb code so the Atlas shows its things: Enemies, Shade Ghoul, audio ownership
- T-705 Move NPC models under Cast folders so the Atlas finds them
- T-706 Atlas: name Elias and Alma QA shots and the player prefab folders
- T-710 Replace OnGUI HUDs and menus with UI Toolkit or uGUI
- T-711 Route Camera.main lookups through SceneRefs
- T-712 Add tests for Spawning and Interaction
- T-713 Split Resources/Audio by owner and zone
- T-717 Ch1 world rework follow-up: editor build, tests, light tuning, model swaps [monkey]
- T-736 Torch is a right-hand weapon with a light/snuff button; remove Guide's built-in staff
- T-737 Review tutorial prompts: show each only at its relevant moment, never over fights, dialogue or beats
- T-738 Tana's exit after Z00 reads as a vanish: show her being taken, not a teleport
- T-739 Torch tutorial prompt: tell the player which key snuffs and relights their torch
- T-740 Z00: snuffing your own torch starts Tana's exit; remove the hold-E smother prompt
- T-741 Z00 walk: a relit torch makes Tana warn, then a ghoul charges in from the fog

## v0.8.3: Ch1 completion: boss arena and chapter audit (2026-12-13)
Z05 arena bound, all outcomes open the exit, every Z00-Z05 transition audited and softlocks fixed

- T-778 Chapter 1 completion audit: walk Z00 to the exit in code and fix every softlock, dead end and missing prompt

## v0.8.2: Ch1 opening: Tana lines, prompts, glimpses and audio gaps (2026-12-13)
Tana's voice rules, onboarding prompts, dressing text, first-Draw beat and missing-audio captions

- T-776 Ch1 text pass: Tana's voice rules, stale journal terms, stone text, placeholder strings
- T-779 Subtitle every cue that has no audio clip, with '(missing audio)' appended

## v0.8.1: Ch1 opening fight: compile, scene, kit and co-op (2026-12-13)
Unity compiles clean, scene rebuilt, ghoul fight mechanics, starting kit and co-op robustness work and are tested

- T-767 Compile and EditMode-test every lumb change since 2026-12-12 and fix what breaks
- T-768 Rebuild Ch1.unity so the baked scene matches mkch1.mjs, and prove Z01 and Z06 encounter species
- T-773 Opening fight in co-op: stop depending on player 1, handle downed players and retry

## v0.8.0: Passive skill tree (2026-12-11)
One passive skill tree replaces the five attributes, XP and levels, and the restoration tree for the Chapter 1 demo, as planned in design/passive-tree.md (D-159).

- T-751 Passive tree: one tree replaces attributes, XP, levels and the restoration tree

## v0.7.2: Ch1 playtest fixes 2026-12-11 (2026-12-11)
Fixes and polish from the 2026-12-11 solo playtest: Ghoul rename, gear, tutorials, road, boss

- T-742 Rename the Shade creature to Ghoul
- T-743 Gear: torch in bag, ranged slot, data-driven grips
- T-744 Sneak tutorial and Tana lines
- T-746 Road fixes: well, waymarks, unexplained props
- T-747 Text labels on placeholder primitives
- T-749 Boss: Tana transformation, frenzy, arena redesign

## v0.7.1: Ch1 Demo Gate: proven complete, playable and polished (2026-12-11)
Chapter 1 is proven done against design/ch1-demo-contract.md before the 2026-12-14 code freeze: a gate runner plays it end to end and every item is pass or waived.

- T-725 Ch1 Z00 rework: kit, no weapons while following, staged separation
- T-726 Ghoul combat fixes from playtest
- T-731 Pilgrim picker shows character names
- T-719 Close the Labs gaps (D-138) so a Labs zone matches a real arrival
- T-724 Keep trees and rocks off the road
- T-728 Pause menu closes on controls and settings
- T-729 Shared TorchFire: lit flame, snuff sequence, remove Ch1 body glow

## v0.7.0: Ch1 opening: Light Out and perception (2026-12-08)
The Ch1 opening has a reason to run: Z00 toll-house escape with the torch choice, and enemy perception reads fairly.

- T-688 Menu rework
- T-689 In-game look match
- T-684 Z00 map and set
- T-685 Z00 director
- T-686 Perception A

## v0.6.18: Ch1 expansion E: herbs (stretch) (2026-12-08)
Scruff marks herb patches as pickup markers for later alchemy.

- T-678 Wall torch, cold campfire and standing torches from CC0 models
- T-680 Download CC0 Poly Pizza torch and Poly Haven stone, nettle, stump, fern, rocks into refs

## v0.6.17: Ch1 expansion D: set pieces and secrets (2026-12-07)
Optional set pieces and rewards give Ch1 replay value, by 2026-12-12.

- T-676 Z06 stag elite with one mutation, deer marker using Ch1_Deer, knoll chest gear piece

## v0.6.16: Ch1 expansion C: Z02 to Z04 variety and Remembrance (2026-12-07)
Z02, Z03 and Z04 each test a different verb, with a river route choice, varied fights, ghoul deeds and the Remembrance deed, by 2026-12-11.

- T-675 Z04 near-silence, 3 keepsake bodies deed, lone edge ghoul, lit torch at the arena edge

## v0.6.15: Ch1 expansion B: road, Scruff and the opening choice (2026-12-07)
Z01 and the start of Z02 show the full game's intent: a weapon choice, road storytelling, Scruff finding a secret, a first lock-on ambush and a visible boss landmark, by 2026-12-10.

- T-661 Hook the 24 new cues to boar, bow, bloom, torch, hollow, ghoul and boss events
- T-668 Z03 encounters from markers: patrol boar, 3-boar sounder, ghoul with shootable torch, ghoul deeds
- T-669 Scruff leads to the off-road hollow; per-player lean-to cache; co-op ledge cache
- T-670 First-actor-wins shared props with per-player records; camera frames both; 'Together.'
- T-640 Start armed, bow gift at W1, bow friction, Z01 post-fight order
- T-643 Ch1 Low Road and Z03/Z06 fights: Tana stages, scar, dressing, boars, ghoul, deer, stag, staff chest
- T-667 Spawn the Z01 lone boar and Z02 sleeping boars from markers; shootable bloom gate
- T-674 Road glimpses, 3 torch makes, W1-W5 scratched lines from data, waymark cards, flag check

## v0.6.14: Ch1 expansion A: foundations and blockers (2026-12-07)
The shared building blocks, co-op fixes and prerequisites exist so every later Ch1 beat can be built safely, by 2026-12-08.

- T-635 Ch1 has no pickup spawner; caches and keepsakes must be per player and saved
- T-636 Field fights are spiders only; add a wild boar and fix CoOpScale
- T-637 Only a boss teleport exists, and it moves only the primary player
- T-654 Keep boss numbers; phase 3 to 4 attacks; +0.2 s windup after 2 wipes; hit cancels restore
- T-655 GuideLines.cs: per-zone urgency curve; rewrite lines that break her voice
- T-662 Move/add/remove markers in mkch1.mjs for boars, hollow, scar, torches, bow gift; regenerate
- T-663 Static 561-vertex boar to a Generic-rigged game creature with 6 clips; ask before Blender
- T-666 Ch1 dev tools: per-beat teleports, deed and flag setter, save dump

## v0.6.13: Ch1 music and audio mood (2026-12-06)
Chapter 1 has proven-rights music, beds and effects that carry its tension and emotion, with silence used as a tool, ready before the 2026-12-13 freeze.

- T-612 Ch1 music pack: import, wire and credit the six demo cues
- T-616 Ch1 audio mood pass: silence, ducking, tension state, death and dead ring
- T-621 Source Ch1 demo audio: music (Suno) and recorded effects, in priority order

## v0.6.12: Ch2 The Climb: code scaffold from design (2026-12-05)
Ch2 zones, objectives, deeds, boss logic and the climb verb exist as tested code driven by design/ch2-climb.md, ready for scene and art work.

- T-603 Herd-Mother boss logic: phases, brood spawns, restore, kill, skip
- T-604 Climb verb: grip and vertical traversal rules as tested code
- T-605 Ch2 data: zones, objectives, deeds and callbacks as tested code

## v0.6.11: Ch1 AA polish: fully polished playable demo (2026-12-05)
Chapter 1 plays start to finish at AA standard: readable, performant, audio and visuals complete, no rough edges.

- T-602 Ch1 load time and chapter streaming review
- T-585 Ch1 perf pass: draw calls, tree LOD, fog and shadow cost
- T-586 Ch1 props audit: spacing, floating and clipping in dressing and scatter
- T-587 Ch1 audio completion: Shade snarl, stone scrape, ambience wiring
- T-588 Ch1 readability pass: HUD, prompts, text and onboarding clarity
- T-589 Ch1 robustness: death, retry, restart and edge-case flows
- T-590 Refactor oversized Ch1 files flagged by health guard
- T-591 Save and load tests: mid-chapter state for one and two players
- T-592 Co-op follow-ups: drag resume, ending owner, primary-player reads
- T-593 Whole-game allocation and Update-loop audit outside Ch1
- T-595 Ch1 accessibility: subtitles, hold-or-toggle, colour-safe cues
- T-596 Split/simplify worst-scoring Assets/Game files; behaviour unchanged, tests green
- T-597 Ch1 combat fairness review: Shade and boss timings, damage and stamina tables
- T-598 Co-op camera edge cases: lock-on, collision and cutscene cameras in split-screen
- T-599 Test coverage gaps in Ch1 and co-op: list and fill the largest
- T-600 Per-player input glyphs and pad disconnect messaging
- T-601 Co-op join and leave polish in menu and in game

## v0.6.10: Local co-op: two players on one screen (2026-12-05)
Two players can play Chapter 1 together on one machine with split-screen, per-player input, HUD, saves and shared encounters, without changing single-player behaviour.

- T-579 Co-op 2: spawn a second player in Ch1
- T-580 Co-op 5: menus, saves and shrine rest for two players
- T-581 Co-op 6: finish Ch1 with two players
- T-583 Co-op 3: split-screen cameras and per-player HUD
- T-584 Co-op 4: enemies, Tana and encounters react to both players
- T-578 Co-op 1: per-player input source and joined devices

## v0.6.9: Ch1 human work: art, audio, decisions, playtest and submission (2026-12-03)
Everything only the author can do to make Ch1 finished and submitted. Four tickets, done in order: A supply assets, B decide and tune, C playtest and build, D rights and application. Fellowship submit 2026-12-17.

- T-549 Main menu stage: permanent idle, and bg_002 on the start screen
- T-550 Player models: weld, weight once, split by region, proper materials
- T-551 Exactly one AudioListener, enforced by a guard instead of per-caller Claim

## v0.6.8: Chapter streaming (2026-12-03)
Chapters stream into each other at run time using world.json offsets and sidecar tiles

- T-437 Stream chapters into each other at run time using the world.json offsets and sidecar tiles

## v0.6.7: Ch1 release candidate (2026-12-03)
Release 7 of 7, ships 2026-12-15. A clean standalone build of the finished chapter. Tester sessions, the scorecard re-run and the submission work are backlog tickets, not part of this milestone, so they never hold up a release.

- T-474 Hard-blocker triage and feature freeze

## v0.6.6: Ch1 story beats, showpieces and UI (2026-12-03)
Release 6 of 7, ships 2026-12-13. The four showpieces and every zone beat land, with title, intro, HUD and end card at the same finish.

- T-467 Opening two minutes and the dying pilgrim deed
- T-468 Guide corruption arc and the two fair-play seeds
- T-469 Boss ending: body mark change and the themed ability
- T-470 Look-back and the state dev command
- T-498 Unify all Ch1 UI in one uGUI MenuKit style and show the Made with Unity logo on the main menu

## v0.6.5: Ch1 audio and music (2026-12-03)
Release 5 of 7, ships 2026-12-11. Sound leads the read in every zone and the mix feels finished.

- T-462 Ambient beds per zone and state
- T-463 Fill SFX gaps and footsteps by surface
- T-465 Guide corruption cues and vocal sounds
- T-480 Rebalance cue vs ambience gains, add ambience ducking, one shared level table

## v0.6.4: Ch1 combat feel and encounters (2026-12-03)
Release 4 of 7, ships 2026-12-10. Fights are weighted, fair and readable from the first hit.

- T-459 Ch1 encounter data to D-058
- T-460 Guide boss three phases and the kneel choice
- T-461 Pacing and difficulty tuning
- T-457 Hit feel pass
- T-458 Telegraphs and sound cues for every Ch1 enemy

## v0.6.3: Ch1 characters, creatures and animation (2026-12-03)
Release 3 of 7, ships 2026-12-08. No placeholder rigs or default animations are visible in Ch1.

- T-451 Guide model and rig from the approved T-pose sheet
- T-452 Guide corruption stages and body mark
- T-453 Dying pilgrim and dead ring NPC variants
- T-454 Ch1 creature models in three states
- T-455 Player animation set
- T-456 Guide and creature animation

## v0.6.2: Ch1 look: lighting, fog, sky, state looks and dressing (2026-12-03)
Release 2 of 7, ships 2026-12-06. Every Ch1 zone reads as art-directed and matches the approved concept art in dark, balanced and light.

- T-449 Hand-placed dressing pass for every Ch1 zone
- T-450 Hold 60 fps in every Ch1 zone and build the concept match capture list
- T-479 Ch1 analytic volumetric fog pass behind IZoneFog, fed by per-zone profile fog values
- T-445 Lighting profiles for Z01 and Z02
- T-446 Lighting profiles for Z03 and Z04
- T-447 Lighting profiles for Z05 and Z06
- T-448 Dark, balanced and light looks from one level

## v0.6.1: Ch1 quality bar and gap audit (2026-12-03)
Release 1 of 7, ships 2026-12-03. Define what uniform AA means for Chapter 1 and find every gap against it without needing a human playthrough. Milestones ship in order; anything that does not block development stays unassigned.

- T-438 Write the Ch1 quality bar and scorecard
- T-439 Audit Z01 Road Start and Z02 Riverbend against the quality bar
- T-440 Audit Z03 Waystation Yard and Z04 The Hollow against the quality bar
- T-441 Audit Z05 Cliff Foot, Z06 Arch Knoll, boss, UI and end card against the quality bar
- T-442 List every visible placeholder in Ch1
- T-444 Rank the punch list and rewrite the tickets for M-009 to M-013

## v0.6.0: QA scenario overhaul (2026-12-03)

- T-424 QA rebuild 1/3: QaManifest framework, world suite, delete old scenarios
- T-475 QA rebuild 2/3: character and cast suites (rest poses and animations)
- T-476 QA rebuild 3/3: ui suite

## v0.5.0: Chapter 1 playable area: The Low Road (2026-12-02)
Ch1 plays from the road start to the guide boss and the exit to Ch2 in a standalone build, with the guide travelling with the player and corrupting in real time.

- T-410 Ch1 deed payoff: look-back at the exit shows the valley in its changed state
- T-411 Dev command to force the Ch1 valley into dark, balanced or light for the video
- T-412 Ch1 deed rewards: guide senses (kill and restore) and the keepsake items
- T-415 Ch1 NPC bodies: player rig for the guide and all NPCs, with she pronouns
- T-418 Ch1 as the demo: Start launches Ch1 with intro, controls, objectives and a clean quit
- T-419 Ch1 dusk ambience, boss music crossfade and rights list
- T-420 Storyboard zones: Ch1 zone by zone beats and Ch2 to Ch7 zone lists
- T-422 Ch1 intro, controls screen, objective prompts and clean quit
- T-423 Ch1 footsteps by zone surface, guide corruption cue and combat feedback
- T-395 Ch1 terrain: build with unity-tools and import into Unity
- T-396 Ch1 look: terrain shader, procedural textures, water and dusk atmosphere
- T-397 Ch1 shrines, teaching prompts and data-driven small encounters
- T-398 Ch1 guide boss: three phases and restore, kill or skip ending
- T-399 Ch1 guide escort, real-time corruption and the dying pilgrim deed
- T-400 Ch1 QA scenario, standalone build check and asset rights list
- T-401 Human checks M-006: Ch1 playtest and rights confirmation
- T-407 Model and rig the Ch1 guide body with corruption overlay layers
- T-408 Ch1 body mark: show the guide outcome on the player
- T-409 Ch1 exit and end card: Chapter 2 The Climb

## v0.4.1: M-004 carry-over (2026-12-02)
Tickets not finished when M-004 shipped.

- T-402 Delete skill casting, Mend and the skill hotbar (D-059 step 1)
- T-403 Trim skill catalog to restoration nodes and remove skill point grants (D-059 step 2)
- T-404 Drop skill points from SaveData and ContinueSave; old saves still load (D-059 step 3)
- T-405 Show only the Restoration tab in the tree menu and fix CharacterMenu references (D-059 step 4)
- T-384 Decide and record Unity code conventions and enforce them with editorconfig
- T-392 Move shipping gameplay out of Sandbox and rename ambiguous members

## v0.4.0: Unity fellowship demo and showcase (2026-11-29)
A polished 5-10 minute Area 1 demo, standalone build and 60-90 second showcase video for the Unity fellowship application due 2026-12-18.

- T-364 Boss rework 5/8: Ground Pound and stalactites
- T-365 Boss rework 6/8: roar and corrupted sparks
- T-367 Boss rework 8/8: ground protrusions VFX
- T-166 Tab target lock with flick swap and reticle
- T-189 Monkey: choose or make the cave audio: ambience, fall, splash, swimming, spiders, smith boss music
- T-193 Wire the chosen cave audio: ambience, fall, splash, swimming, spider and smith boss music
- T-203 Replace geometry webs with alpha-card web sheets and add moss and rubble dressing
- T-204 Measure and budget Area 1 rendering: LODs, culling, batching, frame cost
- T-205 Deliver a sculpted cave rock kit or pick a free pack for Area 1
- T-206 Integrate the delivered rock kit into the Area 1 generator and materials
- T-207 Add a one-command Area 1 art build and importer config
- T-209 Match Area 1 collision to the visual cave so players and mobs hit what they see
- T-211 Decide and build the Area 1 climbables, ledges and blocked overlook from the map
- T-212 Decide how M-004's authored-scene criterion applies to the code-built Area 1
- T-213 Remove the stray grey shape in the Black Lake zone
- T-214 Round the Area 1 ramps and doorways so they read as organic cave passages
- T-215 Vary the Area 1 pillar thickness and shape so cover looks natural
- T-229 Load Area 1 zones, links and features from scene.json instead of hardcoded Area1Map constants
- T-249 Mobs alert and wake group mates in radius
- T-253 Add Flee and Enrage enemy states: mob groups scatter on alpha death, creatures frenzy at low health
- T-261 Graded alert channel: Hear event, Suspicious and Investigate, IsUnaware
- T-262 Spider variants: seeded scale, age tint and moult
- T-263 Spider roles and the Area 1 zone spawn table
- T-264 Nest set dressing generator: husks, cocoons, egg sacs, shed skins, wrapped explorer
- T-265 Web tripwires on nest curtains: shake, Hear, cut and persist
- T-266 Condensation beads on silk catch the player glow
- T-267 Roaming and guard behaviour for spiders: zone-bound roam, guard point and leash
- T-268 Wrapped explorer prop and spiderling critters in the nest
- T-269 Listening pauses and an outer-sense tell so spider senses are readable
- T-271 Continue with cave gen realism Area1
- T-299 Gate dev tools behind a development build
- T-300 Frame pacing and one slice quality tier
- T-301 Audio manager and missing sound hooks
- T-302 Gate Cavern corrupted and restored states
- T-303 Shaft light as a directional light with hole mask
- T-309 Restoration tree nodes: hold time, HP threshold, boss window
- T-312 Boss fight shaped by zone step and alignment
- T-333 Cave cleanup 1/3: CorruptionSpot registry and per-spot corruption fade
- T-338 Hit sparks on every hit, restoration burst on the large creature; parry flash reuses ParryFeedback
- T-339 Title screen, short intro text and end card frame the Area 1 demo
- T-340 Record the 60-90 second showcase video from the Area 1 standalone build
- T-356 Cave cleanup 2/3: player light and restore clean spots, saved across load
- T-357 Cave cleanup 3/3: smith sends player back to the cave and reacts when clean
- T-360 Boss rework 1/8: slow walk, strip speed scaling
- T-361 Boss rework 2/8: ground telegraph markers
- T-362 Boss rework 3/8: player knockback and burn
- T-363 Boss rework 4/8: Jumping Smash
- T-366 Boss rework 7/8: corruption smoke VFX
- T-368 Fix lock-on stuck and camera glitch when the target dies or restores too fast

## v0.3.0: Internal demo and showcase (2026-11-28)
A major-release playable demo for close friends: play Area 1 start to finish, fight with each weapon and shield, level up once to see the growth system, manage inventory, and send tester reports.

- T-293 Clean menus
- T-313 Save restoration state
- T-328 Activity-driven prompts that vanish once done; stamina lesson without forced drain
- T-332 bow control behaviour change
- T-334 Lore items are picked up when found into inventory and glow gold instead of the normal loot glow
- T-336 Chests glow while not empty; a chest exists per equipment slot (helmet, chest, legs, boots, hands)
- T-337 Fix boss lock-on camera framing only his chest; QA scenarios must use the real boss model
- T-051 Central structure
- T-052 Pure-C# area restoration meter raised by restoring the area's large creature, drawn as HUD bar and world palette
- T-053 Area unlock gate
- T-054 Area 1 layout
- T-055 Ordered teaching encounters: stamina, then parry, built from code
- T-056 Save and load progress
- T-057 Data-driven XP curve; kills grant XP; level-up gives 2 attribute and 1 skill point
- T-058 Attributes and derived stats
- T-059 Skill definitions with light/balance/shadow variants, path+weight prerequisites, JSON loader; demo catalog of a few skills
- T-060 Skill tree UI
- T-065 Character screen and save
- T-066 Gear items and slot model; demo uses mainhand and offhand, equipping feeds stat modifiers
- T-068 Inventory and equip UI
- T-070 Demo starter loadout: one of each weapon type and a shield, code-defined, given at start, with tests
- T-073 Tester feedback capture
- T-140 Placeholder large creature in Area 1 restored by an in-fight mechanic, no cutscene
- T-141 Area 1 boss: the large creature is weakened in stages and its balance restored, finale ends the fight
- T-151 Fix CombatAnimations import warnings listed in Animation Import Settings > Import Messages
- T-152 Move Area 1 Restoration bar clear of player bars (grey bar from FB-018)
- T-153 Full-width XP bar fixed at top of screen; player bars sit below it
- T-154 Placeholder XP values per mob type and XP granted on kill
- T-155 Area 1 mob areas in order: foxes, spiders, skeletons, then boss arena
- T-156 Gear chest before first mob area: opens on interact, auto-equips sword and shield
- T-157 On-screen prompts for new behaviours: chest, level-up menus, boss recovery
- T-158 F1 help lists every control including menus and debug keys
- T-159 Demo fixes: Area 1 mobs, boss, menus, controls, tuning
- T-160 Add the Lumb.QaScenarios assembly and the first QA scenario, sandbox-spawn
- T-161 Add death-and-revive and enemy-hit QA scenarios with a fresh sandbox before each scenario
- T-162 Boss camera pulls back and raises near large enemies
- T-163 Wire the provided parry feedback art: telegraph cue, parry window and result feedback
- T-164 Mob perception: field of vision, range and stealth modifiers
- T-165 Mob aggro state
- T-172 Attribute points update real player stats
- T-173 Ember Touch skill: real description and heal for mana
- T-174 Parry input: buffer RMB and stop panic-click whiff chains
- T-175 Wire the provided enemy attack models and animations so wind-up is readable
- T-176 Enemy attacks can miss based on dodge chance and enemy accuracy, with a MISS popup
- T-178 Monkey: Area 1 map layout and concept art for the underground cave
- T-179 Monkey: find a large well asset for the opening scene
- T-180 Area 1 is an underground cave: very dark with a faint player glow
- T-181 Opening: player is pushed down a well, falls and lands undamaged in an underground lake
- T-182 Lake swimming and shore climb-out
- T-183 Lootable corpse with sword and shield replaces the gear chest
- T-184 Tunnel from the shore to the spider cavern
- T-185 Spider infested cavern encounter
- T-186 Smith NPC boss: fight and restore, replacing the large creature
- T-187 Exit: climb out of the cave to the surface after the smith
- T-188 Monkey: choose cave look: ambient colour, player glow colour and strength, rock and water materials
- T-190 Monkey: provide the lootable corpse model
- T-191 Monkey: design and provide the smith NPC boss: model, rig, animations, name and look
- T-192 Monkey: direct the opening scene: who pushes, the shove animation and any title or splash text
- T-194 Monkey: provide parry feedback art: telegraph cue and parry result effects and sounds
- T-195 Monkey: provide enemy models and attack animations with a clear wind-up pose then strike
- T-196 Greatblade and Dagger are equippable gear and usable in combat
- T-197 Art: Bow and Staff models with hand sockets and pickup versions
- T-198 Bow and Staff are equippable gear and usable in combat
- T-216 Show the well model in the opening push scene
- T-217 Keep the player grounded when leaving water
- T-218 Screen crosshair becomes a 4px dot hidden while locked on
- T-219 Make the combat target reticle brighter
- T-220 Attack or block while sheathed unsheathes and acts
- T-221 Boss wields the Double Hammer
- T-222 Boss phase 2 below 60 percent HP
- T-225 Play Freefall while the player falls in the opening
- T-226 Auto lock-on and auto-target behaviour
- T-227 Write game progress to the save file on level-up and smith outcome
- T-228 Enable Continue on the main menu and restore saved progress from the save file
- T-230 unity-tools scene_mesh: pillar diameters, link arches, Col_ proxies, alpha webs, kit LODs
- T-231 Calm the dancing and flickering lights on the Black Lake water surface
- T-232 Make lighting consistent across the lower-level cave zones
- T-233 Round the square-looking slopes and tunnels in Area 1
- T-235 Skills screen says Mend is already assigned to 1 before it is unlocked or assigned
- T-236 Fix spiders disappearing or floating when they traverse slopes
- T-239 Attack token pool caps simultaneous attackers at 2; the rest circle or hold guard
- T-244 Scale spiders to 2.5x their current size so they read as threats, not something to step on
- T-245 Swap telegraph, parry and block spheres for enemy body glow, readable in dark caves
- T-247 Teach stamina then parry with ordered on-screen prompts, parry only after stamina lesson
- T-248 Area 1 Balanced lighting state for the QA world shots
- T-250 ZoneLights table gives all 12 zones tight coloured lights; 4-light floor test; zone shots
- T-255 Decide ambient limit: criterion says 0.03, code and tests use 0.63/0.7
- T-257 tutorial text
- T-258 lock player in boss fight
- T-259 source audio
- T-260 Split EnemyController so alert, token and flee work do not collide
- T-272 teleport for dev/debugging
- T-274 Standalone build with a bootstrap scene
- T-275 Rewrite Wanderer and shrine lore for the dark zone
- T-276 Decide alignment numbers, rewards and kill vs restore feedback
- T-277 Restoration core action and restore-or-kill prompt
- T-278 Alignment value, save field and outcome shifts
- T-280 SliceConfig asset and Slice scene
- T-281 Rename OvergrownHollow to Shade Aquifer and retheme dark
- T-282 Design the branching skill tree for one path
- T-283 Design the smith boss: phases, mechanics and dialogue
- T-284 Smith boss: restore-only, phases, dialogue and arena lock
- T-285 Design and source the camp: layout and kit assets
- T-286 Place chests, collectibles and lore in empty chambers
- T-287 Collectible and lore system with hidden chests
- T-288 Decide climb and crawl locations and rules
- T-289 Climb and crawl traversal
- T-290 Rebuild the skill tree as a branching tree
- T-291 Exit walk and camp beat
- T-292 UI foundation and HUD off IMGUI
- T-296 Visible attunement on the player and the zone
- T-297 Design attunement and zone-state visuals
- T-298 Decide the menu and HUD visual direction
- T-306 Zone balance steps with equal kill and restore shifts
- T-307 Zone steps cut respawns and aggro
- T-308 Restoration essence currency
- T-310 Spider collectible after 7 restores
- T-311 Boss restore windows: 3 phases, no kill
- T-315 Verify and close the restoration code in Unity
- T-316 Fix restore feedback from T-315 playtest
- T-318 Rethink the orange forge light in the Gate Cavern boss arena
- T-321 Author distinct restore vs kill audio and reaction (T-278 follow-up)
- T-323 Climb/crawl clips, controller params, Area 1 placement
- T-326 Run bootstrap scene creation and Windows build, then launch exe

## v0.2.0: Testable demo: movement and combat (2026-11-22)
A playable demo where a tester moves and fights enemies of each affinity and can judge how movement, parry and combat feel.

- T-031 Remove the shadow command system
- T-032 Remove Brand abilities and Attunement
- T-033 Stamina
- T-034 Hit detection and damage
- T-035 Block
- T-036 Parry and riposte
- T-037 Enemy attack telegraphs
- T-038 Enemy AI basics
- T-039 Affinity damage table
- T-040 Cure and kill resolution
- T-041 Provide player model
- T-042 Provide locomotion animations
- T-043 Provide combat animations
- T-044 Animation wiring
- T-045 Provide weapon and shield models
- T-046 Provide enemy animations
- T-047 Movement tuning pass
- T-048 Test arena
- T-049 Weapon data
- T-050 Demo creatures
- T-074 Player visual setup builder
- T-075 Generate player assets in Unity
- T-085 Roll animation plays fully and correctly; crouch cancels on jump
- T-086 Combat test wiring: player attack, block and parry work against demo enemies in sandbox
- T-087 Interact key (E) picks up sword and shield from a sandbox table
- T-088 HUD shows health, mana and stamina bars for the player
- T-089 Sandbox buttons: reset enemies and toggle enemies active/inactive
- T-090 Death locks player control, enemies go idle; reset fully restores player
- T-091 Sandbox help in solid window toggled by F1; reset key is plain F5
- T-092 Fix attack and block animations driving leg instead of arm/weapon
- T-093 Roll animation plays in full and reads as a roll, not a dive
- T-094 Sword and shield appear on player model when picked up/equipped
- T-095 Centre crosshair ring; items targeted and pickable only when ring is over them
- T-097 Sandbox: F2 toggles enemy AI, F5 only reset, remove on-screen reset/enemies buttons
- T-098 Controls window: heading, player controls first then debug, RMB block without description
- T-099 Player bars positioned top left with a gap below the help hint area
- T-100 Floating health bars above creatures; killed creatures go idle
- T-101 Use supplied Sword.fbx and Shield.fbx on player and pickups with correct socket placement
- T-103 Player bars anchored top of screen; creature health bars always face the camera
- T-104 Enemy AI starts off in sandbox; F2 still toggles it
- T-105 Esc pauses the game: Paused window with Resume button
- T-106 Sword and shield pickups are opaque in world and can be picked up with E
- T-107 Crouch stays active through roll; LMB attack or RMB block cancels crouch
- T-108 Player hits deal damage to creatures; fix hitbox/collision so swings connect
- T-109 Investigate attack/block animations lifting the left leg; fix retarget or mask in the clips
- T-110 Player bars left aligned on screen, top left
- T-111 Creature health bars face the actual gameplay camera
- T-112 Esc pause shows dim overlay behind Paused window and freezes all game input, camera and time
- T-113 Fix hits on creatures not reducing health; floating health bars update
- T-114 Death shows YOU DIED overlay with centred Revive button that does the F5 reset
- T-115 Controls help uses 'input | action' format and 'Mouse | control camera'
- T-116 Fix odd falling-like player animation on initial load and after Resume
- T-117 Sprint drains stamina; empty stamina reverts sprint to walking
- T-118 X sheathes/unsheathes equipped sword and shield by hiding/showing them
- T-119 In-combat/out-of-combat state; health slowly regenerates out of combat
- T-120 Player collides with enemies, creatures and NPCs
- T-121 Camera can look straight up, moving close to player to stay above ground
- T-122 Lock cursor on start; Esc releases it, click re-locks
- T-123 Player and enemies block each other as solid bodies
- T-124 Fix X sheathe: weapon and shield in hand sockets actually hide/show
- T-125 Fix attacks (sword and fists) dealing no damage to monsters
- T-126 Pure target selector: toggle, nearest in front, clear on death/range
- T-127 YOU DIED stays red on hover; Resume and Revive buttons share one style
- T-128 Implement Hybrid Target Lock-On System
- T-129 Attacking while locked on turns player to face target first
- T-130 Investigate why attacks/hits still do not damage monsters (do first)
- T-131 Locked-on player keeps facing target while moving
- T-132 Resume button matches Revive style, not faded by overlay
- T-133 Target choice uses crosshair when several targets nearby
- T-134 Monsters avoid or climb over world obstacles
- T-135 Player cannot push monsters; monsters push the player
- T-136 Dead player: camera locked, A/D turn, vertical angle fixed
- T-137 Throwaway monkey ticket
- T-138 Monsters cannot damage each other; only the player takes creature hits
- T-139 Roll grants i-frames and is slower; jump back travels a shorter, realistic distance

## v0.1.0: Early prototype (2026-11-20)
Reach a playable demo with barebones behaviour and minimal assets.

- T-021 Build simple humanoid body model for the player from code primitives
- T-023 Design starting abilities and actions for the character
- T-024 Design revised control scheme (keyboard and mouse)
- T-025 Add simple scene shapes (cubes, pillars, ramps, steps) for judging movement
- T-028 Hold-to-sprint on Shift, persisting until released
- T-029 Fix crouch: crouch mode lowers capsule and slows movement
- T-030 Rebind dodge/roll and make it visible

