# 05 Performance Engineer: scale

## Measured (git ls-files, read-only)
| Repo | tracked files | notes |
|---|---|---|
| lumb | 3685 (1917 are .meta, hide them -> ~1770 real) | 921 .cs, ~4.4k method-like decl lines, 332 png, 101 fbx, 82 wav, 63 mat |
| go-board | 969 | 1534 Go funcs, ~1.8k TS fn/arrow lines |
| HiveWeb | 760 | 648 ts/tsx, 1.9 MB TS source |
| CommunityAPI | 845 | .NET, symbols likely 6-10k |
| kitchen-assistant-nito | 547 | |
| novel-notes | 369 | markdown; nodes = files + headings (~3-5k) |
| unity-tools 137, language-notes 33, HiveTickets 25 | | trivial |

ov management data per project (tickets, specs, runs, reviews) adds low thousands (tickets are hundreds; runs maybe a few thousand).

Real totals per project: files 0.5-1.8k, symbols 5-12k, ov records 1-5k, assets as leaf nodes (already files). **Realistic worst case: ~20k nodes. Design ceiling: 100k.** noboard is not a git repo here (0 files), so the loader must tolerate non-git folders (walk with ignore list).

## Budgets
- Nodes in the data model: 25k typical-max, 100k hard cap (beyond: server collapses lowest level into counts).
- Nodes materialised in the renderer at any instant: <= 1,500 DOM elements or <= 5,000 Pixi display objects.
- Initial payload (level 0-2: project, top folders/areas, sub-areas): <= 50 KB gzip, <= 2k nodes. Whole-graph payload at 20k nodes ~ 2-3 MB JSON (~150 B/node), ~400 KB gzip; acceptable on localhost but never fetch at load.
- Per-level chunk fetch: <= 100 KB, <= 300 ms to first paint on loopback.
- Frame time: 16.6 ms budget; zoom/pan must stay <= 8 ms scripting. Layout recompute off the interaction path.
- Time to interactive: < 500 ms from route entry to first zoomable view (cached), < 1.5 s cold.
- JS heap: < 150 MB at 20k nodes; thumbnails capped (see below).
- Bundle: any new chunk lazy-loaded, <= 250 KB gzip (health guard and embed size matter; binary embeds web/dist).

