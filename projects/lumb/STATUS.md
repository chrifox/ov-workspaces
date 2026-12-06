# lumb status

Purpose: 3rd person grimdark action RPG with hard, fair, stamina-and-timing combat, where the world remembers what you did and you can see it on your body. Core question: what will you pay, and who pays for it?
Audience: Players who want authorship and mastery: a visibly changing protagonist, dense reactive characters, freedom of method, lasting consequences, and choices worth debating with a friend (2-player co-op).
Feel: Heavy and serious, with rare glimpses of wonder at key moments; lighting does the heavy lifting; short readable fights; the world visibly reacts to you.
Principles: Light and shade are both forms of surrender, neither good nor evil; corruption is bad for the world, not evil in intent; depth over breadth; replay value; gameplay over cutscenes; AA quality standard.
Non-goals: No open world, no point-buy attunement, no alignment meter, no respec of attunement, no loot treadmill, no hidden protagonist past, no voiced protagonist, no photoreal art, no controllable or party companions in v1 (Ch1 has one scripted escort, the guide).

## Now: M-021 Ch1 expansion A: foundations and blockers
0 of 13 tickets done.

Goal: The shared building blocks, co-op fixes and prerequisites exist so every later Ch1 beat can be built safely, by 2026-12-08.

Exit criteria:
- Co-op boss bug, boss lines, credits screen and sound fixes are merged
- A per-player cache and keepsake interactable, stone text, ambush tell, cur spawn path and the co-op scaling fix exist with tests
- Per-beat dev teleports, a deed and flag setter and a save dump exist

Open:
- T-635 [draft] Ch1 has no pickup spawner; caches and keepsakes must be per player and saved
- T-636 [draft] Field fights are spiders only; add a wild boar and fix CoOpScale
- T-637 [draft] Only a boss teleport exists, and it moves only the primary player
- T-638 [draft] No random mobs: every enemy has a reason, place, tell and verb
- T-653 [draft] Draft copy exists; the voice must be yours
- T-654 [draft] Keep boss numbers; phase 3 to 4 attacks; +0.2 s windup after 2 wipes; hit cancels restore
- T-655 [draft] GuideLines.cs: per-zone urgency curve; rewrite lines that break her voice
- T-656 [draft] One lone ghoul at the Z04/Z05 edge breaks the silence; one lit torch at the arena edge
- T-657 [draft] First-actor-wins shared props, per-player records, camera frames both, 'Together.'
- T-658 [draft] Make or source a wild boar: idle, walk, charge, sleep, hit, death; save the terms
- T-659 [draft] Pick CC0 clips for the 24 new cues on audio/board.json; log in proof-log.csv
- T-660 [draft] Make or approve images from design/ch1-concept-briefs.md; no new Tripo/CGTrader before terms saved
- T-661 [draft] Hook the 24 new cues to boar, bow, bloom, torch, hollow, ghoul and boss events

## Milestones
- M-001 Early prototype: shipped v0.1.0 on 2026-11-20 (7/7)
- M-002 Testable demo: movement and combat: shipped v0.2.0 on 2026-11-22 (75/75)
- M-003 Internal demo and showcase: shipped v0.3.0 on 2026-11-28 (124/124)
- M-004 Unity fellowship demo and showcase: shipped v0.4.0 on 2026-11-29 (49/49)
- M-005 M-004 carry-over: shipped v0.4.1 on 2026-12-02 (6/6)
- M-006 Chapter 1 playable area: The Low Road: shipped v0.5.0 on 2026-12-02 (19/19)
- M-007 QA scenario overhaul: shipped v0.6.0 on 2026-12-03 (3/3)
- M-008 Ch1 quality bar and gap audit: shipped v0.6.1 on 2026-12-03 (6/6)
- M-009 Ch1 look: lighting, fog, sky, state looks and dressing: shipped v0.6.2 on 2026-12-03 (8/8)
- M-010 Ch1 characters, creatures and animation: shipped v0.6.3 on 2026-12-03 (6/6)
- M-011 Ch1 combat feel and encounters: shipped v0.6.4 on 2026-12-03 (5/5)
- M-012 Ch1 audio and music: shipped v0.6.5 on 2026-12-03 (4/4)
- M-013 Ch1 story beats, showpieces and UI: shipped v0.6.6 on 2026-12-03 (5/5)
- M-014 Ch1 release candidate: shipped v0.6.7 on 2026-12-03 (1/1)
- M-015 Chapter streaming: shipped v0.6.8 on 2026-12-03 (1/1)
- M-016 Ch1 human work: art, audio, decisions, playtest and submission: shipped v0.6.9 on 2026-12-03 (3/6)
- M-017 Local co-op: two players on one screen: shipped v0.6.10 on 2026-12-05 (7/7)
- M-018 Ch1 AA polish: fully polished playable demo: shipped v0.6.11 on 2026-12-05 (17/17)
- M-019 Ch2 The Climb: code scaffold from design: shipped v0.6.12 on 2026-12-05 (5/5)
- M-020 Ch1 music and audio mood: shipped v0.6.13 on 2026-12-06 (3/3)
- M-021 Ch1 expansion A: foundations and blockers: active (0/13)
- M-022 Ch1 expansion B: road, Scruff and the opening choice: planned (0/5)
- M-023 Ch1 expansion C: Z02 to Z04 variety and Remembrance: planned (0/3)
- M-024 Ch1 expansion D: set pieces and secrets: planned (0/3)
- M-025 Ch1 expansion E: herbs (stretch): planned (0/1)

## Waiting for you
0 tickets, 0 draft specs. Unassigned open tickets: 8.

## Recent decisions
- D-110 2026-12-06 [T-658] Boar model is human work; 24 new SFX cues are on audio/board.json (group Sound effects, T-659); briefs in design/ch1-concept-briefs.md (T-660).
- D-111 2026-12-06 [T-638] Ch1 plan 2026-12-06: master record is design/ch1-plan.md; sword and shield start, bow at W1, no hostile dogs (boar), Z02 enemy-free; tickets stay draft.
- D-112 2026-12-06 [T-627] Journal cards show at S2; equip teach is a single toast.
- D-113 2026-12-06 [T-653] Copy is draft; staff stays on the ground on a kill unless the author says otherwise.
- D-114 2026-12-06 [T-658] Boar model is human work; 24 new SFX cues are on audio/board.json (T-659); briefs in design/ch1-concept-briefs.md (T-660).
