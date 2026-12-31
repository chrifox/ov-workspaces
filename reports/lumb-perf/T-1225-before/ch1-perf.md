# Ch1 performance report

Overall: PASS

- Commit: 2113611f-before
- Date: 2026-12-31 11:20 UTC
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
| zone Z01 | High | PASS | 8.64 | 10.35 | 17.20 | 30 | 4.22/5.08 | n/a | n/a | n/a | n/a | 51691/368640 | 174870528 | 1351.0 | 2135.2 | 0 |
| zone Z02 | High | PASS | 11.27 | 13.69 | 19.47 | 30 | 3.92/4.48 | n/a | n/a | n/a | n/a | 49941/856064 | 132493312 | 1305.5 | 2047.7 | 0 |
| zone Z03 | High | PASS | 9.06 | 10.90 | 19.14 | 30 | 2.67/3.35 | n/a | n/a | n/a | n/a | 49577/352256 | 163258368 | 1304.0 | 1909.8 | 0 |
| zone Z04 | High | PASS | 9.44 | 11.76 | 18.34 | 30 | 3.40/3.88 | n/a | n/a | n/a | n/a | 48974/368640 | 155394048 | 1303.9 | 1887.3 | 0 |
| zone Z05 | High | PASS | 8.47 | 12.55 | 104.02 | 30 | 3.08/3.57 | n/a | n/a | n/a | n/a | 41549/335872 | 135200768 | 1299.6 | 1955.7 | 0 |
| zone Z06 | High | PASS | 6.71 | 8.95 | 15.74 | 30 | 2.82/3.27 | n/a | n/a | n/a | n/a | 47434/364544 | 202969088 | 1308.5 | 1965.0 | 0 |
| zone Z07 | High | PASS | 5.83 | 7.69 | 12.63 | 30 | 2.89/3.33 | n/a | n/a | n/a | n/a | 46350/573440 | 228642816 | 1305.8 | 1882.7 | 0 |
| crowd coop 6 enemies | High | PASS | 13.00 | 17.47 | 23.62 | 30 | 2.42/4.93 | n/a | n/a | n/a | n/a | 119855/425984 | 276385792 | 1428.0 | 2250.4 | 0 |

Note: n/a means the counter was unavailable in this run.
