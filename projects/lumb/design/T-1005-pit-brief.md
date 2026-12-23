# T-1005 brief: lime quarry reused as a plague pit (author approved 2026-12-23)

Do not sweep parameters. Set the shape directly from the numbers below. If 5 m relief does not fit after one adjustment, take 4 m and move on.

## Pit
- Move from (838,108) to about (850,126); delete both old bowls and the old pit edits in the current diff. If it does not fit there, try (827,117), 14 m from the road.
- Side-hill quarry: floor about 8x6 m, south back wall in two steps with ledges and scree at the foot, open north side with a walk ramp (about 30 degrees), low spoil bank, lime crust.
- Two players side by side on floor, ramp and ledges. No round funnel, no identical rings.
- Pale lime and bones visible from the road; a cache on the far ledge.
- Extend the Z04 walkable outline to cover it. Move the pit marker, cache and exit gate with it.

## Generator
- Slope limit per tier: two concentric `bowl`s with `wall_power: 1`, `floor_radius = radius - run`, `graded: false`; max slope = atan(1.5 * depth / run). Or `cliff` with `rise`/`drop`, `tiers` (`ledge`), `step_reach`; keep roads beyond 1.5 x `step_reach`.
- Ledges 4 m wide, or lower `collision.max_feature` (now 4) so narrower ledges survive collision.
- Add a `fine_grid` over the pit and the mine scarp.

## Road jump and mine scarp
- Cause: the plain `cliffSouthWest` lift keys to the zone outline (vertex (904,102)) and ignores roads; it stops at the Z04/Z05 nearest-zone border.
- Starting that cliff at (922,128) or (912,114) removes the jump.
- The mine face then still has slopes over 65 degrees near (880,152): break it into two benches (about 6 m and 5 m faces, 4 m benches, scree below). Rework the Z04-Z05 seam as needed. The `cliff` at [852,152] makes no face.
- Lower the mine-entry marker to the new ground (about 13 m), matching the built collision terrain (this supersedes the 48.5 m in D-219).

## Uncommitted state
`design/maps` holds a partial earlier attempt. A copy is in `.cache/t1005-backup/`.
