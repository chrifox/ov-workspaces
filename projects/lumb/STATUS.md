# lumb status

Purpose: 3rd person grimdark action RPG with hard, fair, stamina-and-timing combat, where the world remembers what you did and you can see it on your body. Core question: what will you pay, and who pays for it?
Audience: Players who want authorship and mastery: a visibly changing protagonist, dense reactive characters, freedom of method, lasting consequences, and choices worth debating with a friend (2-player co-op).
Feel: Heavy and serious, with rare glimpses of wonder at key moments; lighting does the heavy lifting; short readable fights; the world visibly reacts to you.
Principles: Light and shadow are both forms of surrender, neither good nor evil; corruption is bad for the world, not evil in intent; depth over breadth; replay value; gameplay over cutscenes; AA quality standard.
Non-goals: No open world, no point-buy attunement, no alignment meter, no respec of the lean, no loot treadmill, no hidden protagonist past, no voiced protagonist, no photoreal art, no controllable or party companions in v1 (Ch1 has one scripted escort, the guide).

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

## Waiting for you
0 tickets, 0 draft specs. Unassigned open tickets: 3.

## Recent decisions
- D-071 2026-12-03 Never split or re-create tickets because of file-entry count or width. One worker handles a ticket as written; the file-entry limit is not binding. Overseers must answer such questions with 'proceed', not close and split. Splitting costs more LLM spend and separates context.
- D-072 2026-12-03 [T-500] Tree was dirty with unrelated menu edits; committed as ebe3687. Proceed with T-500.
- D-073 2026-12-03 [T-534] T-534 waits for T-524 (concept art into Assets/Art/Concept/UI). Proceed once T-524 lands; do not split T-534 (D-071).
- D-074 2026-12-04 [T-555] Main menu becomes an AA 3D vignette, not a flat painting: one artist-built prefab Resources/MenuStage/Ch1_Vignette.prefab (alder trees per D-066, rocks, bracken and sedge, muddy road patch, shrine cairn with the crow perched on top as shrine witness) in front of a painted far plate (sky, hills, haze only, no figure or cairn), one shadow light, 60k triangle / 8 material / 80 renderer budget, no scene load, no spawners, no hostiles. The menu look follows player 0 attunement (dark cooler, dimmer, thicker fog; light warmer, brighter; balanced = today's). Anchors CharacterSpot, CrowPerch, CairnTop. Briefs are in the concept_art board scene main-menu-vignette; T-555 stays draft until the art exists. The vignette and Ch1 far plate also serve the new-game start screen. Per-wayshrine views are a later option. Rejected: loading the real Ch1 level for the menu (14 MB mesh, spawners, hostile risk) and a sphere-primitive cairn (below the AA bar).
- D-075 2026-12-04 [T-555] Menu vignette cairn and stone piles are built from rounded river stones, none bigger than a human skull (about 15 to 22 cm), heaped into a tapering mound, not flat slabs or angular blocks. Concept tiles show only label, status and image, so technical specs live in T-555 and the briefs, not in shot notes.
