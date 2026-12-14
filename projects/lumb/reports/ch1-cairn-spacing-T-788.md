# Ch1 cairn spacing and enemy coverage (T-788)

Limits (`Ch1CairnSpacing`): fight rim to nearest cairn 60 m; consecutive main-road cairns 150 m (tests keep a 10 m margin); uncovered road 100 m inside the coverage scope (Z03 plus links Z02>Z03 and Z03>Z04). Exempt zones, no enemies by ticket: Z01, Z02, Z04, Z05.

Fight rim distance = walk distance from cairn to fight centre minus fight radius (aggro; boss 30; lookout 0). Walk distance = straight line when both are in the same zone outline, else off-road leg + main-road arc + off-road leg.

## Cairns and enemies per zone

| Zone | Cairns before | Cairns after | Enemy groups before | Enemy groups after |
|---|---|---|---|---|
| Z01 | S1 | S1 | 2 | 2 |
| Z02 | S2 | S1b, S2, S2b | 1 | 1 |
| Z03 | S3 | S2c, S3, S3b | 3 | 8 (5 new: link-west boar, link-east boar pair, yard-west ghoul, yard-east boar, link-hollow ghoul) |
| Z04 | none | S3c | 1 | 1 |
| Z05 | S5 | S4b, S5 | 0 | 0 |
| Z06 | S4 | S4 | 1 | 1 |

New ids sort in road order (S1b between S1 and S2, and so on) so `Ch1Rest.LastSavedShrine` keeps picking the furthest lit cairn.

## Main-road cairn gaps (m)

Before: S1>S2 235, S2>S3 300, S3>S5 411.
After: S1>S1b 128, S1b>S2 108, S2>S2b 113, S2b>S2c 90, S2c>S3 96, S3>S3b 84, S3b>S3c 132, S3c>S4b 135, S4b>S5 60. Max 135.

## Fight rim distance to nearest cairn (m), after

Z03 new: link-west 43 (S2b), link-east 19, yard-west 18, yard-east 10, link-hollow 31. Existing: L-arches 40, boss 25, Z01 ghoul 0, Z01 boar 46, Z02 sneak 2, Z06 stag 32, well 0, ruin 43, patrol 5, Z04 edge 59.
Before the change the worst were Z04 edge 127, well 85, sneak 76, ruin 51.

## Longest uncovered road

| | Overall | In scope |
|---|---|---|
| Before | 454 m | 231 m |
| After | 237 m | 74 m |

In-scope uncovered runs after: 55, 74, 40, 50 m.

## Known gaps (exempt zones, no enemies allowed by the ticket)

Uncovered stretches after: Z01 start 26 m, Z01/Z02 junction road 50 m, Z02 223 m, Z04 71 m, Z05 235 m. These need a ticket owner decision (enemies or accepted).
