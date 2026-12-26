# Tuning sheet

One place for numbers still to be playtested. Code values win over this page; update both together.

## Combat (set by T-954, to playtest)

| Value | Now | Source |
|---|---|---|
| Dodge length / i-frames | 0.55 s / 0.33 s | `CombatTuning` |
| Attack buffer | 0.2 s | `CombatTuning.AttackBuffer` |
| Stagger chain before recovery | 2, then 1.0 s | `CombatTuning.StaggerChainLimit` |
| Knockback per target | once per 0.8 s | `CombatTuning.KnockbackRepeatSeconds` |
| Time to kill band | sword against each Ch1 enemy, +-15% | `BalanceValidator.TtkBand` |
| Weapon timings and stamina | see data | `Resources/ItemData/weapons.json` |
| Light attack totals (s) | sword, falchion 0.94; shortsword, dagger 0.80; axe, mace, bow 1.61 | `weapons.json`; never below clip length / `PlayerAnimation.MaxAttackPlayback` |
| Hit window | seconds = event position x the span on `HitClose` | clip import events; extra length in `weapons.json` is recovery |
| Bow draw | 1.61 s | `BowFriction.DrawSeconds` |
| Boar walk playback cap | 3x (exempt from the stride match) | `CreatureSpawner.BoarStridePlaybackCap` |
| Ability cost, cooldown, damage | see data | same file, `abilities` |

## Attunement ([guess], see attunement-rules.md)

| Value | Now |
|---|---|
| Deed weight: small / quest / boss | 1 / 3 / 8 |
| Share of weight that sets attunement | 60% |
| Full corruption, either way | 65 points |
| Body: mist from / light glow from / eyes from | 35% / 35% / 60% |
| Stage thresholds (benefits and penalties only) | 10, 25, 50 points |
| Bonus and penalty per stage | 5%, 10%, 15% |
| Respec fee after first boss | flat essence fee per node |
| Partner Mend: accept window / cooldown / stamina | 4 s / 20 s / 25 |
