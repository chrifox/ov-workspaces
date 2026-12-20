# lumb status

Purpose: 3rd person grimdark action RPG, story-driven and player-led. The world remembers your deeds and you see them on your body. Core question: what is the cost, and who pays it? Quality bar: AA to AAA, as good as we can make it; placeholder-grade work is not done.
Combat and builds: tight, clean, readable stamina-and-timing combat, short fights, fair telegraphs. Every weapon is unique (own moveset and abilities); builds have identity; gear differs in feel, never power tier. No heavy attacks or flashy spins.
Co-op: local co-op for two players is a core pillar of game 1 (D-176); solo is always complete and co-op never blocks a beat.
Agency: premise and stakes are authored, method is the player's. Deeds over meters and cutscenes; choices never labelled; consequences stick; replay value. Minimal hand-holding, never confusing: teach through level design, light, sound and one in-scene prompt at a time; no quest markers or text walls; a failed player can see why.
Feel: heavy, serious, rare wonder; lighting carries it. Light and shade are both surrender, neither good nor evil; corruption harms the world, not out of malice. Depth over breadth.

## Now: M-043 Full game 1: Foundations
0 of 8 tickets done.

Goal: Make data, saves, input, localisation, UI and settings safe and data-driven so the rest of the full game can be built on them.

Exit criteria:
- Every ticket in the milestone landed or deferred with a reason

Open:
- T-944 [ready] Save safety: tombstone renames, essence refund, integrity, async saves, golden saves
- T-945 [ready] Move items, weapons and collectibles to authored data with an item instance model
- T-946 [ready] Replace global singletons with per-session context; seeded RNG, fixed tick, instance services
- T-947 [ready] Route all gameplay input through Input System actions with per-player rebinding and glyphs
- T-948 [ready] Localisation pipeline with keys, glossary and a pseudo-locale, plus the new-terms copy pass
- T-950 [ready] Balance tooling: TTK, DPS and essence matrix with a power-budget validator
- T-951 [ready] Purge primitives and PlaceholderLabel from release builds with a CI exclusion check
- T-968 [ready] Settings: versioned file, revert-on-apply, safe area, UI scale, colour-blind, subtitles, HUD

## Milestones
- M-001 Early prototype: shipped v0.1.0 on 2026-11-20 (0/0)
- M-002 Testable demo: movement and combat: shipped v0.2.0 on 2026-11-22 (0/0)
- M-003 Internal demo and showcase: shipped v0.3.0 on 2026-11-28 (0/0)
- M-004 Unity fellowship demo and showcase: shipped v0.4.0 on 2026-11-29 (0/0)
- M-005 M-004 carry-over: shipped v0.4.1 on 2026-12-02 (0/0)
- M-006 Chapter 1 playable area: The Low Road: shipped v0.5.0 on 2026-12-02 (0/0)
- M-007 QA scenario overhaul: shipped v0.6.0 on 2026-12-03 (0/0)
- M-008 Ch1 quality bar and gap audit: shipped v0.6.1 on 2026-12-03 (0/0)
- M-009 Ch1 look: lighting, fog, sky, state looks and dressing: shipped v0.6.2 on 2026-12-03 (0/0)
- M-010 Ch1 characters, creatures and animation: shipped v0.6.3 on 2026-12-03 (0/0)
- M-011 Ch1 combat feel and encounters: shipped v0.6.4 on 2026-12-03 (0/0)
- M-012 Ch1 audio and music: shipped v0.6.5 on 2026-12-03 (0/0)
- M-013 Ch1 story beats, showpieces and UI: shipped v0.6.6 on 2026-12-03 (0/0)
- M-014 Ch1 release candidate: shipped v0.6.7 on 2026-12-03 (0/0)
- M-015 Chapter streaming: shipped v0.6.8 on 2026-12-03 (0/0)
- M-016 Ch1 human work: art, audio, decisions, playtest and submission: shipped v0.6.9 on 2026-12-03 (1/1)
- M-017 Local co-op: two players on one screen: shipped v0.6.10 on 2026-12-05 (0/0)
- M-018 Ch1 AA polish: fully polished playable demo: shipped v0.6.11 on 2026-12-05 (0/0)
- M-019 Ch2 The Climb: code scaffold from design: shipped v0.6.12 on 2026-12-05 (0/0)
- M-020 Ch1 music and audio mood: shipped v0.6.13 on 2026-12-06 (0/0)
- M-021 Ch1 expansion A: foundations and blockers: shipped v0.6.14 on 2026-12-07 (0/0)
- M-022 Ch1 expansion B: road, Scruff and the opening choice: shipped v0.6.15 on 2026-12-07 (0/0)
- M-023 Ch1 expansion C: Z02 to Z04 variety and Remembrance: shipped v0.6.16 on 2026-12-07 (0/0)
- M-024 Ch1 expansion D: set pieces and secrets: shipped v0.6.17 on 2026-12-07 (0/0)
- M-025 Ch1 expansion E: herbs (stretch): shipped v0.6.18 on 2026-12-08 (0/0)
- M-026 Ch1 opening: Light Out and perception: shipped v0.7.0 on 2026-12-08 (0/0)
- M-027 Ch1 Demo Gate: proven complete, playable and polished: shipped v0.7.1 on 2026-12-11 (0/0)
- M-028 Ch1 playtest fixes 2026-12-11: shipped v0.7.2 on 2026-12-11 (0/0)
- M-029 Passive skill tree: shipped v0.8.0 on 2026-12-11 (0/0)
- M-030 Ch1 opening fight: compile, scene, kit and co-op: shipped v0.8.1 on 2026-12-13 (1/1)
- M-031 Ch1 opening: Tana lines, prompts, glimpses and audio gaps: shipped v0.8.2 on 2026-12-13 (2/2)
- M-032 Ch1 completion: boss arena and chapter audit: shipped v0.8.3 on 2026-12-13 (1/1)
- M-033 Ch1 automated gate tests and test report: shipped v0.9.0 on 2026-12-13 (66/66)
- M-034 Player feedback 2026-12-13: shipped v0.10.0 on 2026-12-14 (7/7)
- M-035 Ch1 rework 2026-12-14: shipped v0.11.0 on 2026-12-15 (7/7)
- M-036 Ch1 rework playtest: shipped v0.12.0 on 2026-12-15 (1/1)
- M-037 Playtest feedback 2026-12-16: shipped v0.12.1 on 2026-12-16 (3/3)
- M-038 Architecture cleanup: shipped v0.13.0 on 2026-12-16 (8/8)
- M-039 Playtest feedback 2026-12-16 B: shipped v0.13.1 on 2026-12-16 (10/10)
- M-040 Playtest feedback 2026-12-18: shipped v0.13.2 on 2026-12-18 (4/4)
- M-041 Bigger jobs and nice to haves 2026-12-18: shipped v0.14.0 on 2026-12-18 (24/24)
- M-042 Demo polish: first minute, scars and enemy wounds: shipped v0.15.0 on 2026-12-20 (17/17)
- M-043 Full game 1: Foundations: active (0/8)
- M-044 Full game 2: Combat and death: planned (0/5)
- M-045 Full game 3: Chapter 1 rework: planned (1/8)
- M-046 Full game 4: Co-op: planned (0/1)
- M-047 Full game 5: Art and animation: planned (0/6)
- M-048 Full game 6: Environment: planned (0/5)
- M-049 Full game 7: Audio: planned (1/3)
- M-050 Full game 8: Polish and docs: planned (0/2)
- M-051 Camera in tight spaces: planned (0/2)

