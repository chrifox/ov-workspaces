# Shield archetypes from existing clips

Date: 2026-12-14. Advice only, nothing built. Clip roles are inferred from names and the weapon-types plan; GIFs were not reviewed frame by frame, so confirm raise/hold/react roles in the Animator before wiring.

Baseline (CombatTuning today): parry window 0.20s, shield drain 1 stamina per damage, block move scale 0.5, guard half-angle 100, failed parry cost 10, block-break stun 0.8s, parry stagger 2.5, max stamina 100, regen 35/s after 1s. All values below are deltas on these.

## Archetypes

| Archetype | Raise / hold / hit-react / bash clips | Parry window | Block drain per damage | Chip damage | Bash stagger | Guard move speed | Guard turn rate | Tradeoff | Still missing | Ch1 discovery |
|---|---|---|---|---|---|---|---|---|---|---|
| Buckler (parry) | Block at 1.4x (snap up) / BlockIdle / Impact (light flinch, 0.8x) / Kick at 1.3x (jab) | 0.28s | 1.5 | 20% of hit passes | 1.0 | 0.8x | 1.3x | Best parry, but leaks damage and drains fast when merely blocking | Small off-hand flick parry, buckler mesh | Dropped by a dead road-guard near the ford (Z02), small and dented |
| Heater (all-round, starter) | Block / BlockIdle / Impact / Kick at 1.0 | 0.20s (baseline) | 1.0 | 0 | 2.0 | 0.5x | 1.0x | Nothing excels; the reference | Nothing | Current Shield.fbx, owned from the start |
| Kite/tower (block) | Block2 at 0.8x (slow lift) / CrouchBlockIdle for heavy hits / Impact3 (barely moves, 0.6x) / Kick at 0.7x | 0.12s | 0.6 | 0 | 2.0 | 0.3x | 0.6x | Cheapest blocks and no leak, but a tiny parry window and slow raise; punished by flanks and quick enemies | Planted-shield brace pose, tower mesh | Hollow ruin or Waystation (Z03), on a rack too heavy to carry far |
| Spiked (bash) | Block / BlockIdle / Impact / Kick at 0.9x then PowerUp as the charged bash | 0.15s | 1.2 | 0 | 3.5 (poise break on Kick) | 0.5x | 0.9x | Bash staggers and opens a riposte, but its block and parry are worse | Shoulder-charge bash, spike mesh | Cliff Foot (Z05) or Knoll, carried by an enemy elite, off the main road |

## Redundant clips

- Block vs Block2: near duplicates, use one per archetype; keep Block as default and Block2 as the slow lift for the tower.
- CrouchBlock vs CrouchBlock2: redundant; keep one, and use only for heavy or ranged hits.
- Impact1, Impact2, Impact3: use as light, medium and heavy flinch by damage tier rather than random.
- StandingBlock.fbx is the staff block, not a shield clip; do not use it for shields.
- PowerUp is a buff pose, not a guard. Repurpose it only as the charge wind-up for the spiked bash, or drop it.

## Best clip per job

- Parry: Block sped up 1.4x with a quick cut to BlockIdle (the snap sells the timing).
- Block: BlockIdle plus Block2 raise; CrouchBlockIdle for heavy hits.
- Bash: Kick, the only offensive shield clip. Re-time its contact point by speed and offset per archetype.

## Parry window per shield

- Window length scales with how quickly the shield can be moved: buckler 0.28s, heater 0.20s, spiked 0.15s, tower 0.12s. All stay above the 0.12s boss window, so keep bosses at BossParryWindow, or a flat 0.12s if you want shields not to trivialise them.
- Keep ParryBuffer at 0.12s for all.
- Keep ParryStagger the same for every shield; a failed parry still costs 10, and the buckler pays more (about 14) to balance its larger window.
- Tune the window in animation time: speeding Block up to 1.4x should shorten the raise but extend the active-parry frame, and CombatTuning should read per-shield values from a shield profile instead of the constants.

## Notes

- Fits the vision: four archetypes, no stat treadmill. Each is a different trade of parry window, drain, leak, bash and mobility.
- Discovery is on-road-adjacent, one per zone, not random drops, matching `Ch1Finds` placement (2 to 3 m off a marker).
- Needs a shield profile type (window, drain, pass-through, bash stagger, move scale, turn scale) and `Shield.fbx` tinted or scaled for variants; no new animation required for the first pass.

## Author decisions (2026-12-14)

- Shield and weapon meshes come from the Quaternius pack "Lowpoly Medieval Weapons" (CC0): heater shield, dagger, 1h axe, 1h hammer, spear, extra swords (simple-looking ones only, author confirms if unsure), and a second wooden bow (a findable bow).
- Spiked shield is the buckler with the quarter pattern plus spikes added to the front.
- Equipping the spiked shield replaces parry with shield bash. Only `SwordShield_Kick` is a bash-like clip today; the author will source a proper shield bash if needed.

## Built shield profiles (T-895)

| Gear id | Model | Parry window | Stamina per blocked damage |
|---|---|---|---|
| gear_shield, starter_shield | Shield | 0.20 s | 1.0 |
| gear_small_shield (Small Shield) | Shield at 0.8 scale | 0.28 s | 1.5 |
| gear_shield_heater (Heater Shield) | Shield_Heater | 0.12 s | 0.6 |

Shield_Round has no item. No bash is exposed (the spiked shield is not built).
