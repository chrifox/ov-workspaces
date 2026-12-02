# lumb status

Purpose: 3rd person grimdark action RPG with hard, fair, stamina-and-timing combat, where the world remembers what you did and you can see it on your body. Core question: what will you pay, and who pays for it?
Audience: Players who want authorship and mastery: a visibly changing protagonist, dense reactive characters, freedom of method, lasting consequences, and choices worth debating with a friend (2-player co-op).
Feel: Heavy and serious, with rare glimpses of wonder at key moments; lighting does the heavy lifting; short readable fights; the world visibly reacts to you.
Principles: Light and shadow are both forms of surrender, neither good nor evil; corruption is bad for the world, not evil in intent; depth over breadth; replay value; gameplay over cutscenes; AA quality standard.
Non-goals: No open world, no point-buy attunement, no alignment meter, no respec of the lean, no loot treadmill, no hidden protagonist past, no voiced protagonist, no photoreal art, no controllable or party companions in v1 (Ch1 has one scripted escort, the guide).

## Now: M-007 QA scenario overhaul
1 of 3 tickets done.

Open:
- T-475 [active] QA rebuild 2/3: character and cast suites (rest poses and animations)
- T-476 [draft] QA rebuild 3/3: ui suite

## Milestones
- M-001 Early prototype: shipped v0.1.0 on 2026-11-20 (7/7)
- M-002 Testable demo: movement and combat: shipped v0.2.0 on 2026-11-22 (75/75)
- M-003 Internal demo and showcase: shipped v0.3.0 on 2026-11-28 (124/124)
- M-004 Unity fellowship demo and showcase: shipped v0.4.0 on 2026-11-29 (49/49)
- M-005 M-004 carry-over: shipped v0.4.1 on 2026-12-02 (6/7)
- M-006 Chapter 1 playable area: The Low Road: shipped v0.5.0 on 2026-12-02 (19/19)
- M-007 QA scenario overhaul: active (1/3)
- M-008 Ch1 quality bar and gap audit: planned (0/7)
- M-009 Ch1 look: lighting, fog, sky, state looks and dressing: planned (0/6)
- M-010 Ch1 characters, creatures and animation: planned (0/6)
- M-011 Ch1 combat feel and encounters: planned (0/5)
- M-012 Ch1 audio and music: planned (0/5)
- M-013 Ch1 story beats, showpieces and UI: planned (0/6)
- M-014 Ch1 release candidate: planned (0/2)
- M-015 Chapter streaming: planned (0/1)

## Waiting for you
1 tickets, 0 draft specs. Unassigned open tickets: 13.

## Recent decisions
- D-066 2026-12-02 Wildlife review round 1 (botanist, zoologist, creature designer). (1) Creature state is fixed by spawn; a few dark elites mutate once mid-fight. (2) About 10-14 encounters per chapter, 60% lone, 30% pairs, 10% groups of 3-5 (one per chapter at most), fixed spawns reset by shrine rest. (3) Sound leads the fair-play read (birdsong balanced, wet murmur dark, held tone light, silence stasis). (4) The crow is the signature animal and shrine witness; one dog thread across Ch1, Ch2-5 Counter-Pilgrim, Ch6 and Ch7; wild game is ambient and only warped versions are enemies. (5) Ch1 forest is one dominant species, alder. (6) Amends D-059: Mend returns as a starting ability with no charges; it moves the wound to the nearest living thing, the co-op partner (no consent, limited) or a visible scar, is paced by stamina and a cooldown, is a recorded deed and never heals by draining enemies. Rejected: shrine-refilled charges, because they copy the Souls flask model and this game is decision-driven.
- D-067 2026-12-02 Zone maps for Ch2 to Ch7 built terrain-first (hand-drawn zone outlines, relief, cliffs), after the first path-first pass was rejected as 'just paths'. All validate with unity-tools scene validate (0 errors, 0 warnings). Measured: Ch2 1.04 km, Ch3 1.32 km (plan 1.1), Ch4 0.80 km, Ch5 0.99 km (plan 0.86), Ch6 1.72 km, Ch7 1.04 km; shortcuts S5 to S2 (Ch2) and S5 to S3 (Ch3) are 56% and 70% of their walks. Chapter maps are authoritative for shrine and encounter positions. Concept board: 'World' group holds 'Maps' (overview v2, v1 rejected, Ch1 to Ch7); 'The Bastion' is its own world-group chapter (ring diagram). Zone-by-zone concept shot lists (one scene per zone, key shot plus beat shots with sound and gameplay-read notes) are added for Ch2 to Ch7 as 'needed' items. Rejected: path-first buffered routes, because zones read as corridors.
- D-068 2026-12-02 Unity Fellowship terms read from the official page (unity.com/legal/unity-fellowship-terms-and-conditions; sections 1 to 7). Supersedes the pasted summary. Applications close 2026-12-18 5 PM ET; US$50,000 single payment, ten grantees, selection final and in Unity's sole discretion; selected teams must answer within 7 days and sign a Grant Agreement before payment. Eligibility holds on submission and again at payment: 18 or older or a legal entity, not majority-owned by a publisher or platform, a commercial game made with Unity before 2028-03-01, no Unity funding for the project in the last 12 months, bank account in the grantee's name, and not in a restricted territory or Quebec, Brazil or Italy (no VPN to hide location). The application needs: a project description with development stage, release and commercial plans; a development plan showing how the grant would be used; disclosure of other funding or publishing arrangements; and whatever the form asks. Video: English subtitles only, no length or format stated (60 to 90 s is our own choice). The form itself (roadmap, build or demo, limits) is not on the terms page and must be read in the portal. No AI-specific terms, but the applicant warrants they 'own or have all rights necessary' and that the project infringes nothing (6.2), so the rights audit is required. Unity gets a free licence to promote names, images and trailers, requires the 'Made with Unity' logo in the project and press material, does not guarantee confidentiality (no confidential material in the application), may recall funds if the project is 'abandoned', and non-US grantees may face up to 30% withholding. California law. Rejected: assuming a release deadline of 2028-03-01, because the page only requires the game to be made with Unity before that date.
- D-069 2026-12-02 QA is rebuilt as four manifest-driven suites (world, character, cast, ui) per design/qa-plan.md: 1 wide shot per chapter and zone in balanced state, front and left side only for characters, NPCs and creatures, combat and scenery removed. Rules are in project.toml notes so workers see them; tickets T-424, T-425, T-426 in M-007.
- D-070 2026-12-02 [T-437] T-437 moved from M-007 to new M-015 Chapter streaming: it is a streaming feature, not QA
