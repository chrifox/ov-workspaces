# Ch1 automated playtest run, 2026-12-13

Built on branch `playtest-bot` (merged into lumb main as db082d34, branch and worktree since removed), seed 1, Unity 6000.6.11f1.

Two sessions today. The first (below, "Earlier session") fixed the two original checks. The second added 20 checks and used three Unity runs (the limit). No errors or exceptions were logged in any run.

## Result

- 18 of 20 new checks pass.
- 1 real game bug found and filed: **T-785** (draft, unassigned, no milestone).
- 1 check still fails with an open cause: **Z00-GOLDEN** (the opening fight never starts). Not filed. See "Not verified".

## Checks

"Run" is the run the final result comes from. Each row is the last result for that check.

### Golden path (fixture `Ch1GoldenPathTests`)

A zone passes when the flags and deeds the next Labs zone start assumes are earned by play.

| Check | Result | Run | Measured | Verdict |
|---|---|---|---|---|
| Z00-GOLDEN | fail | 3 | 180 s cap, 0/2 (`ch1_opening_done`, `ch1_first_weapon_sword`). Fight stays pending. Ghoul in Approach 3.0 m from Tana for 140 s. | Open. Not filed. |
| Z01-GOLDEN | pass | 1 | 4/4 in 38 s: S1, W1, bow, hollow detour line | Works |
| Z02-GOLDEN | pass | 1 | 3/3 in 59 s: S2, W2, dying pilgrim deed | Works |
| Z03-GOLDEN | pass | 1 | 3/3 in 59 s: S3, W3, `ch1-z03-ghoul` deed | Works |
| Z04-GOLDEN | pass | 2 | 4/4 in 43 s: W4, three body keepsakes | Run 1 failed: bot bug (ring aim). Fixed. |
| Z05-GOLDEN | pass | 2 | 4/4 in 42 s: W5, boss, `guide-ending`, `guide-dog` | Run 1 failed: bot bug (ring aim). Fixed. |
| Z06-GOLDEN-DETOUR | pass | 1 | 1/1 in 99 s: S4 lit on the Z02 > Z06 > Z03 detour, road rejoined in Z03 | Works |

### Targets (fixture `Ch1TargetTests`)

| Check | Result | Run | Measured | Verdict |
|---|---|---|---|---|
| Z03-RUIN-TORCH | pass | 1 | Torch out and `E-Z03-ruin` roused 0.60 s after the shot. Deed `ch1-z03-ghoul` = kill. | Works |
| Z06-STAG | pass | 3 | Mutated at 30% health. One wind-up after the mutation, 1.00 s (spec 0.8 s, minimum 0.4 s). | Runs 1 and 2 failed: check bugs. Fixed. |

### Continue and co-op (fixture `Ch1ContinueTests`)

| Check | Result | Run | Measured | Verdict |
|---|---|---|---|---|
| COOP-P2-RESPAWN | pass | 2 | After save and Continue, player two alive 10.0 s after the kill (limit 12 s) | Run 1 failed: check bug. Fixed. |
| CONTINUE-S1 | pass | 2, 3 | 5 s after Continue the player stands 1.1 m from cairn S1, grounded | Works |
| CONTINUE-S4 | pass | 2 | 5 s after Continue the player stands 1.0 m from cairn S4, grounded | Works |
| NEWGAME-STALE-CAIRN | fail | 2 | A new game started in Z03 still had last visited cairn S4 from the game before, and the save written then named S4 | **Real game bug. T-785.** |

### Monkey (fixture `Ch1MonkeyTests`)

Random pad input for 45 s per zone, seed 1. Fails on going 5 m under the ground, 25 m outside the zones, or an input lock held 20 s.

| Check | Result | Run | Measured |
|---|---|---|---|
| Z00-MONKEY | pass | 2 | 0.0 m under, 0.0 m outside |
| Z01-MONKEY | pass | 2 | 0.0 m under, 0.0 m outside |
| Z02-MONKEY | pass | 2 | 0.0 m under, 10.9 m outside |
| Z03-MONKEY | pass | 2 | 0.0 m under, 4.5 m outside |
| Z04-MONKEY | pass | 2 | 0.0 m under, 2.0 m outside |
| Z05-MONKEY | pass | 2 | 0.0 m under, 3.5 m outside |
| Z06-MONKEY | pass | 2 | 0.0 m under, 0.0 m outside |

## Ticket filed

**T-785**: the last visited cairn survives into a new game.

- Seen in run 2: after a game that visited S4, a new game started in Z03 (S4 not lit) still reported S4, and its save named S4.
- Cause, by code reading: `Ch1Rest.ClearRespawn` (called by `Ch1Launch.PrepareNew`) does not clear `Ch1Rest._visited`. Only the domain-reload `Reset` does.
- Player route: reach a cairn, pause, Main menu, New game. The first quest flag autosaves with the old cairn id (`ProgressSaver` saves on `QuestFlags.Changed`). Continue then spawns the player at that cairn (`Ch1Level.SavedVisit`).
- Filed from `Logs/Playtest/PlaytestReport.run2-triaged.json`, a copy of the run 2 report with the two non-game failures removed and the cause added to the symptom.

## Failures that were not game bugs

| Check | Run | What went wrong | Kind |
|---|---|---|---|
| Z04-GOLDEN, Z05-GOLDEN | 1 | The bot pressed ring prompts by guessing the camera look axes. It now steers until the game offers the prompt, then presses. | Bot |
| Z06-STAG | 1 | Timed a wind-up that was already under way when the check first looked (0.02 s). | Check |
| Z06-STAG | 2 | The check's own damage stopped exactly on 30%, where the float ratio stays above the threshold. It now stops at 29%. | Check |
| COOP-P2-RESPAWN | 1 | Read the old player object during the Continue reload and reported a fall. | Check |