## Progressive loading by level
Server (Go, stdlib) builds a **tree index once per git HEAD + mtime**, cached in memory and on disk under the workspace. Endpoints:
- `GET /api/p/:project/zoom/node/:id?depth=1` returns the node's children (id, kind, name, childCount, weight, small stats) plus related-item ids. `childCount` lets the UI draw "this has detail" before fetching.
- Rule: fetch depth+1 when the viewport scale crosses a node's threshold (zoom LOD), prefetch depth+2 when idle (requestIdleCallback).
- Symbols (function-level) are fetched only when a file node is >= 40% of the viewport. File bodies/previews are never in the tree; they hit existing file/preview endpoints.
- ETag = HEAD sha + ov data version; 304 on unchanged. Use `Cache-Control: no-cache` + ETag, react-query `staleTime` long, keyed per node id.
- Reuse internal/codemap; add a fast path that parses only the requested file on demand rather than the whole repo (Go AST is ms per file; C# regex extraction likewise). Whole-repo extraction for lumb (921 .cs) should stay < 1 s; if not, extract lazily per directory.

## Culling and virtualization
- Spatial index in the client: a flat quadtree or simple grid over world coordinates (layout is static after compute). Per frame: query viewport rect, drop nodes whose projected size < ~4 px (draw parent as a solid block), and whose rect is off-screen.
- Semantic LOD tiers by projected size: < 4 px = nothing (parent fill); 4-40 px = box only; 40-160 px = box + label; > 160 px = children drawn. Only ever recurse one level below "readable".
- Labels are the real cost (text layout), not boxes. Cap visible labels at ~300.
- Related-items panel is an ordinary virtualised list (windowing, ~30 rows rendered); this is a list-virtualisation problem, trivially solved with a hand-rolled fixed-row-height windower (no new dependency; ~40 lines).

## Workers, caching, incremental update
- Layout (treemap / pack / tidy tree) for > 2k nodes goes in a **module Web Worker** (Vite supports `new Worker(new URL(..., import.meta.url), {type:'module'})`, no dependency). Input: child weights; output: Float32Array of rects, transferred zero-copy. Existing `treemap.ts` squarified is O(n log n); fine on the main thread for <= 2k per level, which per-level loading guarantees. So the worker is a safety net, not phase 1.
- Layout is computed **per parent, in local coordinates** (child rects relative to parent). Child layouts never invalidate siblings, which is what makes lazy per-level loading and incremental updates cheap. Absolute positions come from a transform stack at draw time.
- Incremental: the server already knows git HEAD; push changes via the existing polling or SSE (if present) as "node ids changed" deltas, never a full refetch. Stable ids = path + symbol name (not index), so layouts and expanded state survive refresh.
- Memory: store nodes in a Map by id + typed arrays for geometry; evict children subtrees not visible and not within 2 levels of the focus after ~60 s (LRU, cap 5k resident nodes).
- Thumbnails (332 png, jpg, fbx previews): lazy via IntersectionObserver / on reaching the 160 px tier, served as downscaled 256 px webp/png by the Go server with disk cache. Go stdlib has image/png and image/jpeg decoders but no webp encoder; use PNG/JPEG thumbnails. FBX/audio have no stdlib preview: icon + metadata only. Never load full textures into a canvas.

## Renderer verdict
Numbers, not taste: with per-level loading and LOD, the *visible* working set is ~500-1,500 elements regardless of repo size. That fits both.

- **Plain React + DOM/SVG (CSS transforms on a single transformed container)**: fine to ~1,500 live elements, great text rendering, free a11y and keyboard nav (a hard CLAUDE.md requirement), no dependency. Degrades at > 3k elements with labels, and per-frame React reconciliation during zoom is the killer. Mitigation: zoom/pan mutates one CSS `transform` via ref (no React state per frame); React only re-renders on LOD tier changes.
- **Canvas 2D (hand-written, no deps)**: handles 20k rects trivially with culling, and 100k with the LOD rule. Costs: no free a11y (needs a parallel visually hidden DOM outline for focus/screen readers), hit testing via the quadtree, own text.
- **pixi.js (new dependency, ~450 KB min, ~120 KB gzip w/ tree-shaking, WebGL)**: the only option that scales to 100k *visible* instances smoothly, but we have shown we never need that, since the semantic zoom hides detail by design. It adds a dependency (needs explicit approval), WebGL context loss handling, text via bitmap fonts or SDF (blurry/costly for dynamic labels), the a11y duplicate tree anyway, and jsdom/vitest cannot test it. It buys nothing at <= 20k.

**Survives the largest repo: hybrid of DOM for the focused level (text, links, a11y, ~<= 1.5k elements) + a hand-rolled Canvas 2D layer for context/overview (everything dimmer than the "box only" tier), culled by quadtree.** If forced to pick one: Canvas 2D with a hidden DOM accessibility outline. Pure DOM survives all current repos only if the LOD/culling discipline above is enforced, so build the data layer (per-level API, local-coordinate layout, quadtree, stable ids) first; the renderer is then swappable, and pixi is only justified if a repo exceeds ~100k nodes, which none here does.

## Risks
1. Semantic zoom with continuous scaling creates flicker/pop-in at LOD thresholds and fetch latency mid-gesture; need hysteresis (switch tiers at +/-15%) and placeholders from `childCount`/weights so layout never waits on the network.
2. Health-score and file-size rules (<100 lines per file) tempt a monolithic renderer split poorly; performance-critical loops (draw, hit test) must stay together and allocation-free, which conflicts with "small files / options objects". Hot-path positional args exception applies; document it.
3. Git-less or huge untracked dirs (Unity Library, node_modules, noboard) blow the budget; always source from git ls-files or a strict ignore list.

## Expect another expert to get wrong
Someone will argue pixi.js "because games and 60 fps". The binding cost is text, a11y and per-level data, not sprite count; WebGL wins nothing here and costs a dependency plus testability.
