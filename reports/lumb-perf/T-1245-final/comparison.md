# M-066 final performance report (T-1245)

**Frame budget: PASS** on all 51 segments (median <= 16.6 ms, p99 <= 22.2 ms, no errors).
**No zone-change frame over 22.2 ms: FAIL** on crossing Z04>Z05, on all three tiers.

## What was compared

- Baseline: T-1224, commit faa9b5ec, 2026-12-31 09:42 UTC, `../ch1-perf.md`
- Final: commit 8cc83bc8, 2026-12-31 13:08 UTC, `ch1-perf.md`
- Hardware, both: NVIDIA GeForce RTX 5070, AMD Ryzen 7 9700X 8-Core Processor, 1920x1080, release player, default settings per tier
- The low end (RTX 30 series, D-266) is **not measured**.
- The author ran the final build and reports no Unity process running during any tier.

## Gain of the milestone

- Median frame time is lower in 48 of 48 shared segments, p99 in 48 of 48.

| Tier | Mean median ms | Mean p99 ms | Peak system MB |
|---|---|---|---|
| Low | 7.99 > 6.83 | 10.64 > 9.11 | 1833 > 1818 |
| Medium | 8.61 > 7.54 | 11.14 > 9.89 | 2095 > 2080 |
| High | 8.90 > 7.69 | 11.50 > 10.04 | 2043 > 1891 |

Means cover the 16 segments per tier that both runs have.

## Memory on Low against 8 GB

**PASS.** Peak system memory on Low is 1818 MB (crossing Z01>Z02), 22% of 8192 MB. Baseline peak: 1833 MB.
This is the game's memory on a machine with more than 8 GB. It was not run on an 8 GB machine, and video memory was not measured.

## Zones and zone changes

Budget is the verdict. Worst frame is the single slowest frame.

| Segment | Low budget / worst ms | Medium budget / worst ms | High budget / worst ms |
|---|---|---|---|
| zone Z01 | PASS / 11.28 | PASS / 12.39 | PASS / 13.11 |
| zone Z02 | PASS / 12.03 | PASS / 12.62 | PASS / 12.77 |
| zone Z03 | PASS / 11.09 | PASS / 10.82 | PASS / 10.77 |
| zone Z04 | PASS / 10.47 | PASS / 10.55 | PASS / 10.53 |
| zone Z05 | PASS / 10.99 | PASS / 12.16 | PASS / 11.92 |
| zone Z06 | PASS / 10.38 | PASS / 10.77 | PASS / 11.17 |
| zone Z07 | PASS / 9.34 | PASS / 10.19 | PASS / 10.30 |
| crossing Z01>Z02 | PASS / 13.76 | PASS / 13.81 | PASS / 13.55 |
| crossing Z02>Z03 | PASS / 11.53 | PASS / 13.24 | PASS / 12.39 |
| crossing Z03>Z04 | PASS / 12.43 | PASS / 11.95 | PASS / 11.35 |
| crossing Z04>Z05 | PASS / 31.91 | PASS / 32.53 | PASS / 33.28 |
| crossing Z05>Z06 | PASS / 13.60 | PASS / 15.65 | PASS / 16.53 |
| crossing Z06>Z07 | PASS / 11.68 | PASS / 15.24 | PASS / 15.71 |

## Failing

No zone or segment fails the frame budget.

### Crossing Z04>Z05: one frame over 22.2 ms

| Tier | Baseline worst ms | Final worst ms | Final p99 ms | Final GPU p99 ms |
|---|---|---|---|---|
| Low | 34.48 | 31.91 | 8.80 | 1.60 |
| Medium | 37.96 | 32.53 | 10.32 | 2.87 |
| High | 32.49 | 33.28 | 11.18 | 3.64 |

