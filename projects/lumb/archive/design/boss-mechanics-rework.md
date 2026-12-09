# Smith boss mechanics rework: plan

> Status 2026-12-02: describes the Area 1 cave smith boss, built before the D-047 rework. The smith is now the Chapter 6 boss and can be killed (D-047). The fight is a duel he offers as a test, or forces if the apprentice was killed (D-062). The Chapter 1 boss is the guide (D-055, D-057) and does not use this framework.

Supersedes the Attacks and telegraphs section of `smith-boss.md` (update that doc in ticket 1).

## Decisions

- Hooks into `SmithFight` phases (index 0/1/2 = phase 1/2/3). `BossPhase` (60% placeholder) and `BossPhaseTests` are deleted.
- All speed scaling removed: `BossStage.Speed` and `EnrageSpeedStep` deleted; boss walks at one fixed slow speed and attacks at 1.0 in every phase. A lapse only heals 15%.
- Walk clip only for movement. Smith never uses run/jog.
- Sparks are killable (1 hit), despawn when a restore window opens or the fight resolves. Breaks "no adds" in the doc: update it.
- Clips (Attack Jump, Ground Pound, Consume, Power Burst, Walk) exist in `Mesh2MotionAnimations.fbx`; wiring only.
- Attack set: Hammer Swing (existing) stays. Old Ground Slam is replaced by Ground Pound.
  - Phase 1: Hammer Swing, Jumping Smash, alternating.
  - Phase 2: adds Ground Pound as a follow-up to Jumping Smash (boss turns to face player first). Swing still available.
  - Phase 3: opens with Roar and sparks, then the full set; sparks keep attacking.
- Nothing attacks during a restore window; sparks and stalactites are cleared when it opens.
- Damage numbers are starting values, tuned in playtest. All live in `SmithFightData`.

## Starting values

| Move | Windup | Active | Recovery | Damage | Notes |
|---|---|---|---|---|---|
| Hammer Swing | 0.9 | 0.2 | 1.1 | 12 | parryable (unchanged) |
| Jumping Smash | 1.0 + 0.6 air | 0.2 | 1.4 | 20 hammer / 12 fissure | landing point locked at launch; fissure radius 3m; dodge only |
| Ground Pound | 1.1 | 0.3 | 1.6 | 16 AOE | radius 6m; dodge only |
| Stalactite | 1.2 marker | - | - | 10 | 4-6 per pound, 1m radius, marker visible before fall |
| Roar | 1.0 | - | 1.0 | 0 | pushback ~6m, no damage |
| Spark shot | 0.8 | - | 2.0 | 3 + burn | burn 2/s for 4s, refreshes (no stack) |

Fairness rules: every damaging area has a ground marker for its full windup; no chaining without a recovery; min 1.5s gap between moves; dodge roll i-frames beat AOE and stalactites; max 3 sparks alive.

## Tickets

Order: 1, 2, 3 first (independent). 4 needs 2 (telegraph decals). 5 needs 2 and 3. 6 needs 3 (burn, knockback) and 7. 8 last.

1. **Slow walk, strip speed scaling.** Delete `BossStage.Speed`, `EnrageSpeedStep`, `_enrage`; fixed walk speed; Walk clip only; delete `BossPhase.cs` and tests; update `smith-boss.md` and `SmithFightData` tests.
2. **Ground telegraph markers.** Reusable decal for circle/area markers on the ground that fills over a windup, plus per-attack red tint hook. Used by 4, 5, 6.
3. **Player systems: knockback and burn.** External impulse path in `PlayerController`; burn status on `HealthComponent` (tick, duration, refresh). Unit tests for both.
4. **Jumping Smash.** Animator wiring for Attack Jump, launch-locked landing, hammer hit plus fissure AOE, damage and telegraph, added to phase 1 pattern list.
5. **Ground Pound and stalactites.** Animator wiring, face-player turn, follow-up rule after Jumping Smash in phase 2+, large AOE, camera impulse, stalactite markers and falling damage.
6. **Roar and corrupted sparks.** Phase 3 opener: Power Burst clip, pushback, spawn up to 3 chest-height sparks, ranged shots with burn, 1-hit health, despawn on window and resolve.
7. **Corruption smoke VFX.** Black smoke particles at hands, arms, shoulders; intensity reduced per restoration; off when resolved.
8. **Ground protrusions VFX.** Animated spikes and rocks at jump and pound impacts and fissures. Last because it needs 4 and 5.

## Risks

- Controller is rebuilt by `PlayerAssetBuilder`; each animator ticket needs a rebuild step.
- `AttackTelegraph` has one fixed windup/active/recovery shape; Jumping Smash's air phase may need an extra state.
- Sparks add actors to an arena with `BossArenaSeal`; confirm they cannot leave it or block the restore prompt.
