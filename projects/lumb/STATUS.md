# lumb status

Purpose: 3rd person grimdark action RPG with hard, fair, stamina-and-timing combat, where the world remembers what you did and you can see it on your body. Core question: what will you pay, and who pays for it?
Audience: Players who want authorship and mastery: a visibly changing protagonist, dense reactive characters, freedom of method, lasting consequences, and choices worth debating with a friend (2-player co-op).
Feel: Heavy and serious, with rare glimpses of wonder at key moments; lighting does the heavy lifting; short readable fights; the world visibly reacts to you.
Principles: Light and shade are both forms of surrender, neither good nor evil; corruption is bad for the world, not evil in intent; depth over breadth; replay value; gameplay over cutscenes; AA quality standard.
Non-goals: No open world, no point-buy attunement, no alignment meter, no respec of attunement, no loot treadmill, no hidden protagonist past, no voiced protagonist, no photoreal art, no controllable or party companions in v1 (Ch1 has one scripted escort, the guide).

## Now
No active milestone.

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
- M-021 Ch1 expansion A: foundations and blockers: shipped v0.6.14 on 2026-12-07 (8/8)
- M-022 Ch1 expansion B: road, Scruff and the opening choice: shipped v0.6.15 on 2026-12-07 (8/8)
- M-023 Ch1 expansion C: Z02 to Z04 variety and Remembrance: shipped v0.6.16 on 2026-12-07 (1/1)
- M-024 Ch1 expansion D: set pieces and secrets: shipped v0.6.17 on 2026-12-07 (1/1)
- M-025 Ch1 expansion E: herbs (stretch): shipped v0.6.18 on 2026-12-08 (2/2)
- M-026 Ch1 opening: Light Out and perception: shipped v0.7.0 on 2026-12-08 (6/6)

## Waiting for you
0 tickets, 0 draft specs. Unassigned open tickets: 4.

## Recent decisions
- D-134 2026-12-08 [T-691] QA revision 2026-12-08: authored vista per zone and one area wide, ch1-beats, player-corruption (one shot per stage, male, default state), animations always shot at balanced spread 0, thin named subset classes (ch1-vistas, ch1-beats, player-rest, player-anims, player-corruption, ch1-creatures, ch1-creature-rest, ch1-guide, ui-menus, ui-play) allowed in each suite folder with the same Suite string. Supersedes qa-plan.md rules 1, 3, 4, 5, 7 from 2026-12-02. Built in T-691; plan in design/qa-plan.md.
- D-135 2026-12-08 World vista cameras revised after review of the first ch1-vistas run: fog density 0.042 hides subjects past ~25 m, so cameras sit 15-30 m from subjects; area shot thins fog to 0.006 for that shot only; screen-space UI is hidden for world shots. Z00 toll-house shot was blank because Ch1.unity was stale (no z00 markers) until the scene was rebuilt.
- D-136 2026-12-08 Props must not float: unity-tools Visit.site() now uses ground.height (base minus carve) instead of ground.base (commit a9605c6), and the lumb scene builder snaps scatter props to the terrain collider at build (0d26799a), so the height audit only checks for missing ground. Dense Tripo meshes (>256 tris) get non-convex colliders.
- D-137 2026-12-08 [T-693] Sky sun disc is controlled per zone through a new SunSkyScale (multiplies _SunColor in ApplySky, no shader edit): Z03 0.25, Z04/Z05 0.2, Z02 0.7, Z06 0.9; Z03-Z05 tint desaturated pink. Ground cover extends to Z03-Z06 with 2-3 species per zone at 30-40% of Z01/Z02 density (creatures.md:87 handful-of-species rule stands). Ground material and terrain shader tuning, Z06 arch, Z05 scar and pillars, Z03 rest-house and well, Z02 river and dead tree are author/art work. Ticket T-693.
- D-138 2026-12-08 2026-12-08 Labs now apply cumulative story state before each zone (LabsProgress.cs): opening flags (Z01+), S1/W1 and bow gift (Z02+), S2/W2 and dying-pilgrim leave (Z03+), S3/W3 and Z03 ghoul restore (Z04+), W4 and Z04 bodies return (Z05+); Z06 mirrors Z02. Flags set via Ch1Launch.BeforeLoad, deeds and bow after spawn. GAPS to revisit: deed options are guesses, no per-variant deeds; no Z01 ghoul spare-or-kill deed (not in code yet); no keepsakes (Bone Button, Pilgrim Token, Z04 trio); no XP or level; guide stage and Tana state not forced; hollow, dog and Together flags unset; W4b, W5, S4, S5 and cache or herb pickups unset; Z06 branch ordering assumed; second player gets deeds but not flags; nothing compiled or run yet. Amends D-132.
