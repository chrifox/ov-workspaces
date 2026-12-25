# Playtest baseline, Unity 6000.6.11f1

Commit 1e614ecd, worktree `_wt/lumb-playtest`, seed 1, 2026-12-24. Every row except Z06-GOLDEN-DETOUR is a single run, so a changed result after the upgrade needs a second run before it counts as a regression.

## Ch1 checks

| Check | Result | Measured |
|---|---|---|
| COOP-P2-RESPAWN | pass | Player two alive 10.0 s after the kill (limit 12 s) |
| CONTINUE-S1 | pass | 1.0 m from cairn S1 after 5.0 s, grounded |
| CONTINUE-S4 | pass | 1.0 m from cairn S4 after 5.0 s, grounded |
| NEWGAME-STALE-CAIRN | pass | Last visited cairn none |
| Z01-GOLDEN | fail | 180 s cap, 3/4; missing `ch1_starter_gift_bow`; bot on: open the bow chest in the hollow |
| Z02-GOLDEN | pass | 3/3 |
| Z03-GOLDEN | fail | Stuck 20 s, 2/3; missing `ch1-z03-ghoul`; bot on: end the E-Z03-ruin ghoul with the spade |
| Z04-GOLDEN | fail | 180 s cap, 1/4; missing `ch1-z04-body-1`, `-2`, `-3`; bot on: kneel at body-3 |
| Z05-GOLDEN | fail | 180 s cap, 2/4; missing `guide-ending`, `guide-dog`; bot on: fight the guide in the arena |
| Z06-GOLDEN-DETOUR | fail | Aborted while starting: unhandled assert "LumbInput.Interface.Disable() has not been called" from `LumbInput.Finalize`. Run twice: the full run also stopped here with no result line; the message is from the rerun |
| Z01-MONKEY | pass | 0.0 m under, 0.0 m outside |
| Z02-MONKEY | pass | 0.0 m under, 18.7 m outside |
| Z03-MONKEY | pass | 0.0 m under, 10.3 m outside |
| Z04-MONKEY | pass | 0.0 m under, 5.8 m outside |
| Z05-MONKEY | pass | 0.0 m under, 1.7 m outside |
| Z06-MONKEY | pass | 0.0 m under, 0.0 m outside |
| Z01-WAKE-LEAD | fail | Stuck 20 s; wake wounds 2, Scruff led True, cairn 1 visited False |
| Z02-NO-REGEN | pass | Wounds 1 after the wound, 1 after 20 s |
| Z03-SPADE-ENDS-GHOUL | fail | Bot start: player dropped 5.2 m below W3 after the start teleport |
| Z05-GUIDE-STAGES | fail | 180 s cap; Meeting > Transforming repeats after the first Fighting; kneel options not yet |
| Z03-RUIN-TORCH | fail | Stuck 20 s; torch out and ghoul roused 0.02 s after the shot; deed `ch1-z03-ghoul` not recorded |

## Combat arena

- Ambush traces (`CombatArenaAmbushTests`): `spider-ambush-hide`, `spider-ambush-ledge`, `spider-ambush` and `spider-ambush-side` each logged windup, attack and 1 hit, 0 whiffs, 0 near misses.
- `CombatArenaBotTests` is not in the baseline. It is not part of the playtest command. The run ended at its 40 minute cap after boar-family (sword and bow, win rate 0.00).
- That cap also means Unity wrote no results XML for this run. The rows above come from the result lines in the log.

## Unit tests

`PlaytestLogicTests`: 16 of 16 pass (rerun, `playtest-rerun.xml` beside the raw log).

## Not done

- The failures are untriaged and no tickets were filed. Whether each is a game bug or a bot bug is unknown.

Raw log: `ov-workspace/.cache/baseline/lumb/6000.6.11f1/playtest-unity.log`.

Rerun after the upgrade with the command in `../ch1-playtest-run-2026-12-13.md`, adding `Lumb.Playtest.Ch1ReworkTests` and `Lumb.Playtest.PlaytestLogicTests` to its `-testFilter`.
