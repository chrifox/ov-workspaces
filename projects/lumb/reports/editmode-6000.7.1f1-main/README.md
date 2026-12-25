# Edit-mode tests on lumb main after M-053 (e272c28d, Unity 6000.7.1f1)

Run 2026-12-24 in `_wt/lumb-playtest`: 3507 total, 3476 passed, 19 failed, 12 skipped. The 6.6 baseline had 23 failures.

Five Chapter 1 layout tests fail here but passed in the baseline. The layout files did not change between the two runs, and the stump and scatter tree the tests name are in the committed files. The baseline most likely read older layout data. Not caused by the upgrade.

- DressingStaysOffTheRoad: Z04 stump at (782, 100) is on the road.
- ScatterKeepsClearOfDressing: alder at (500.58, 81.52) overlaps Z06 deadwood.
- EveryFightLiesWithinTheRimLimitOfACairn: E-Z07-marsh-walker is 61.9 m from a cairn, the limit is 60 m.
- NoMarkerOrEncounterEntryNamesTheStagOrTheDeer: E-Z06 still names a stag.
- OpeningRoadGlimpsesAreInFrontOfTheSpawnView: 9 glimpses, the test expects 6.

Nine baseline failures in the Chapter 1 cairn, encounter and waymark tests pass here.
