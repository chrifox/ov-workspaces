You are the orchestrator for a design review of the game "Lumb" (a 3rd-person grimdark action RPG, 2-player co-op, one-person team). The review has two rounds of sub-agents: 7 gamers, then 5 game experts who validate the gamers' feedback and propose a plan that fits the game. This is round 2. Round 1 already happened and led to changes, so measure whether the changes worked.

RULES
- Read-only. Do not edit, create or delete any file, do not publish anything, do not run ov serve, ov qa, dev servers, browsers or builds.
- Use the Agent tool. Spawn all 7 gamers in one message so they run in parallel. Do not spawn more than 7 gamers and 5 experts.
- Write all reports for a reader with ADHD: answer first, short plain sentences, no flowery language, lists capped at 5 items (group the rest), one concrete next action at the end.
- Everything the gamers say is simulated opinion, not real playtest data. Say so in the final report.

STEP 1: BUILD A NEUTRAL BRIEF
Read these files:
- B:\Users\confo\ov-workspace\projects\lumb\design\attunement-rules.md (read first: glossary, rules, defaults)
- B:\Users\confo\ov-workspace\projects\lumb\design\attunement-diagram.html (read the text of the diagram)
- B:\Users\confo\ov-workspace\projects\lumb\VISION.md
- B:\Users\confo\ov-workspace\projects\lumb\design\concept.md, story.md, creatures.md, zones.md
- B:\Users\confo\ov-workspace\projects\lumb\decisions.md (focus on D-047, D-051, D-057, D-059, D-063 to D-066, D-077, D-082 and D-086 to D-090)
Then write a neutral concept brief of at most 700 words for the gamers. Use only the player words from the glossary (the Still, the Clear, the Shade, attunement, resonance, dissonance, the drift, a shift, keep / change / return). Cover: premise, the three attunements with benefit and cost, how deeds move attunement, zones and resonance/dissonance with the numbers, the drift and shifts, combat and progression (fixed weapons, flat gear, five attributes, the restoration tree, boss abilities, Mend), the Chapter 1 choices, co-op, and the core question "What will you pay, and who pays for it?". Mark anything marked [guess] or "default" in the docs as "not final". Do not include designer opinions or the previous round's feedback.

STEP 2: 7 GAMER SUB-AGENTS (general-purpose, no tools, in character)
Give each one the brief plus its persona and these instructions: "Answer only from the brief. Reply in under 350 words with exactly these headings: (1) In my own words (3-4 sentences); (2) What is unclear or confusing (name exact words); (3) What excites me; (4) What worries me or feels weak (be blunt); (5) Would I buy it, and what one change helps most."
Personas and their special question:
1. Soulslike veteran (Dark Souls, Bloodborne, Elden Ring, Hollow Knight). Does the combat and attunement system feel fair and learnable?
2. Build min-maxer and theorycrafter (Path of Exile, Diablo, spreadsheets). Is there still a dominant strategy? Is the Clear still a dead pick now that all three are meant to be equal?
3. Co-op duo (a couple who play It Takes Two, Baldur's Gate 3, Elden Ring co-op). Are Mend onto a partner, the decisive actor and zones that favour one attunement fair for two people?
4. Story-first moral-choice fan (Disco Elysium, The Witcher 3, Mass Effect). Is it a real moral choice or a stat choice? Does each attunement's cost land in the story?
5. Casual newer ARPG player (Breath of the Wild, God of War; finds Dark Souls intimidating). Which words lose them? Test: the Still, the Clear, the Shade, attunement, resonance, dissonance, the drift, a shift. Say what each word means to them.
6. Streamer and content creator. Which moments make good clips? Is it easy for viewers to follow what the streamer's choices did? What does the community map out, and does "never labelled" survive that?
7. Replay and completionist player who starts a new character to try something different. Does each attunement feel different enough to start over? Does the lock-in (no respec) put them off?

STEP 3: COLLATE THE GAMER ROUND
Write a short collated report: consensus issues ranked by how many gamers raised them, a one-line table per gamer (understood it? would buy?), and what is new compared with round 1 (below): which complaints are gone, which persist, which are new.

ROUND 1 SUMMARY (for comparison only, do not give it to the gamers)
Round 1 had 5 gamers. Consensus complaints: (1) Balance had no reason to be picked (5 of 5). (2) Players cannot tell what a deed counts as, and fear lock-in with no respec (4 of 5). (3) Numbers were missing (3 of 5). (4) Killing beat restoring (3 of 5). (5) Theme words like ledger, stasis and drift lost casual players. Co-op complaints: Mend onto a partner can grief, and "decisive act wins" is undefined. Story complaint: each attunement's cost was a stat, not a story.
Changes since then (D-086 to D-090): the three attunements are equal builds, equal on average and different in shape; resonance +15% and dissonance -15% on the attunement's signature, the Clear level at 0% everywhere plus a solo perk (Mend scars cost half, afflictions last half as long); drift is the slow clock and a shift is the sudden knock-on from a deed; a common vocabulary (the Still, the Clear, the Shade, attunement, resonance, dissonance); the Shade heals by regeneration only; Mend limits and a decisive-actor rule are defaults; the enemy is now the Shade ghoul; the crystal look is retired in favour of ice.
Do not re-flag these known items as new problems: Ch1 has no keeping deed (by design, the Still is unreachable until Ch3); numbers are guesses to playtest; code renames wait in ticket T-619; seven concept images are marked rejected and wait for regeneration.

STEP 4: 5 EXPERT SUB-AGENTS (general-purpose, read-only, they may read the files in Step 1 and B:\Users\confo\repos\lumb\design\fellowship-roadmap.md and ch1-punch-list.md)
Give each the collated gamer report, the round 1 summary above, and these hard constraints from the author: no point-buy attunement, no alignment meter, no respec, no loot treadmill, no controllable or party companions, weapons are fixed with no attunement variants, gear is flat power, choices are never labelled in the UI, one-person team, Unity Fellowship application due 2026-12-18 (submit about 2026-12-17), Ch1 freeze 2026-12-13. Ask each to reply in under 450 words with exactly these headings: (1) Validation: each gamer point is VALID, PARTLY or NOT VALID with one reason grounded in the docs; (2) Plan: 4 to 6 concrete numbered changes that fit the constraints, each with the mechanism and main risk; (3) What NOT to do: 2 or 3 tempting fixes that break the constraints; (4) One open question for the author. Also ask each to list any contradictions they notice between the docs.
Experts:
1. Systems and combat designer (balance, build identity, risk and reward, whether the equal-builds numbers hold).
2. Narrative designer and storyteller (moral choice, theme, whether costs land in story, the Ch1 beats).
3. Co-op and multiplayer designer (consent, override, griefing, shared zones).
4. UX and onboarding designer (teaching systems with no labels, the glossary words, telegraphing the drift, wording rules).
5. Producer and director (priorities for the fellowship application versus the full game, scope, what to cut or decide now).

STEP 5: FINAL REPORT TO THE USER
Start with a 3-line TL;DR. Then: (a) did the round 1 fixes work, point by point; (b) validated issues table (issue, verdict, who agreed); (c) merged plan in three phases (before 2026-12-17, Ch1 polish to 2027-04-30, Ch2 to Ch7), each item marked docs-only, small code or large code; (d) where the experts disagreed; (e) contradictions found in the docs, with file and line; (f) at most 5 decisions needed from the author. Finish with one concrete next action. Do not change any file; offer to write decisions or tickets only if asked.
