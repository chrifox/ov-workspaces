# Ch1 performance report

Overall: PASS

- Commit: 9a8dd218
- Date: 2026-12-31 11:21 UTC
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
| zone Z01 | High | PASS | 7.04 | 8.57 | 13.30 | 30 | 4.21/5.07 | n/a | n/a | n/a | n/a | 50780/634880 | 209772544 | 1322.7 | 1965.2 | 0 |
| zone Z02 | High | PASS | 9.76 | 11.76 | 16.46 | 30 | 3.89/4.68 | n/a | n/a | n/a | n/a | 49931/651264 | 154636288 | 1294.2 | 1928.7 | 0 |
| zone Z03 | High | PASS | 7.79 | 9.62 | 16.92 | 30 | 2.68/3.37 | n/a | n/a | n/a | n/a | 48942/389120 | 186761216 | 1292.8 | 1818.4 | 0 |
| zone Z04 | High | PASS | 7.16 | 9.24 | 16.56 | 30 | 3.41/4.16 | n/a | n/a | n/a | n/a | 48772/393216 | 198795264 | 1294.3 | 1820.6 | 0 |
| zone Z05 | High | PASS | 7.76 | 11.69 | 102.58 | 30 | 3.03/3.72 | n/a | n/a | n/a | n/a | 37818/311296 | 136978432 | 1290.5 | 1872.6 | 0 |
| zone Z06 | High | PASS | 6.27 | 8.57 | 13.92 | 30 | 2.77/3.48 | n/a | n/a | n/a | n/a | 44690/630784 | 205574144 | 1300.3 | 1880.9 | 0 |
| zone Z07 | High | PASS | 5.70 | 7.90 | 11.52 | 30 | 2.85/3.55 | n/a | n/a | n/a | n/a | 42687/372736 | 214073344 | 1299.8 | 1826.7 | 0 |
| crowd coop 6 enemies | High | PASS | 12.43 | 15.55 | 24.95 | 30 | 2.40/4.99 | n/a | n/a | n/a | n/a | 119885/512000 | 289882112 | 1446.6 | 1952.2 | 0 |

Note: n/a means the counter was unavailable in this run.
