# Debate C: Renderer and Performance

Panel: PIXI (steelman advocate, no expert chose it), E03 (pixi engineer, anti-pixi), E04 (React), E05 (perf, hybrid), E11 (a11y), E13 (dataviz), E15 (QA). Chair: neutral.

## Transcript

**PIXI (opening).** The user asked about pixi for a reason: this is a zoomable map of "everything", and every infinite-canvas tool (Figma, Miro, Google Maps) is GPU-drawn. DOM has a cliff and you will hit it. E05 measured ~20k realistic nodes, design ceiling 100k. DOM dies at 3k labelled elements. Pixi v8 batches ~100k quads, has `cullable`/`Culler`, a tree-shakeable core (~120-150 KB gzip), and GPU texture atlases for the 332 png / concept-art thumbnails. Continuous pan/zoom with edges is its home turf. Pay once, never re-platform. If the author later says "show all 11k lumb functions as a heat map", DOM has no answer.

**E05.** Your numbers are the 20k in the data model. I budgeted 500-1,500 materialised elements, because semantic zoom hides detail by design. Visible working set is independent of repo size. You are buying 100k-sprite capacity for a page that draws 1k.

**PIXI.** Budgets are promises; LOD is code that must be written and kept correct. When it is late or wrong, DOM drops frames and pixi shrugs. Pixi is the safety margin.

**E04.** A safety margin that costs a reconciler or a hand-bridge, a second theme pipeline (hex numbers vs CSS tokens), and zero markdown/audio/img/code detail at the deepest level, which is the level the user cares about. You would rebuild every detail renderer on canvas.

**E03.** Text is the killer. Labels are the page. Pixi `Text` blurs past its baked resolution; re-bake of 2k labels on a zoom step is a visible hitch; `BitmapText`/MSDF needs atlases for Swedish diacritics and novel-notes Unicode, and ignores browser font size and forced-colors.

**PIXI.** Concede text partially: but you can keep text constant screen size, which is the right model anyway (E13). Render labels with BitmapText dynamic fonts, capped at 300 labels. And I will take pixi for the context layer only, DOM for focus.

**E11.** Then you have the dual tree. Any canvas means a shadow DOM for focus, SR, find-in-page, QA selectors. The drift risk is real: what is drawn differs from what is announced. Pixi's AccessibilityManager creates absolute divs with their own tab stops that fight roving tabindex and `role=tree`. Retrofit never happens "later". The repo mandates keyboard nav; this is a requirement, not a preference.

**PIXI.** Drift is solved by one store and two pure projections. E11 said so herself.

**E11.** True, and that doubles the surface to build and test for a layer the SR user never perceives. If the canvas is `aria-hidden` and purely a dimmed context, drift cannot matter: it is decoration backed by the real tree. That is the only acceptable canvas role.

**E15.** Testability: jsdom has no WebGL and no canvas 2D. DOM gets Testing Library: roles, focus order, "click related -> URL -> breadcrumb". Pixi gets a fake recording renderer and the author eyeballing z-order, blur, texture leaks. 90% of the feature must be pure functions (layout, camera, LOD, pick, URL); I insist picking is pure, never pixi's event system. Then the renderer is a thin projection and any choice is testable at the logic level.

**PIXI.** With that discipline my adapter is also thin. The test gap shrinks to "pixels", which DOM also cannot test in jsdom (layout is all zeros).

**E15.** Fair: geometry is tested either way. But DOM still gives aria, focus, tab order and `getByRole`. Pixi gives you nothing.

**E05 (hybrid case).** Steelman for a canvas context layer: at the overview of lumb Assets, thousands of colour blocks below 6 px are "nothing but fill". Hand-written Canvas2D draws 20k rects with a quadtree for ~2 ms, zero deps, no pixi. DOM for the focus level, canvas for the dimmer tiers. That beats both pure options on cost.

**E04.** Cheaper first: aggregate in the data. Collapse folders with >N children to one "+312 files" weighted node that explodes on zoom. Node count is bounded regardless of repo size. If still needed, one `<canvas>` behind the DOM for sub-6px colour blocks.

**E13.** Same conclusion from visuals: below 6 px draw fill only. 300 labels, 1,500 glyphs, picked by area. Cap is the real performance control, not the renderer. And hold text at constant px.

**E05 vs pure DOM steelman.** Pure DOM: one coordinate system, one hit-test (browser), one token system, one a11y tree, one test story. Hybrid: two draw paths, two colour pipelines (canvas cannot read CSS vars without `getComputedStyle` caching and a theme-change listener), two hit-tests during the 6-40 px band where a box is clickable but not a DOM node, and a seam where the layers must pixel-align during animated zoom. That seam is where bugs live and E15 cannot test it. Hybrid also hands the health guard two renderers to score.

**E05.** Concede: build DOM with a hard element cap and aggregation first. The canvas layer is justified only by a measurement.

