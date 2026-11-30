# lumb status

Purpose: 3rd person Unity action-adventure RPG.
Audience: Players who want a story-driven game. A visibly changing protagonist, dense reactive characters, freedom of approach and lasting consequences.
Feel: Lonely wonder, mythic and dreamlike but grounded; lighting does the heavy lifting; short readable fights; the world visibly reacts to you.
Principles: Light and shadow are neither good nor evil; depth over breadth; replay value; gameplay over cutscenes; AA quality standard.
Non-goals: No lantern or dying-light premise, no hidden protagonist past, no voiced protagonist, no photoreal art, no companions in v1.

## Now: M-005 M-004 carry-over
0 of 5 tickets done.

Goal: Tickets not finished when M-004 shipped.

Open:
- T-256 [hold] held items position rotation and animation adjustments
- T-270 [hold] cobwebs black/bad looking
- T-314 [hold] Design spider loot and the real collectible
- T-325 [hold] Settle the slice skill tree: verify riposte and parry in code, finalise design/skill_tree_v3.json
- T-359 [draft] Human checks M-004

## Milestones
- M-001 Early prototype: shipped v0.1.0 on 2026-11-20 (7/7)
- M-002 Testable demo: movement and combat: shipped v0.2.0 on 2026-11-22 (75/75)
- M-003 Internal demo and showcase: shipped v0.3.0 on 2026-11-28 (124/124)
- M-004 Unity fellowship demo and showcase: shipped v0.4.0 on 2026-11-29 (49/49)
- M-005 M-004 carry-over: active (0/5)

## Waiting for you
0 tickets, 0 draft specs. Unassigned open tickets: 0.

## Recent decisions
- D-042 2026-11-28 [T-320] [T-320] Supersedes D-037 for the cave look and the T-320 particle limits: the owner tuned the corruption look by hand and prefers it. CaveLighting.Ambient is (0.18,0.22,0.26), fog is teal-slate (0.03,0.06,0.07) at density 0.02, and Area1Tests/CaveDarknessScenario ambient thresholds are relaxed to match. Corruption is Multiply particle mist (lake and ground), matte black vines with a halo (CaveVines), black spore motes and a glossy BlackFilm overlay; particle total is capped at 620 including CaveDust (CaveParticles.TotalCap), not 400. All fade out with CaveLook (3 s ease) on restore. Rejected: the original spec of ambient <= 0.03, 15-20 mist cards and a 400 cap, because the owner judged the reworked look better and more readable.
- D-043 2026-11-28 [T-291] [T-291] After the smith is restored his quest changes: the player returns into the cave and clears the remaining corruption, using the player light and the restore ability to clean it (mist, vines, motes, black film), instead of the smith walking the player out to a camp. Corruption is therefore cleared progressively by the player, not only by the area-wide restore fade; the CaveLook-driven fade stays as the visual mechanism. Exit gate still opens on restoration (D-038). Supersedes the T-291 escort-to-camp quest beat; the camp and smith_hook flag from T-291/T-327 are to be revisited by a follow-up ticket.
- D-044 2026-11-28 Autopilot unblock: set guessed file scopes on T-309 (RestorationEssence, RegionRestoration, CharacterScreen, Progression), T-312 (Balance, Regions, PlayerAlignment, SmithBossScenario), T-313 (Balance, Creatures, Regions, Progression), T-314 (Creatures, Collectibles, GearCatalog) because they had empty files; scopes are guesses, widen or narrow if a worker is rejected. Closed T-335 as duplicate of T-334. Left stale active T-293 untouched (live worker, unverified). Left hold/draft tickets as is.
- D-045 2026-11-28 [T-309] Autopilot unblock on lumb: set guessed file scopes on T-309, T-312, T-313, T-314 (were empty); closed T-335 as duplicate of T-334; left stale T-293 and hold/draft tickets untouched. Scopes are guesses, adjust if a worker is rejected.
- D-046 2026-11-28 [T-293] No tests for the menu rebuild; author verifies by hand
