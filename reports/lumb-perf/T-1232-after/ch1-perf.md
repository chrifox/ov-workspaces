# Ch1 performance report

Overall: PASS

- Commit: T-1232-after
- Date: 2026-12-31 11:53 UTC
- Mode: player (release)
- GPU: NVIDIA GeForce RTX 5070
- CPU: AMD Ryzen 7 9700X 8-Core Processor 
- Quality: High
- Resolution: 1920x1080
- Settings: each tier's defaults, the player's saved settings are ignored
- GC source: managed heap growth per frame (the recorder read nothing)
- Samples: zone stills are the best of 3 runs of 10 s (worst frame over all runs); other segments are one run of the seconds listed
- Contract: median <= 16.6 ms, p99 <= 22.2 ms, no errors

## Failing

None.

## Results

| Segment | Tier | Verdict | Median ms | p99 ms | Worst ms | Seconds | GPU ms median/p99 | Batches avg/max | SetPass avg/max | Tris avg/max | Shadow casters avg/max | GC B/frame avg/max | GC B total | Used MB peak | System MB peak | Errors |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| zone Z01 | High | PASS | 6.98 | 8.54 | 14.70 | 30 | 4.16/4.95 | n/a | n/a | n/a | n/a | 50993/409600 | 214220800 | 1346.1 | 1850.5 | 0 |
| zone Z02 | High | PASS | 9.69 | 11.48 | 16.27 | 30 | 3.88/4.63 | n/a | n/a | n/a | n/a | 48118/798720 | 148828160 | 1309.6 | 1779.0 | 0 |
| zone Z03 | High | PASS | 7.77 | 9.41 | 13.25 | 30 | 2.65/3.34 | n/a | n/a | n/a | n/a | 48052/311296 | 184229888 | 1314.0 | 1718.4 | 0 |
| zone Z04 | High | PASS | 7.27 | 9.19 | 11.77 | 30 | 3.45/4.20 | n/a | n/a | n/a | n/a | 47735/311296 | 193564672 | 1315.0 | 1715.6 | 0 |
| zone Z05 | High | PASS | 7.56 | 11.60 | 13.04 | 30 | 3.02/3.74 | n/a | n/a | n/a | n/a | 36786/311296 | 138461184 | 1310.6 | 1717.0 | 0 |
| zone Z06 | High | PASS | 6.27 | 8.22 | 13.33 | 30 | 2.73/3.44 | n/a | n/a | n/a | n/a | 42087/335872 | 195117056 | 1322.1 | 1725.8 | 0 |
| zone Z07 | High | PASS | 5.77 | 7.97 | 10.41 | 30 | 2.84/3.53 | n/a | n/a | n/a | n/a | 40774/573440 | 205459456 | 1322.0 | 1725.7 | 0 |

Note: n/a means the counter was unavailable in this run.
