# 06 Layout algorithms for the zoom page

## Position: one default, a squarified treemap with stable ordering, run in the browser

Default layout: **nested squarified treemap, ordered by a stable key (not by size), computed in the browser, once per (node, viewport size), cached by node id.** Reuse `web/src/lib/treemap.ts` as the core. Rendering uses DOM/SVG for the focused level plus one level of children (see zoom section).

Why a treemap and not the others:
- Every project in the test set is a containment hierarchy (repo > dir > file > symbol; lumb > Assets > Characters > model). Containment maps to nesting directly. The user wants "everything in the project" on one page, so the layout has to fill a rectangle with no wasted area. Treemaps use ~100% of area; circle packing wastes ~20-25% and nested circles are hard to label; sunburst/icicle spend area on depth and make leaves tiny; force/graph layouts are non-deterministic, unlabelled blobs with no sense of "size".
- The existing code already does squarify, group headers and labelled thresholds, so extra cost is near zero. No new dependency (d3-hierarchy would be a dep; do not add it, squarify is ~50 lines and we own it).

## Weaknesses of the current treemap.ts that must be fixed before reuse

1. **Sorted by value descending**, so a small edit can reorder siblings and the whole map jumps. For a page people return to, spatial memory is the product. Fix: sort siblings by a stable key (kind, then name, or a persisted order), then squarify in that order. Squarify tolerates unsorted input; aspect ratios get slightly worse (typically 10-20% worse worst-case ratio). Accept it. Alternative if ratios look bad: sort by value but quantise values to log2 buckets, so small changes do not reorder. I recommend the stable-key sort first.
2. **Depth is 2 levels hardcoded** (dir > file). Needs a recursive `layoutTree(node, rect, depth)` with header/pad per level, same constants.
3. **Value is lines of code.** Must become a per-kind weight function (below).
4. `worstRatio` uses `Math.max(...areas)` and spread allocation in an inner loop: O(n^2) per row. Fine under ~2,000 children, bad at lumb's Assets scale. Incremental sum/min/max fix makes it O(n).

## Mixed-kind children

A folder can hold code, a design doc, 40 tickets and an audio file. Pure size-weighting makes tickets and audio vanish or dominate. Rules:
- **Weight = clamp(log-ish scale of a kind-specific size, floor, cap).** Code: lines. Markdown: words/10. Audio/image/model: fixed "asset" weight equal to the median file in that folder (they have no natural size; bytes mislead because a 40 MB model is not 40x more important). Tickets: weight 1 each plus a bonus for open state. Floor ensures every item gets at least a clickable minimum cell (target 24x24 px at the zoom where it is shown).
- **Group by kind first inside a node when there are 3+ kinds** (synthetic child nodes "Code", "Docs", "Tickets"). Two sibling levels with a header is cheap and gives the user a predictable place for things. Do not interleave kinds in one flat squarify run.
- Do not use value = 0 skipping (current code filters out value <= 0); empty items still need a cell if they are "everything in the project". Use the floor.

## Semantic zoom: layout changes by zoom level

Do not scale one giant layout. Zoom = **navigate to a node, re-run layout for that node at full viewport size**, animate with a transform between old and new rects (FLIP: the child's old rect becomes the new full-viewport rect).
- Layout depth per view: render the focused node + 2 levels below. Level 2 cells are shown as plain labelled tiles; level 3 is drawn only as colour/texture density, no labels. Cap visible cells at ~1,500 DOM nodes; above that, aggregate the smallest cells into a single "+N more" cell (sized as their sum, clickable to expand).
- Thresholds (reuse existing numbers): header label needs w >= 60 and h >= 36; cell is drawn individually only if w*h >= 400 px^2 (about 20x20); smaller cells merge into the aggregate.
- At leaf level (a file, a function, a single asset) the treemap stops. The leaf view is a **different renderer** (code view, image/audio preview, ticket detail). Layout code never needs to draw leaf content.
- Map projects (lumb world map) are the one legitimate deviation: if a node carries real coordinates (the world map, a scene), use those coordinates as its layout (a "spatial" layout kind), and treemap the siblings around it. Same data contract: `layout: 'treemap' | 'spatial' | 'list'` on a node.

## When to deviate

| Situation | Layout |
|---|---|
| Node has intrinsic geometry (maps, scenes, UV, floor plan) | spatial, use the stored coordinates |
| Fewer than 4 children or very uneven (one child > 80%) | slice-and-dice strip or simple list; squarify makes thin slivers |
| Ordered content (chapters, story beats, milestones, ticket flow) | ordered strip/timeline layout in reading order, not treemap |
| Many children (> 1,500) with no structure | virtualised grid/list with search, not a map |
| Related-items panel (the "second UI element") | **not** a layout of the main map: a radial or simple list grouped by relation type. A force graph is acceptable only here, with fixed seed, and capped at ~50 nodes. |

Circle packing, sunburst and icicle: skip. Icicle is only good as a breadcrumb/ancestry strip (a one-row bar of ancestors), which is a nice small use.

## Stability and determinism

- Layout is a **pure function** `layout(tree, rect, params) -> Map<id, Rect>`. No randomness, no Date. Same input, same output, trivially unit-testable (vitest, snapshot rects).
- Children ordering key must be total (kind, name, id) so ties never depend on map iteration or API order.
- On data refresh (react-query refetch, ticket change), **diff by id and animate rect to rect (150-250 ms)**; never re-sort. Size changes only move neighbours slightly because order is stable.
- Weights should be smoothed: round to 2 significant figures before layout, so a 1-line code change does not move anything.
- Round rects to whole pixels at the end, not during, so rounding error does not accumulate across levels.

## Where layout runs

- **Browser, main thread**, in a `useMemo` keyed on (node id, size, data version). The focused node plus 2 levels is a few thousand rects, well under 10 ms with the O(n) fix. A Web Worker is not justified until trees exceed ~50k visible nodes, which we never render.
- **Go side does not do geometry.** Go supplies the tree: `{id, kind, name, weight, children?, childCount, hasMore}` with weights already computed, lazily by depth (`GET /api/p/:project/zoom/:nodeId?depth=2`). Reason: Go knows file sizes and kinds; the viewport is only known client side. Splitting this way keeps layout out of the API contract and keeps `treemap.ts` the only geometry code.
- Pixi.js (a new dependency) is not needed for layout; layout is the same either way. For the render side, DOM/SVG with CSS-transform animation is enough for ~1,500 cells and keeps a11y (buttons, focus, labels) for free. Revisit pixi only if a profile shows more than ~5,000 simultaneous cells.

## Risks
1. Spatial memory loss if ordering is ever by value or if kinds are interleaved; the map then reshuffles and the page feels random.
2. Weight design: any single weighting is wrong for some project (novel-notes, lumb assets). Needs a per-project override in project.toml (`zoom.weights`), but keep defaults good enough that none are required.

## Expected disagreement
Someone will propose a force-directed graph of "everything related" as the main view; it looks impressive and is useless for navigation (hairball above ~100 nodes, no stable positions, no size encoding).