- Largest cost: CPU work in a single frame on entering Z05. This is inferred from the low GPU p99; GPU time of that frame itself was not recorded.
- The code responsible is **not identified**. The release player records no per-system timings.
- No other crossing has a frame over 22.2 ms.
- Proposed ticket: "Entering Z05 from Z04 has no frame over 22.2 ms". Profile that crossing in a development build, name the work in the slow frame, then spread it over frames or move it to loading.

## Crowd segment (not in the baseline)

6 enemies and 2 players, High only. T-1225 added it, so it is compared with that ticket's two runs before its change (commit 2113611f).

| Run | Median ms | p99 ms | Worst ms | System MB |
|---|---|---|---|---|
| Before, run 1 | 13.00 | 17.47 | 23.62 | 2250 |
| Before, run 2 | 12.94 | 16.95 | 21.14 | 2075 |
| Final | 13.41 | 16.52 | 19.78 | 1911 |

The final median is 0.4 to 0.5 ms **higher** than before, while p99, worst frame and memory are lower. It is one final run, so the median difference is not confirmed.

Final crowd on the other tiers:

- Low: PASS, median 11.18 ms, p99 14.36 ms, worst 16.78 ms
- Medium: PASS, median 12.44 ms, p99 15.50 ms, worst 17.38 ms

## Every baseline number, baseline > final

Batches, SetPass, triangles and shadow casters are n/a in both runs (release players do not report them). GC is approximate heap growth. Sample seconds are the same in both runs (zones and fights 30, crossings 25). Errors are 0 everywhere.

### Frame time (ms)

