# lumb status

Purpose: 3rd person grimdark action RPG with hard, fair, stamina-and-timing combat, where the world remembers what you did and you can see it on your body. Core question: what will you pay, and who pays for it?
Audience: Players who want authorship and mastery: a visibly changing protagonist, dense reactive characters, freedom of method, lasting consequences, and choices worth debating with a friend (2-player co-op).
Feel: Heavy and serious, with rare glimpses of wonder at key moments; lighting does the heavy lifting; short readable fights; the world visibly reacts to you.
Principles: Light and shadow are both forms of surrender, neither good nor evil; corruption is bad for the world, not evil in intent; depth over breadth; replay value; gameplay over cutscenes; AA quality standard.
Non-goals: No open world, no point-buy attunement, no alignment meter, no respec of the lean, no loot treadmill, no hidden protagonist past, no voiced protagonist, no photoreal art, no companions in v1.

## Now: M-005 M-004 carry-over
0 of 9 tickets done.

Goal: Tickets not finished when M-004 shipped.

Open:
- T-256 [hold] held items position rotation and animation adjustments
- T-270 [hold] cobwebs black/bad looking
- T-314 [hold] Design spider loot and the real collectible
- T-325 [hold] Settle the slice skill tree: verify riposte and parry in code, finalise design/skill_tree_v3.json
- T-359 [draft] Human checks M-004
- T-384 [draft] Decide and record Unity code conventions and enforce them with editorconfig
- T-385 [draft] Per-frame CPU: SceneRefs cache, no per-frame allocations or lookups, state resets
- T-386 [draft] IMGUI allocations and event lifecycle cleanups
- T-387 [draft] Rendering resources: shared materials, serialized shaders, trimmed URP config

## Milestones
- M-001 Early prototype: shipped v0.1.0 on 2026-11-20 (7/7)
- M-002 Testable demo: movement and combat: shipped v0.2.0 on 2026-11-22 (75/75)
- M-003 Internal demo and showcase: shipped v0.3.0 on 2026-11-28 (124/124)
- M-004 Unity fellowship demo and showcase: shipped v0.4.0 on 2026-11-29 (49/49)
- M-005 M-004 carry-over: active (0/9)

## Waiting for you
0 tickets, 0 draft specs. Unassigned open tickets: 0.

## Recent decisions
- D-045 2026-11-28 [T-309] Autopilot unblock on lumb: set guessed file scopes on T-309, T-312, T-313, T-314 (were empty); closed T-335 as duplicate of T-334; left stale T-293 and hold/draft tickets untouched. Scopes are guesses, adjust if a worker is rejected.
- D-046 2026-11-28 [T-293] No tests for the menu rebuild; author verifies by hand
- D-047 2026-12-01 Concept rework, supersedes D-032, D-035, D-038, D-043 and the alignment, attunement-by-points, smith-cannot-be-killed and warm-village parts of earlier vision. New direction: heavy grimdark action RPG, two-player co-op with independent per-player deeds. Premise is a broken bargain: the last city pushed decay onto the wilds for a fixed term and its ruler keeps extending it. Light is stasis and shadow is unbounded change, both forms of surrender, neither good nor evil. Attunement comes only from deeds (combat outcomes, quest resolutions, dialogue, powers accepted), skill points buy abilities only, there is no alignment meter, no point-buy toggle and no respec of the lean. Restoring is harder and killing is easier and stronger; the first restore-or-kill choice is a non-core pilgrim guide, not the smith. Gear is flat-power and always relevant. Regions are small and dense with two or three states; three episodes carry one character. The existing Area 1 cave stays as built and becomes a later region; a new starting area (the Roadside) follows. Full text in VISION.md. Rejected: alignment as a second axis, because deeds remembered by NPCs do the same job with less noise; and an open world, because it does not fit scope.
- D-048 2026-12-01 Game map rework: the world is seven chapters (story.md) drawn as scene.json maps in the ov workspace (design/maps/, starting with game1-overview.svg), built with unity-tools (village_mesh for open-air chapters, scene_mesh for caves). Supersedes D-047's 'existing Area 1 cave stays as built': the cave is rebuilt from scratch as Ch 4 The Aquifer (parallel routes that rejoin) and the new Roadside starting area is Ch 1 The Low Road; the old cave layout is not a constraint. Chapter 1 is detailed first. Rejected: keeping the old cave layout as the base, because the redesign changed its role.
- D-049 2026-12-01 world_map_v1 is the accepted layout for game 1: seven chapters on one landmass with the aquifer (Ch 4) under the Low Road and the Escape (Ch 5) under the Climb, a fall of about 150 m, five shrines per chapter, shortcuts only inside a chapter, lookouts mid-chapter, 1 px = 2 m. Files are design/maps/world_map_v1.svg (overview) and world_map_v1_ch1.svg, built by genmap.mjs and genchap.mjs from world.mjs and ch1-low-road.scene.json, with a shared key, scale bar and title in common.mjs. Chapter 1 scene.json is rescaled to match the overview. Next: detail Ch 2 to 7 the same way and port the generator to unity-tools as a world layer.
