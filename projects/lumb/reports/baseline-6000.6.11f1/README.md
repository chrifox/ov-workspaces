# Pre-upgrade baseline, Unity 6000.6.11f1 (T-1009)

Taken 2026-12-24 from commit 1e614ecd, which is tag v0.21.0 plus two Unity 6.6 compatibility commits. Compare against this after the upgrade.

| What | Baseline | File |
|---|---|---|
| EditMode tests | 3440 total: 3405 passed, 23 failed, 12 skipped | `editmode-by-name.tsv` |
| Playtests | 21 Ch1 checks: 12 pass, 9 fail | `playtests.md` |
| C# compile warnings | 0 | below |
| Player size | 1,331,242,748 bytes, release | `build-size.md` |
| Render settings | URP assets, quality, graphics, volumes, package versions | `render-settings/` |

## EditMode

Run with `-batchmode -nographics -runTests -testPlatform EditMode`. Use the same flags after the upgrade. The 23 failures exist before the upgrade; list them with `grep 'result="Failed"' editmode-by-name.tsv`. Failure messages were not kept.

## Compile warnings

- Editor: 0 C# warnings in the playtest worktree's recompile, which covered 134 Lumb assemblies. `Lumb.QaScenarios` needs the ov QA package, so its warnings are not covered.
- Player: 0 C# warnings and 0 shader warnings in the release build log.

## Render settings

Copied from the commit. Unity rewrites `QualitySettings.asset` during a test run and the `UniversalRP*.asset` files during a build; those rewrites were discarded.

## Kept outside `Builds/`

In `ov-workspace/.cache/baseline/lumb/6000.6.11f1/`:

- `player/Lumb.exe`: 6.6 release player from this commit, written by a second build. File names and sizes match the build in `build-size.md`. It has not been launched.
- `save_v11.json`: the repo's golden save fixture, not a save from real play. To test a real one, copy it here from the game's save folder before opening the upgraded game.
- `playtest-unity.log`, `playtest-rerun.xml`, `playtest-rerun.log`, `build-unity.log`: raw output.

This folder is not in git, so a cache cleanup would delete it.
