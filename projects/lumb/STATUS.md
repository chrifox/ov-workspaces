# lumb status

Purpose: 3rd person grimdark action RPG with hard, fair, stamina-and-timing combat, where the world remembers what you did and you can see it on your body. Core question: what will you pay, and who pays for it?
Audience: Players who want authorship and mastery: a visibly changing protagonist, dense reactive characters, freedom of method, lasting consequences, and choices worth debating with a friend (2-player co-op).
Feel: Heavy and serious, with rare glimpses of wonder at key moments; lighting does the heavy lifting; short readable fights; the world visibly reacts to you.
Principles: Light and shade are both forms of surrender, neither good nor evil; corruption is bad for the world, not evil in intent; depth over breadth; replay value; gameplay over cutscenes; AA quality standard.
Non-goals: No open world, no point-buy attunement, no alignment meter, no respec of attunement, no loot treadmill, no hidden protagonist past, no voiced protagonist, no photoreal art, no controllable or party companions in v1 (Ch1 has one scripted escort, the guide).

## Now: M-025 Ch1 expansion E: herbs (stretch)
0 of 2 tickets done.

Goal: Scruff marks herb patches as pickup markers for later alchemy.

Exit criteria:
- Herb patches are marked by Scruff and can be picked up; they have no effect yet

Open:
- T-678 [waiting] Wall torch, cold campfire and standing torches from CC0 models
- T-680 [ready] Download CC0 Poly Pizza torch and Poly Haven stone, nettle, stump, fern, rocks into refs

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
- M-025 Ch1 expansion E: herbs (stretch): active (0/2)

## Waiting for you
1 tickets, 0 draft specs. Unassigned open tickets: 8.

## Recent decisions
- D-126 2026-12-07 [T-653] Pilgrim's Token keepsake line is 'A pilgrim's token. Worn smooth.' (replaces 'Still warm.', which collided with the Still glossary term and hinted at the unspoken stasis cause). Amends D-124.
- D-127 2026-12-07 [T-633] Unity Fellowship terms 2.1(c) 'made with the Unity Engine before March 1, 2028' is ambiguous (started, finished or released); Unity has no reachable contact route (unity.com/contact-us redirects to docs), so the question is unanswered. Plan to the strict reading: game finished and released by 2028-03-01, launch target 2028-02-15, do not plan early access around it counting. OPEN QUESTION to Unity if a route is found: does Early Access before the date satisfy 2.1(c), at submission and at payment? Amends D-068 which read it as 'made before that date' only.
- D-128 2026-12-07 [T-633] Fellowship application choices: title 'lumb'; PC on Steam, console later if sales justify, public Ch1 demo; launch target 2028-02-15; price US$14.99, premium one price with Ch1 as free demo (episodic or paid Ch1 rejected after expert review: Ch1 is 20-30 min, splits wishlists and reviews); length stated as planned 9-14 h first playthrough; budget split art and animation 64%, audio 10%, co-op networking 8%, QA and tooling 6%, contingency 12% (Ch2 production folded into art); online co-op funded only as a Ch1 two-player prototype built by the author, local split-screen is the fallback; early access is an open option, see D-127.
- D-129 2026-12-07 Moved all Claude-written markdown (design/, docs/, refs/ch1/rights-audio.md, 20 files incl. fellowship application and roadmap) out of the lumb repo into B:\Users\confo\repos\lumb-business. The lumb repo holds only what the game needs to work; planning, rights, business and design notes live in the workspace, not the repo. CLAUDE.md, README.md and Assets/Game/CONVENTIONS.md stay.
- D-130 2026-12-07 Also moved .t619-summary.txt and .t622-summary.txt to lumb-business and removed the README Release section (its only link was the moved RELEASE_FREEZE.md). Open tickets now cite lumb-business/ paths for RIGHTS.md, rights-audit-ch1.md and fellowship-application.md.