| Segment | Tier | Median | p99 | Worst | GPU median | GPU p99 |
|---|---|---|---|---|---|---|
| zone Z01 | Low | 9.03 > 7.16 | 11.45 > 9.53 | 16.61 > 11.28 | 1.79 > 1.66 | 2.26 > 2.12 |
| zone Z02 | Low | 7.93 > 6.39 | 10.42 > 8.83 | 18.66 > 12.03 | 1.63 > 1.61 | 2.07 > 2.04 |
| zone Z03 | Low | 7.67 > 6.16 | 9.72 > 8.21 | 14.25 > 11.09 | 0.95 > 0.93 | 1.41 > 1.22 |
| zone Z04 | Low | 6.80 > 5.78 | 8.85 > 7.66 | 13.03 > 10.47 | 1.38 > 1.38 | 1.80 > 1.72 |
| zone Z05 | Low | 8.02 > 6.62 | 10.01 > 8.53 | 14.24 > 10.99 | 1.23 > 1.19 | 1.69 > 1.58 |
| zone Z06 | Low | 6.31 > 5.77 | 8.77 > 8.00 | 11.72 > 10.38 | 1.06 > 1.01 | 1.47 > 1.34 |
| zone Z07 | Low | 5.51 > 5.29 | 7.73 > 7.31 | 11.66 > 9.34 | 1.14 > 1.13 | 1.49 > 1.46 |
| crossing Z01>Z02 | Low | 8.67 > 7.44 | 13.62 > 9.61 | 26.07 > 13.76 | 1.68 > 1.65 | 2.29 > 2.09 |
| crossing Z02>Z03 | Low | 8.31 > 7.09 | 10.72 > 9.20 | 17.87 > 11.53 | 1.30 > 1.30 | 2.05 > 1.74 |
| crossing Z03>Z04 | Low | 7.53 > 6.39 | 10.15 > 8.41 | 14.08 > 12.43 | 1.40 > 1.41 | 1.90 > 1.82 |
| crossing Z04>Z05 | Low | 7.42 > 6.33 | 10.69 > 8.80 | 34.48 > 31.91 | 1.23 > 1.21 | 1.63 > 1.60 |
| crossing Z05>Z06 | Low | 7.03 > 6.17 | 9.52 > 8.28 | 17.96 > 13.60 | 1.15 > 1.11 | 1.66 > 1.57 |
| crossing Z06>Z07 | Low | 6.19 > 5.85 | 8.37 > 8.21 | 12.37 > 11.68 | 1.17 > 1.16 | 1.58 > 1.53 |
| boss | Low | 11.05 > 10.22 | 14.38 > 13.10 | 17.58 > 15.55 | 1.52 > 1.53 | 2.06 > 2.03 |
| coop split screen Z03 | Low | 12.84 > 10.63 | 15.94 > 13.52 | 19.47 > 16.04 | 1.63 > 1.65 | 2.27 > 2.19 |
| fight 6 spawned enemies | Low | 7.55 > 6.03 | 9.82 > 8.51 | 16.41 > 10.53 | 1.39 > 1.36 | 2.15 > 2.10 |
| zone Z01 | Medium | 9.69 > 7.76 | 12.22 > 9.97 | 17.64 > 12.39 | 3.40 > 3.27 | 3.86 > 3.74 |
| zone Z02 | Medium | 8.41 > 6.85 | 10.65 > 9.24 | 17.24 > 12.62 | 3.24 > 3.17 | 3.68 > 3.65 |
| zone Z03 | Medium | 8.09 > 6.50 | 10.25 > 8.55 | 16.38 > 10.82 | 1.94 > 1.90 | 2.39 > 2.35 |
| zone Z04 | Medium | 7.14 > 6.11 | 9.28 > 8.24 | 13.39 > 10.55 | 2.62 > 2.62 | 3.07 > 3.05 |
| zone Z05 | Medium | 8.88 > 7.30 | 11.27 > 9.25 | 14.84 > 12.16 | 2.43 > 2.37 | 2.91 > 2.82 |
| zone Z06 | Medium | 6.78 > 6.02 | 9.14 > 8.15 | 12.95 > 10.77 | 2.06 > 1.96 | 2.52 > 2.41 |
| zone Z07 | Medium | 5.77 > 5.42 | 7.90 > 7.46 | 11.79 > 10.19 | 2.15 > 2.14 | 2.58 > 2.56 |
| crossing Z01>Z02 | Medium | 9.50 > 8.14 | 11.77 > 10.72 | 16.29 > 13.81 | 3.29 > 3.24 | 3.78 > 3.69 |
| crossing Z02>Z03 | Medium | 9.46 > 8.45 | 11.84 > 10.39 | 17.92 > 13.24 | 2.67 > 2.63 | 3.31 > 3.25 |
| crossing Z03>Z04 | Medium | 8.09 > 7.88 | 10.23 > 10.04 | 14.97 > 11.95 | 2.71 > 2.71 | 3.30 > 3.32 |
| crossing Z04>Z05 | Medium | 8.02 > 7.03 | 11.62 > 10.32 | 37.96 > 32.53 | 2.45 > 2.39 | 2.94 > 2.87 |
| crossing Z05>Z06 | Medium | 7.91 > 6.90 | 10.45 > 9.14 | 17.38 > 15.65 | 2.27 > 2.20 | 2.94 > 2.85 |
| crossing Z06>Z07 | Medium | 7.07 > 6.45 | 10.07 > 8.71 | 17.10 > 15.24 | 2.29 > 2.23 | 2.78 > 2.72 |
| boss | Medium | 12.08 > 11.40 | 15.20 > 14.32 | 18.22 > 17.12 | 2.91 > 2.89 | 3.41 > 3.35 |
| coop split screen Z03 | Medium | 13.18 > 11.85 | 16.36 > 14.73 | 20.54 > 16.76 | 3.17 > 3.16 | 3.78 > 3.66 |
| fight 6 spawned enemies | Medium | 7.70 > 6.65 | 9.99 > 9.10 | 13.34 > 11.11 | 2.72 > 2.66 | 3.76 > 3.57 |
| zone Z01 | High | 9.78 > 8.01 | 12.12 > 10.10 | 21.34 > 13.11 | 4.30 > 4.24 | 5.01 > 4.70 |
| zone Z02 | High | 8.82 > 6.98 | 10.76 > 9.14 | 15.79 > 12.77 | 3.99 > 3.97 | 5.12 > 4.43 |
| zone Z03 | High | 8.38 > 6.61 | 10.52 > 8.71 | 17.35 > 10.77 | 2.66 > 2.62 | 3.75 > 3.07 |
| zone Z04 | High | 7.13 > 6.53 | 9.46 > 8.61 | 13.00 > 10.53 | 3.35 > 3.47 | 4.21 > 3.92 |
| zone Z05 | High | 9.31 > 7.70 | 11.68 > 9.51 | 15.20 > 11.92 | 3.04 > 3.00 | 3.75 > 3.46 |
| zone Z06 | High | 6.92 > 6.17 | 9.09 > 8.87 | 12.80 > 11.17 | 2.80 > 2.71 | 3.56 > 3.15 |
| zone Z07 | High | 6.02 > 5.65 | 8.81 > 7.77 | 13.13 > 10.30 | 2.88 > 2.85 | 3.70 > 3.28 |
| crossing Z01>Z02 | High | 9.55 > 8.05 | 11.76 > 9.76 | 15.47 > 13.55 | 4.12 > 4.08 | 4.64 > 4.61 |
| crossing Z02>Z03 | High | 9.10 > 7.69 | 11.04 > 9.68 | 16.88 > 12.39 | 3.48 > 3.45 | 4.28 > 4.24 |
| crossing Z03>Z04 | High | 8.27 > 7.24 | 10.33 > 9.11 | 15.29 > 11.35 | 3.63 > 3.62 | 4.24 > 4.26 |
| crossing Z04>Z05 | High | 8.13 > 7.05 | 12.58 > 11.18 | 32.49 > 33.28 | 3.25 > 3.12 | 3.78 > 3.64 |
| crossing Z05>Z06 | High | 8.08 > 7.19 | 10.99 > 9.54 | 16.64 > 16.53 | 2.97 > 2.93 | 3.66 > 3.68 |
| crossing Z06>Z07 | High | 7.17 > 6.75 | 9.47 > 8.94 | 15.97 > 15.71 | 3.09 > 3.08 | 3.59 > 3.59 |
| boss | High | 12.31 > 11.63 | 15.39 > 14.60 | 18.85 > 16.24 | 3.68 > 3.68 | 4.41 > 4.13 |
| coop split screen Z03 | High | 14.24 > 12.56 | 18.10 > 15.54 | 21.72 > 17.11 | 4.10 > 4.09 | 5.34 > 4.80 |
| fight 6 spawned enemies | High | 9.23 > 7.17 | 11.81 > 9.61 | 16.33 > 12.33 | 3.43 > 3.54 | 4.84 > 4.70 |

