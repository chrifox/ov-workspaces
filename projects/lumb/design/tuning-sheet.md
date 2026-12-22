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
| Ability cost, cooldown, damage | see data | same file, `abilities` |

## Attunement ([guess], see attunement-rules.md)

| Value | Now |
|---|---|
| Deed weight: small / quest / boss | 1 / 3 / 8 |
| Share of weight that sets attunement | 60% |
| Stage thresholds | 10, 25, 50 points |
| Bonus and penalty per stage | 5%, 10%, 15% |
| Respec fee after first boss | flat essence fee per node |
| Partner Mend: accept window / cooldown / stamina | 4 s / 20 s / 25 |
