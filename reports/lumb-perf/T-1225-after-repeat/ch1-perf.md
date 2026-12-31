# Ch1 performance report

Overall: PASS

- Commit: 9a8dd218
- Date: 2026-12-31 11:24 UTC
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
| crowd coop 6 enemies | High | PASS | 12.50 | 16.06 | 21.49 | 30 | 2.40/5.07 | n/a | n/a | n/a | n/a | 123382/417792 | 296857600 | 1381.7 | 1891.3 | 0 |

Note: n/a means the counter was unavailable in this run.
