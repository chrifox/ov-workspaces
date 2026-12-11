# lumb status

Purpose: 3rd person grimdark action RPG with hard, fair, stamina-and-timing combat, where the world remembers what you did and you can see it on your body. Core question: what will you pay, and who pays for it?
Audience: Players who want authorship and mastery: a visibly changing protagonist, dense reactive characters, freedom of method, lasting consequences, and choices worth debating with a friend (2-player co-op).
Feel: Heavy and serious, with rare glimpses of wonder at key moments; lighting does the heavy lifting; short readable fights; the world visibly reacts to you.
Principles: Light and shade are both forms of surrender, neither good nor evil; corruption is bad for the world, not evil in intent; depth over breadth; replay value; gameplay over cutscenes; AA quality standard.
Non-goals: No open world, no point-buy attunement, no alignment meter, no respec of attunement, no loot treadmill, no secret protagonist past (origin is shown by an object, never narrated; D-139), no voiced protagonist, no character creation, no photoreal art, no lantern or dying-light premise, no pure good-versus-evil framing of light and shade, no controllable or party companions in v1 (Ch1 has one scripted escort, the guide).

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
- M-016 Ch1 human work: art, audio, decisions, playtest and submission: shipped v0.6.9 on 2026-12-03 (3/5)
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
- M-027 Ch1 Demo Gate: proven complete, playable and polished: shipped v0.7.1 on 2026-12-11 (7/8)
- M-028 Ch1 playtest fixes 2026-12-11: shipped v0.7.2 on 2026-12-11 (6/6)
- M-029 Passive skill tree: shipped v0.8.0 on 2026-12-11 (1/1)

## Waiting for you
0 tickets, 0 draft specs. Unassigned open tickets: 2.

## Recent decisions
- D-156 2026-12-11 [T-728] Worker exited without done; rerun and finish with ov done
- D-157 2026-12-11 [T-731] Unity license is active; rerun ov done
- D-158 2026-12-11 Author, 2026-12-11: attributes and the restoration tree are being replaced by ONE passive skill tree (plan and open decisions: design/passive-tree.md). Decided: passive points come from essence only, one pool, no levels (the code's 2 points per level and max level 10 go; level becomes a display number). Supersedes D-034, D-059, D-089 part 3 and D-091 parts 1-2 once the plan is final; other decisions are still open in design/passive-tree.md.
- D-159 2026-12-11 Author, 2026-12-11 (plan: design/passive-tree.md, design/passive-tree-proposal.md; amends D-158). Attributes and the restoration tree are replaced by ONE passive skill tree for the demo, extendable later. Supersedes D-034, D-059, D-089 part 3 and D-091 parts 1-2 where they conflict. (1) Essence only, no XP, no levels, no level display, no XP bar; power also comes from gear (design tbd). (2) The five attributes stay as stats; small nodes add to them; six arms (five attributes plus Mending, the restoration nodes) joined by bridge nodes for hybrid builds. (3) Keystones sealed in the demo, one buyable is a stretch goal. (4) Demo respec free per node at any shrine, no orphaned nodes; full game obelisk-only with a fee after the first boss. (5) Essence: Restore 20, Absorb 12, mandatory kill 3 (first kill only), 10 at the first shrine, per-rest cap stays. (6) Old saves refund attribute, skill and restoration spend as essence; XP converts to nothing. (7) Co-op: per-player tree and essence; hold time and threshold use own tree; the shared boss restore window uses the higher Patient Mender of the two players. (8) Controller UI: Tree tab, stick snaps along links, hold A to buy, fixed detail panel. Supersedes SPEC-012. Code and concept art follow in tickets.
- D-160 2026-12-11 Author, 2026-12-11: old saves are not supported while the game is unreleased. Amends D-159 point 6: no migration and no refund; a pre-v9 save starts a fresh game. T-752 is save v9 only.
