# lumb status

Purpose: 3rd person grimdark action RPG with hard, fair, stamina-and-timing combat, where the world remembers what you did and you can see it on your body. Core question: what will you pay, and who pays for it?
Audience: Players who want authorship and mastery: a visibly changing protagonist, dense reactive characters, freedom of method, lasting consequences, and choices worth debating with a friend (2-player co-op).
Feel: Heavy and serious, with rare glimpses of wonder at key moments; lighting does the heavy lifting; short readable fights; the world visibly reacts to you.
Principles: Light and shade are both forms of surrender, neither good nor evil; corruption is bad for the world, not evil in intent; depth over breadth; replay value; gameplay over cutscenes; AA quality standard.
Non-goals: No open world, no point-buy attunement, no alignment meter, no respec of attunement, no loot treadmill, no hidden protagonist past, no voiced protagonist, no photoreal art, no controllable or party companions in v1 (Ch1 has one scripted escort, the guide).

## Now: M-020 Ch1 music and audio mood
0 of 0 tickets done.

Goal: Chapter 1 has proven-rights music, beds and effects that carry its tension and emotion, with silence used as a tool, ready before the 2026-12-13 freeze.

Exit criteria:
- Every music, bed and effect file shipped has a source, licence and proof row in Docs/RIGHTS.md and AUDIO_CREDITS.txt
- Road, tension, boss, menu, end sting and dead-ring drone cues play in their states and missing optional clips stay silent without errors
- Music ducks under hits, goes silent before the boss, at the dying pilgrim, remains ring, restore-or-kill choice and death; the tension layer does not flicker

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
- M-020 Ch1 music and audio mood: active (0/0)

## Waiting for you
0 tickets, 0 draft specs. Unassigned open tickets: 11.

## Recent decisions
- D-081 2026-12-04 [T-560] T-560 closed: intro cards already rewritten in 96bc54f (11 paragraphs); D-076's 10-card count is superseded.
- D-082 2026-12-05 Ch1 opening redesign: the game opens on a sprint to rescue Tana from a Shade ghoul, with no lore cards and no reason-for-walking prompt (removed from all design docs). The Shade ghoul is a person the dark has finished and Tana becomes one if her corruption keeps running; it is drawn out by light and heat and is dark state only, which amends the old warped-animals-only rule. The sword is a borrowed blade in the cairn and Tana gives a proper kit after the fight. The fight is real: the player can die and Tana never dies for good. One obelisk per chapter (O1 to O7) gives bearings. The lore is kept and re-homed into play plus an optional Road Lore page.
- D-083 2026-12-05 Off-road fog: fog density ramps from 30 m to 3x at 140 m from the main road, so the road stays the focus and distant forest needs less detail (lumb Ch1OffRoadFog). W1 waymark moved from (112,226) to (170,226), 40 m past the opening glade, because waymarks and obelisks exist to give visual bearings without a map or compass.
- D-084 2026-12-05 [T-578] Co-op: do not merge or restructure T-579, T-583, T-584 into T-578; proceed as written with no split (D-071) and keep the chain. Plan answers: input sources cover player-owned reads only; P1 follows the last-used pad, P2 pad is fixed at join; static PlayerInputAssignments in Lumb.Player set by MainMenuJoin and cleared on return to menu; keyboard join key is Enter; P2 on keyboard owns the mouse too; P1 is pinned to keyboard and mouse while P2 is joined; P2 keyboard mirrors pad keys (Up/Down, Enter ready, Backspace back, G gender, join key leaves); glyphs follow P1 only. Single-player behaviour stays identical. The untracked MainMenuPlayerTwoPanel.cs.meta is committed (b984e10).
- D-085 2026-12-05 AI-generated music and SFX are allowed in lumb if made on a paid plan with commercial rights and each file has a proof row in Docs/RIGHTS.md (fellowship terms 6.2). Suno for music, an SFX tool or Freesound for effects; workflow in refs/audio/suno-workflow.md, mastering with unity-tools audio/master_cue.py. Replaces the earlier "no AI music" rule in T-612 and T-548.
