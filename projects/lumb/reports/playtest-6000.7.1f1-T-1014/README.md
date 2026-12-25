# Chapter 1 playtest on Unity 6000.7.1f1 (T-1014)

Run 2026-12-24 on commit 204b97b5 in `_wt/lumb-playtest`, seed 1, one fixture at a time. Compared with `../baseline-6000.6.11f1/playtests.md`.

Result: no new failures. 12 of 21 checks pass and 9 fail, the same checks as on 6000.6.11f1. `PlaytestLogicTests` 16 of 16.

- Fail on both: Z01-GOLDEN, Z03-GOLDEN, Z04-GOLDEN, Z05-GOLDEN, Z06-GOLDEN-DETOUR, Z01-WAKE-LEAD, Z03-SPADE-ENDS-GHOUL, Z05-GUIDE-STAGES, Z03-RUIN-TORCH.
- Unity marks every Ch1 test case as failed because of messages logged while a scene closes. The results above are each check's own result in the `.json` files, as in the baseline. Z06-GOLDEN-DETOUR writes no result on either version because it stops on the `LumbInput` message at the start.
- Z03-SPADE-ENDS-GHOUL drops the player 15.1 m at its start teleport, against 5.2 m in the baseline. It failed before too.
- Each check ran once.
