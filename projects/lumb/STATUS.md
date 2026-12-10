# lumb status

Purpose: 3rd person grimdark action RPG with hard, fair, stamina-and-timing combat, where the world remembers what you did and you can see it on your body. Core question: what will you pay, and who pays for it?
Audience: Players who want authorship and mastery: a visibly changing protagonist, dense reactive characters, freedom of method, lasting consequences, and choices worth debating with a friend (2-player co-op).
Feel: Heavy and serious, with rare glimpses of wonder at key moments; lighting does the heavy lifting; short readable fights; the world visibly reacts to you.
Principles: Light and shade are both forms of surrender, neither good nor evil; corruption is bad for the world, not evil in intent; depth over breadth; replay value; gameplay over cutscenes; AA quality standard.
Non-goals: No open world, no point-buy attunement, no alignment meter, no respec of attunement, no loot treadmill, no secret protagonist past (origin is shown by an object, never narrated; D-139), no voiced protagonist, no character creation, no photoreal art, no lantern or dying-light premise, no pure good-versus-evil framing of light and shade, no controllable or party companions in v1 (Ch1 has one scripted escort, the guide).

## Now: M-027 Ch1 Demo Gate: proven complete, playable and polished
0 of 0 tickets done.

Goal: Chapter 1 is proven done against design/ch1-demo-contract.md before the 2026-12-14 code freeze: a gate runner plays it end to end and every item is pass or waived.

Exit criteria:
- Gate report for the release commit says green with no unwaived failure
- Five full runs (solo restore, kill, skip, co-op, save/load) complete from menu to end card
- Labs zone state matches a real arrival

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
- M-027 Ch1 Demo Gate: proven complete, playable and polished: active (0/0)

## Waiting for you
0 tickets, 0 draft specs. Unassigned open tickets: 6.

## Recent decisions
- D-144 2026-12-09 Author, 2026-12-09: the two fixed pilgrims are renamed Hale -> Elias (male rig) and Wynn -> Alma (female rig), chosen as Swedish-leaning names that also read as English. Amends D-139 and D-141 wherever they name the pilgrims; docs and open tickets T-694, T-696, T-697, T-699..T-703 are updated. The names are still not player-chosen and the pilgrims stay silent.
- D-145 2026-12-09 Author, 2026-12-09: naming review. The river village Sallow is renamed Bleklund (amends D-139; docs and open tickets T-694 and T-699 updated, earlier entries here keep the old name). Ansel (Tana's first pilgrim, the Counter-Pilgrim) is final. The last city stays "The Bastion" for now. The ruler's child stays unnamed until the game needs a name.
- D-146 2026-12-09 Author, 2026-12-09: the roadside shelter Ember House is renamed The Snett (Swedish-leaning, deliberately shabby; "snett" means slanted or crooked), written "the Snett" in prose. Amends D-139 and D-141; docs and open tickets T-694, T-696, T-697, T-699 updated, earlier entries here keep the old name.
- D-147 2026-12-09 Author, 2026-12-09: the last city is named Kvarstad, replacing the working name "The Bastion". Prose, labels and map/board text in design docs, concept art, VISION.md, atlas.toml and milestones.toml are updated; file and id names (ch7-bastion-gate, bastion-glow), code identifiers, closed tickets and earlier entries here keep "Bastion".
- D-148 2026-12-10 Ch1 world rework (author, 2026-12-10, plan: design/ch1-world-rework-plan.md). (1) Fog varies hard per zone with a clear upper layer so landmarks and the scar read; amends D-135 (gameplay fog was kept at 0.042). (2) No look-here glows: the pull toward places comes from layout and landmarks, glow stays for close-range loot, lore and POI with distinct colours per category; the Z01 hollow keeps 'no glow, no marker' and is pulled by layout. (3) Scope is everything before 2026-12-17, including landmark markers and primitive models (tinted to what they represent) in place of missing models, accepted against the 12-14 code freeze. (4) Optional time may grow from about 8 to about 12-14 min: detours rejoin the road, add no enemies, reward views, lore and keepsakes only. (5) Z04 ring stones stop using the waymark model (reserved for roadside signposting) and become primitive grave markers; a grave-slab model is requested for later. Work is done directly, no tickets; one ticket at the end for anything left.