**Hot loops vs the 100-line / health rules.** E05: draw/pick/cull must be allocation-free and kept together. E04: split into pure `camera.ts`, `zoomLayout.ts`, `lod.ts`, each under 100 lines, hot-path functions take positional args (workspace exception), and typed arrays for geometry. Culling/LOD is a single linear pass; it fits in ~40 lines. A god-renderer file is not needed in DOM because the browser does the drawing. This is a mild point for DOM: its hot loop is "compute a visible list", not "issue draw calls".

**Layout thread.** E05: per-parent local-coordinate layout, per-level loading keeps each call <=2k nodes (squarified is O(n log n), ~1-3 ms), so main thread is fine; worker (`new Worker(new URL(...))`, no dep) is a safety net above 2k per level. E04: worker above 5k. Agreed: main thread, with the worker gated by measurement.

**Camera updates.** All agree: camera `{x,y,k}` in a ref plus a rAF batch; wheel/drag writes CSS custom properties (`--x --y --w --h`) through `el.style.setProperty` (inline `style={{}}` is banned by web/CLAUDE.md); React re-renders only on LOD-tier change via `useSyncExternalStore`. Never `scale()` a giant layer (blur, ~16k px layer limit).

**PIXI (closing).** Conceded on text, a11y, tests, dependency, and that visible N is ~1k. My residual claim: edges and a future heat view. E13: edges are zero by default, 12 on the focused node. E11: heat view can be an aria-hidden canvas.

## RULING (chair)

### 1. Decision
**Plain React DOM with LOD culling and a rAF camera. No pixi.js, no new dependency. No canvas layer in v1.** Pixi loses on every axis this repo is bound by (text, a11y mandate, jsdom tests, dependency rule) and wins on none that LOD does not already cap. The hybrid is deferred, not rejected: it is the named v2 escape hatch because it adds a seam and a second theme path that nothing measured justifies yet. Aggregation ("+N files" nodes) is the first line of defence, canvas second, pixi last.

### 2. Measurable triggers for revisiting
- **Add the canvas context layer** if, on the author's machine in Chrome, with the cap and aggregation enforced: p95 frame time >16.6 ms (below 60 fps) during pan/zoom with >=1,500 mounted elements, OR the overview must mount >2,500 elements to be legible, on lumb or HiveWeb, after two tuning passes.
- **Consider pixi** only if a required view shows >10k individually interactive visible items at once (e.g. all functions as a heat map) AND canvas2D with a quadtree stays above 8 ms scripting at 20k rects, or the whole-graph ceiling exceeds 100k nodes. Needs explicit dependency approval and an aria-hidden-only role.
- **Move layout to a worker** if any single-level layout >2,000 nodes exceeds 8 ms measured, or the skeleton exceeds 5k nodes.
- **Re-open DOM virtualisation** if mounted nodes exceed 1,500 in a fixture test (CI failure, not a perf test).

### 3. Render interface (renderer behind a narrow seam)
Pure in, projection out; no logic in the renderer.
```
type Placed = { id; parentId; kind; x; y; w; h; lod; label?; weight }  // world coords
type Camera = { x; y; k }
type ZoomRenderer = (props: { placed: readonly Placed[]; camera: Camera; focusId: string;
  onPick: (id: string) => void }) => ReactNode
```
Pure modules, all unit-tested: `zoomLayout` (reuses `lib/treemap.ts`, per-parent local coords), `camera` (zoomAt, fitRect, hysteresis +/-15%), `lod` (px band to tier), `cull` (quadtree/grid, cap), `pick`, `urlState`. Picking never delegated to a renderer. A future canvas layer implements the same `placed + camera` contract for tiers below "box only" and is `aria-hidden`. Real a11y tree: `role=tree` with roving tabindex, related panel as `<aside>` with real list.

### 4. Perf budget table
| Item | Budget |
|---|---|
| Data-model nodes | 25k typical, 100k hard cap (server collapses to counts) |
| Mounted DOM elements | <=1,500 hard (CI fixture test); target 200-800 |
| Visible labels / glyphs | <=300 / <=1,500, chosen by area |
| LOD bands (screen px) | <6 fill only; 6-40 box; 40-160 +label; >160 children; >480 detail component |
| Frame time | 16.6 ms; scripting <=8 ms during pan/zoom |
| Camera write | one rAF batch, CSS vars via ref, zero React renders per frame |
| Single-level layout | <=2k nodes, <8 ms main thread; worker above |
| Initial payload (levels 0-2) | <=50 KB gzip, <=2k nodes |
| Per-level fetch | <=100 KB, <=300 ms loopback |
| Time to interactive | <500 ms cached, <1.5 s cold |
| JS heap at 20k nodes | <150 MB; LRU cap 5k resident |
| Related-items list | windowed, ~30 rows rendered, hand-rolled |
| Thumbnails | <=12 concurrent, 256 px PNG/JPEG, only at >=120x48 tier |
| New JS dependencies | 0 (pixi would be ~120-150 KB gzip) |
| Test gate | pure-module tests in Vitest; element-cap and visited-node-count assertions, not wall-clock |

Dev-only `?debug=1` overlay (mounted count, frame ms) supplies the numbers the triggers need.