## Waiting for you
0 tickets, 0 draft specs. Unassigned open tickets: 0.

## Recent decisions
- D-211 2026-12-20 [T-967] Ch1 world scope 2026-12-20 (author): five anchor areas and five small areas. Anchors: A1 plague cellar under the Z03 waystation (reference level, quarantine policy, keeper mini-boss), A2 drift mine on the Z04 to Z05 approach before the boss arena (a loop that opens a gate onto the Z04 rim path), A3 far-bank group across the Z02 river (ferryman's hut, war camp, corpse-road marsh with a marsh-walker mini-boss, two crossings), A4 Z04 rim fen and bone pit, A5 Z01 pilgrim camp. Small: Z01 hollow-way ledge, Z01 sheepfold, Z02 cut-bank cave, Z03 roof ledge, Z06 tor chambers with the war remnants. Why: Ch1 must hold up as a whole game and set the template for chapters 2 to 7.
- D-212 2026-12-20 [T-967] Optional areas may hold authored enemies and larger rewards (author, 2026-12-20); the old rule that detours add no enemies is dropped. The critical path stays completable without any detour, the Z02 road stays enemy-free apart from the two sleeping boars, and optional time is about 9 to 11 min. Amends the Ch1 world rework plan decision 4.
- D-213 2026-12-20 [T-967] Every boss and mini-boss is a kneeling Draw target with Restore or Absorb (author, 2026-12-20), so each must be a corrupted person, not an animal. In Ch1 that covers the cellar keeper, the marsh walker and the Z05 boss.
- D-214 2026-12-20 [T-967] Ch1 map is extended south for the far bank (author, 2026-12-20), and the mine sits on the Z04 to Z05 approach so it is reachable before the boss. Backstory order confirmed: the war, the plague ends it and the dead outrun the burying, the city quarantines then abandons the sick, the bargain, later pilgrims. Each plague area has its own angle: cellar is city policy, mine is who profited, marsh is who was dumped, bone pit is what happened, the seven stones are the later proper burials. The war is forgotten because it was removed, shown by objects only.
- D-215 2026-12-20 Enemy placement rule (author, 2026-12-20): enemies go where they make sense. Boars in wooded areas and plateaus, spiders in caves and dark hiding holes, ghouls where bodies would be (graveyards, burial pits, camps and wards where people died). Applied to the new Ch1 areas: ghouls in the mine's burial adit not the ore gallery, a boar in the Z01 sheepfold instead of a spider; the cellar keeper, camp ghoul, marsh walker, cut-bank spiders and the web gallery already fit.