## Not verified

- **Z00 opening fight never starts (3 runs out of 3).** The first ghoul stops in Approach 2.9 to 3.0 m from Tana. Tana stops walking at 3 m (`MeetDistance`). The fight waits for 2.2 m (`ArriveDistance`), so it stays pending. This already holds 20 s into the zone with the player 85 m away, so the bot's walking is not the cause. Not filed because the bot uses the Labs Z00 start, which skips `Z00Director`; a real new game was not tried. To settle it: start a new game from the menu and see whether the ghoul reaches Tana.
- **NEWGAME-STALE-CAIRN can miss the bug.** In run 3 it passed with S1 left over, because a Z03 start has S1 lit and the check only goes red for an unlit cairn.
- **Mutations.** Every check records its break-it-and-see-red mutation in the report JSON. None was executed: the three runs went on the checks themselves.
- **Stag telegraph minimum.** The demo contract gives no number, only "windup of table length". The check uses `CombatTuning.MinEnemyWindup` (0.4 s). One wind-up was timed after the mutation.
- **Not asked for by the golden checks:** `ch1.hollow.lead` (needs the cairn rest menu) and `ch1_together_spoken` (two players only).
- **Frame spikes.** 3 to 8 per run, worst 2.8 to 3.0 s. Not triaged; not checked against load points.
- **After the last code change** (wording of the stale cairn message, Z00 diagnostics) only a compile check was done, no Unity run.
- Z01-GIFT-OFFER and Z04-HALT were not rerun in this session. `PlaytestLogicTests` unit tests were not run.
- No screenshots: batchmode has no frame to capture.
- Still open from the earlier session: guide left behind after a fight, dev teleport onto a waymark, Labs Z04 start on top of the edge ghoul.

## Commits (formerly on `playtest-bot`)

- ce968e3f: the bot can run errands, fight through the damage API and press ring prompts.
- b648dbe6: ruin torch and stag checks.
- 67534c42: golden path checks Z00 to Z05 and the knoll detour.
- aad53efe: Continue, player two respawn and stale cairn checks.
- 8b51feb2: seeded monkey run per zone.

## Playtest command

All 22 checks take about 35 minutes. Run it from PowerShell. It resets the persistent worktree `_wt/lumb-playtest` to main first (keeps `Library` and `Logs`), so your editor on the main checkout can stay open.

```powershell
$p='B:/Users/confo/repos/_wt/lumb-playtest'
git -C $p checkout --detach main
git -C $p clean -fd -e Library -e Logs
git -C $p checkout -- .
Remove-Item "$p/Logs/Playtest/PlaytestReport.json" -ErrorAction Ignore
& "B:/Program Files/Unity/Hub/Editor/6000.6.11f1/Editor/Unity.exe" -batchmode -projectPath $p -runTests -testPlatform PlayMode -testFilter "Lumb.Playtest.Ch1PlaytestTests;Lumb.Playtest.Ch1GoldenPathTests;Lumb.Playtest.Ch1TargetTests;Lumb.Playtest.Ch1ContinueTests;Lumb.Playtest.Ch1MonkeyTests" -testResults "$p/Logs/Playtest/results.xml" -logFile "$p/Logs/Playtest/unity.log" -playtestSeed 1 | Out-Null
powershell -NoProfile -File B:/Users/confo/ov-workspace/tools/lumb-playtest/File-PlaytestTickets.ps1 -Report "$p/Logs/Playtest/PlaytestReport.json" -Apply
```

The last line files every failure as an unassigned draft titled `[unverified] ...` (no milestone, fingerprint dedup, cap 10, rest in one overflow ticket). Drop `-Apply` for a dry run. Z00-GOLDEN will be filed until the opening fight question is settled.

## Earlier session (same day)

Four Unity runs. The last passed both checks with no logged errors.

| Check | First run | Last run | Measured (last run) | Verdict |
|---|---|---|---|---|
| Z01-GIFT-GATE, now Z01-GIFT-OFFER | fail | pass | bow given 27.8 m from `E-Z02-sneak`, 32 s in | Check wrong. Replaced. |
| Z04-HALT | fail | pass | halt beat done, guide moved on over 5 m, 35 s in | Bot bug. Fixed. |

**Z01.** The check expected the guide to wait 60 to 70 s for the gift. That wait (`GuideGates.GiftWaits`, T-781, b99b530c) was removed from main by b466dd22: the guide now sets off at once and gives the bow within 35 m of the sneak trigger. The check walks the road from the guide and passes when the bow arrives by 40 m, and fails if the player gets within 10 m without it.

**Z04.** The player never walked off the map. The bot teleported them onto the W4 waymark marker and they fell from that frame. Ground under the marker is 7.47 m and the teleport put the feet at 7.84 m, so the likely cause is the waymark prop's collider; that part is not proven. Starting on the road 5 m away, the player stayed grounded in all three runs. A second bot fault hid behind it: the Labs Z04 start drops the player on the `E-Z04-edge` ghoul, `GuideAssist` fires, and the guide was left walking 600 m from Z01 at 3 m/s. The bot now places her at her route spot.

Commits: 8c98cbde (Z01 gift offer check), f40eb0c5 (fall detector and 5 s position trail), b7f10a77 (Z04 road start with the guide placed).
