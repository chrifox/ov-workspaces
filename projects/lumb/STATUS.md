# lumb status

Purpose: 3rd person grimdark action RPG, story-driven and player-led. The world remembers your deeds and you see them on your body. Core question: what is the cost, and who pays it? Quality bar: AA to AAA, as good as we can make it; placeholder-grade work is not done.
Combat and builds: tight, clean, readable stamina-and-timing combat, short fights, fair telegraphs. Every weapon is unique (own moveset and abilities); builds have identity; gear differs in feel, never power tier. No heavy attacks or flashy spins.
Co-op: local co-op for two players is a core pillar of game 1 (D-176); solo is always complete and co-op never blocks a beat.
Agency: premise and stakes are authored, method is the player's. Deeds over meters and cutscenes; choices never labelled; consequences stick; replay value. Minimal hand-holding, never confusing: teach through level design, light, sound and one in-scene prompt at a time; no quest markers or text walls; a failed player can see why.
Feel: heavy, serious, rare wonder; lighting carries it. Light and shade are both surrender, neither good nor evil; corruption harms the world, not out of malice. Depth over breadth.

## Now: M-042 Demo polish: first minute, scars and enemy wounds
3 of 7 tickets done.

Goal: Make the first 60 seconds of the demo AAA-polished and finish the wound and scar systems after the demo code freeze.

Exit criteria:
- Main menu, wake sequence and first prompts are polished, with tests for every part that can be tested
- Scars and enemy wounds are designed and built
- Hands, rights and credits, and item icons are brought up to the same standard

Open:
- T-928 [waiting] Main menu hero frame
- T-932 [ready] Enemy wounds instead of health
- T-934 [ready] Refresh rights registers and credits
- T-939 [ready] Wire the unity-tools item icon and silhouette renderer into Lumb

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
- M-030 Ch1 opening fight: compile, scene, kit and co-op: shipped v0.8.1 on 2026-12-13 (3/3)
- M-031 Ch1 opening: Tana lines, prompts, glimpses and audio gaps: shipped v0.8.2 on 2026-12-13 (2/2)
- M-032 Ch1 completion: boss arena and chapter audit: shipped v0.8.3 on 2026-12-13 (1/1)
- M-033 Ch1 automated gate tests and test report: shipped v0.9.0 on 2026-12-13 (117/117)
- M-034 Player feedback 2026-12-13: shipped v0.10.0 on 2026-12-14 (7/7)
- M-035 Ch1 rework 2026-12-14: shipped v0.11.0 on 2026-12-15 (7/7)
- M-036 Ch1 rework playtest: shipped v0.12.0 on 2026-12-15 (1/1)
- M-037 Playtest feedback 2026-12-16: shipped v0.12.1 on 2026-12-16 (3/3)
- M-038 Architecture cleanup: shipped v0.13.0 on 2026-12-16 (8/8)
- M-039 Playtest feedback 2026-12-16 B: shipped v0.13.1 on 2026-12-16 (10/10)
- M-040 Playtest feedback 2026-12-18: shipped v0.13.2 on 2026-12-18 (4/4)
- M-041 Bigger jobs and nice to haves 2026-12-18: shipped v0.14.0 on 2026-12-18 (24/24)
- M-042 Demo polish: first minute, scars and enemy wounds: active (3/7)
- M-043 Full game 1: Foundations: planned (0/0)
- M-044 Full game 2: Combat and death: planned (0/0)
- M-045 Full game 3: Chapter 1 rework: planned (0/0)
- M-046 Full game 4: Co-op: planned (0/0)
- M-047 Full game 5: Art and animation: planned (0/0)
- M-048 Full game 6: Environment: planned (0/0)
- M-049 Full game 7: Audio: planned (0/0)
- M-050 Full game 8: Polish and docs: planned (0/0)

## Waiting for you
1 tickets, 0 draft specs. Unassigned open tickets: 1.

## Recent decisions
- D-205 2026-12-19 Author, answers the line-budget part of D-184: every spoken line stays six words or fewer, in the terse tone; the fixed 30-line cap for Chapter 1 is dropped. Each NPC gets a small set of lines (suggested 4 to 8) and the total grows with the cast. Still open: the no-names rule, the dying pilgrim's kill option, NPC locations.
- D-206 2026-12-19 Author, answers the no-names rule of D-184: every Chapter 1 NPC has a proper name, but the player only learns it if it is introduced (by the NPC, another NPC, or lore such as a note or marker). Until then the NPC shows as nameless or by a generic role name such as 'gravedigger'. The old rule that pilgrims stay nameless is replaced. Needs: a per-NPC 'name known' state, UI that shows the role label until the name is learned, and a way to introduce each name. Still open: the dying pilgrim's kill option, NPC locations.
- D-207 2026-12-19 Author: the dying pilgrim can still be killed with a weapon or arrow (a permanent, consequential choice; Orrin Pell reads it as a kill). BUG to fix and verify: the author could not hit him in a playtest. Needs a ticket: find why melee and arrows miss him (hitbox, layer, health or 'struck only while still dying' state) and test that both weapon types land.
- D-208 2026-12-19 Author, answers NPC placement (D-203): provisional, may change. Z01 end: a pilgrim passing the other way. Z02: the gravedigger by the spade grave. Z03: the waystation keeper at the S3 rest. Z04 before the ring: the kneeling pilgrim who teaches the Draw. Z05: nobody. The dying pilgrim stays in Z02 and Orrin Pell in Z03. The author is considering a map rework (more terrain detail, optional areas, caves, ledges, climbable surfaces), so placements are not final and map-rework scope is NOT yet defined or ticketed.
- D-209 2026-12-19 Doc cleanup, author-approved: removed the dead Snett, Z00 and Tana-escort text. ch1-plan.md: both superseded amendments, the Snett setting, build notes and Z00 co-op bullets; section retitled 'Opening: wake and Scruff lead'. ch1-zones.md: Z01 rows 2, 2b, 2d, 2f, 3, 4 and the run and fight rules paragraph. ch1-world-rework-plan.md, qa-plan.md (beats B01 to B05), art-requirements.md and characters.md: Snett references. coop-story-plan-final.md: sections 11 (plan to 12-17) and 13 (12-14 checklist), the Snett teaching rows, the 30-line cap (now D-205), the demo banner (now D-176) and a SALLOW typo (Bleklund, D-145). NOT fully reconciled: coop-story-plan-final.md sections 0 to 10 still hold some lines from earlier plans (a Draw at cairn 1, the button chain, 'cairns light only after the first Draw'); the D-165 amendment wins. That is a ticket for a worker. Code names such as Z00Director and Z00 tests may still exist in the game repo and are not touched here.