### Memory and GC

| Segment | Tier | GC B/frame avg | GC B/frame max | GC B total | Used MB peak | System MB peak |
|---|---|---|---|---|---|---|
| zone Z01 | Low | 44085 > 41584 | 352256 > 348160 | 143409152 > 167997440 | 1275.0 > 1283.5 | 1705.3 > 1698.6 |
| zone Z02 | Low | 44296 > 41387 | 376832 > 573440 | 161239040 > 187981824 | 1271.0 > 1282.5 | 1704.6 > 1698.6 |
| zone Z03 | Low | 43785 > 40901 | 331776 > 573440 | 167215104 > 193708032 | 1269.5 > 1282.4 | 1704.8 > 1698.8 |
| zone Z04 | Low | 43844 > 40888 | 393216 > 610304 | 186601472 > 204234752 | 1269.4 > 1281.8 | 1698.2 > 1696.6 |
| zone Z05 | Low | 43858 > 40533 | 364544 > 368640 | 160387072 > 178667520 | 1271.5 > 1282.5 | 1705.3 > 1694.6 |
| zone Z06 | Low | 44211 > 40887 | 573440 > 610304 | 201248768 > 205459456 | 1270.9 > 1281.7 | 1699.8 > 1694.7 |
| zone Z07 | Low | 43571 > 40060 | 368640 > 573440 | 216068096 > 218169344 | 1269.4 > 1281.8 | 1707.4 > 1691.0 |
| crossing Z01>Z02 | Low | 49552 > 51415 | 352256 > 385024 | 139587584 > 170184704 | 1325.0 > 1335.8 | 1832.8 > 1818.1 |
| crossing Z02>Z03 | Low | 48775 > 49067 | 1007616 > 348160 | 146079744 > 173453312 | 1291.8 > 1307.5 | 1721.2 > 1702.3 |
| crossing Z03>Z04 | Low | 50007 > 49555 | 393216 > 249856 | 163774464 > 191680512 | 1265.2 > 1289.5 | 1711.5 > 1692.0 |
| crossing Z04>Z05 | Low | 39856 > 39226 | 647168 > 798720 | 132403200 > 151019520 | 1266.6 > 1284.5 | 1711.9 > 1697.8 |
| crossing Z05>Z06 | Low | 44735 > 42372 | 339968 > 368640 | 155365376 > 167157760 | 1257.5 > 1283.2 | 1688.3 > 1699.6 |
| crossing Z06>Z07 | Low | 44249 > 41358 | 311296 > 602112 | 173809664 > 171139072 | 1267.2 > 1283.1 | 1702.1 > 1696.1 |
| boss | Low | 129292 > 109936 | 458752 > 327680 | 344821760 > 313536512 | 1321.8 > 1335.5 | 1783.7 > 1784.4 |
| coop split screen Z03 | Low | 127323 > 107361 | 479232 > 327680 | 293478400 > 294707200 | 1325.4 > 1338.1 | 1783.3 > 1780.3 |
| fight 6 spawned enemies | Low | 42450 > 38717 | 352256 > 610304 | 165896192 > 185610240 | 1273.6 > 1283.8 | 1722.4 > 1692.4 |
| zone Z01 | Medium | 42876 > 41928 | 389120 > 221184 | 129314816 > 156098560 | 1334.5 > 1310.2 | 1972.4 > 1851.3 |
| zone Z02 | Medium | 42102 > 41765 | 180224 > 348160 | 144408576 > 177709056 | 1331.4 > 1308.9 | 1971.6 > 1841.0 |
| zone Z03 | Medium | 42174 > 41215 | 348160 > 610304 | 153808896 > 184479744 | 1328.6 > 1307.8 | 1887.4 > 1840.2 |
| zone Z04 | Medium | 41113 > 41314 | 253952 > 311296 | 166219776 > 196202496 | 1326.6 > 1307.7 | 1873.6 > 1835.6 |
| zone Z05 | Medium | 41675 > 40924 | 348160 > 376832 | 138235904 > 164352000 | 1329.3 > 1307.6 | 1887.7 > 1835.3 |
| zone Z06 | Medium | 41684 > 41953 | 573440 > 573440 | 177324032 > 202129408 | 1327.0 > 1307.0 | 1867.1 > 1835.3 |
| zone Z07 | Medium | 41255 > 41100 | 315392 > 573440 | 205037568 > 217460736 | 1326.0 > 1306.0 | 1866.9 > 1834.8 |
| crossing Z01>Z02 | Medium | 52878 > 49524 | 380928 > 331776 | 137428992 > 148869120 | 1384.3 > 1363.8 | 2094.7 > 2080.1 |
| crossing Z02>Z03 | Medium | 51053 > 48560 | 458752 > 352256 | 134115328 > 143884288 | 1325.4 > 1316.3 | 1939.9 > 1867.5 |
| crossing Z03>Z04 | Medium | 50222 > 48773 | 380928 > 311296 | 153931776 > 153829376 | 1325.3 > 1313.2 | 1925.2 > 1842.0 |
| crossing Z04>Z05 | Medium | 40809 > 38988 | 827392 > 815104 | 122875904 > 134234112 | 1324.8 > 1313.3 | 1888.0 > 1845.9 |
| crossing Z05>Z06 | Medium | 43620 > 42601 | 372736 > 352256 | 135528448 > 151064576 | 1316.0 > 1316.6 | 1856.9 > 1853.7 |
| crossing Z06>Z07 | Medium | 43299 > 42224 | 630784 > 311296 | 148602880 > 159354880 | 1326.3 > 1308.9 | 1873.8 > 1846.8 |
| boss | Medium | 128728 > 123098 | 454656 > 331776 | 312680448 > 316239872 | 1388.1 > 1360.2 | 2028.3 > 1961.8 |
| coop split screen Z03 | Medium | 125519 > 120703 | 385024 > 393216 | 281915392 > 299704320 | 1388.0 > 1360.5 | 2025.7 > 1953.4 |
| fight 6 spawned enemies | Medium | 41107 > 40533 | 319488 > 311296 | 156987392 > 177573888 | 1328.9 > 1308.3 | 1888.3 > 1832.3 |
| zone Z01 | High | 43688 > 42138 | 438272 > 311296 | 129884160 > 153509888 | 1355.2 > 1344.2 | 1862.4 > 1774.3 |
| zone Z02 | High | 42694 > 42682 | 311296 > 311296 | 141873152 > 178495488 | 1351.8 > 1339.0 | 1834.2 > 1764.5 |
| zone Z03 | High | 42351 > 41898 | 352256 > 573440 | 146407424 > 184352768 | 1356.0 > 1339.6 | 1830.1 > 1765.0 |
| zone Z04 | High | 42069 > 41799 | 393216 > 618496 | 171053056 > 187760640 | 1352.1 > 1340.5 | 1815.5 > 1760.7 |
| zone Z05 | High | 42070 > 41443 | 368640 > 311296 | 132857856 > 158023680 | 1352.5 > 1340.9 | 1831.7 > 1761.7 |
| zone Z06 | High | 42565 > 41042 | 626688 > 573440 | 178008064 > 193470464 | 1351.2 > 1339.1 | 1815.0 > 1761.1 |
| zone Z07 | High | 42137 > 41802 | 303104 > 573440 | 198340608 > 213106688 | 1350.3 > 1339.0 | 1809.2 > 1754.6 |
| crossing Z01>Z02 | High | 56232 > 51163 | 380928 > 360448 | 145248256 > 157327360 | 1404.5 > 1378.5 | 2042.9 > 1891.0 |
| crossing Z02>Z03 | High | 51898 > 48110 | 405504 > 368640 | 142614528 > 155779072 | 1353.8 > 1340.6 | 1860.7 > 1804.3 |
| crossing Z03>Z04 | High | 50198 > 46364 | 311296 > 311296 | 150392832 > 158146560 | 1351.9 > 1343.0 | 1859.9 > 1806.0 |
| crossing Z04>Z05 | High | 39963 > 37137 | 794624 > 794624 | 115412992 > 124223488 | 1357.3 > 1343.8 | 1883.1 > 1774.6 |
| crossing Z05>Z06 | High | 43496 > 42425 | 339968 > 348160 | 132055040 > 144498688 | 1342.9 > 1343.8 | 1846.8 > 1776.6 |
| crossing Z06>Z07 | High | 43488 > 42602 | 311296 > 311296 | 148381696 > 154132480 | 1351.3 > 1343.1 | 1864.0 > 1776.7 |
| boss | High | 128375 > 117161 | 462848 > 454656 | 306302976 > 296181760 | 1413.5 > 1396.5 | 1980.9 > 1888.1 |
| coop split screen Z03 | High | 126023 > 114918 | 475136 > 442368 | 263135232 > 269828096 | 1412.5 > 1396.8 | 1978.6 > 1881.0 |
| fight 6 spawned enemies | High | 42380 > 40595 | 311296 > 311296 | 135405568 > 165789696 | 1356.1 > 1342.5 | 1833.6 > 1757.6 |
