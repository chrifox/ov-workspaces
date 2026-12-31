# Ch1 performance report

Overall: PASS

- Commit: 2113611f-before
- Date: 2026-12-31 11:22 UTC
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
| crowd coop 6 enemies | High | PASS | 12.94 | 16.95 | 21.14 | 30 | 2.44/4.91 | n/a | n/a | n/a | n/a | 119988/548864 | 277532672 | 1412.0 | 2075.4 | 0 |

Note: n/a means the counter was unavailable in this run.
