# 04 React Frontend Architect: renderer, state, layout

## Position
Plain React, no pixi. Build the zoom surface as **DOM nodes positioned with CSS transforms, with level-of-detail (LOD) culling**, not SVG, Canvas2D or WebGL. Revisit a canvas overview only if measured frame times demand it.

## What the repo does today (evidence)
- HealthPage treemap is inline SVG: `TreemapMap` renders one `<g role=button tabIndex=0>` per file, with `<title>`, clipPath and hatch patterns. It is fixed `viewBox`, no pan or zoom, `src/lib/treemap.ts` squarified (102 lines, pure, tested). ChurnBubbles is the same SVG style.
- Dependencies are only react, react-dom, react-query, react-router. A new dep needs explicit approval, so pixi (~450 KB min, plus its own a11y shim) is a hard sell for a tool embedded in a Go binary.
- No `useSearchParams` anywhere yet. Routes are `p/:project/<page>`; a new route `p/:project/zoom` fits.

## Renderer comparison (for this app)
| | Strengths | Fatal-ish weakness here |
|---|---|---|
| DOM + CSS transform | native a11y (buttons, tab order, focus, screen reader), text crisp at any scale, CSS modules and tokens just work, easy hover/focus/tooltips, easy detail content (markdown, images, audio `<audio>`, `<img>`, code preview) | node count; keep under ~1.5-2.5k live nodes |
| SVG | same as DOM for a11y; one coordinate system | text and filter cost; non-uniform scale breaks strokes; 5k+ `<g>` is slow (the Health treemap already shows the pattern); no HTML inside without `foreignObject` pain |
| Canvas2D | 50k+ rects fine | no a11y, hand-rolled hit testing, text layout, no thumbnails-in-DOM, you rebuild focus, selection, tooltips |
| WebGL/pixi | 100k+ sprites | everything above plus text rendering (bitmap font), dep, context loss, jsdom cannot test it |

The content is heterogeneous: markdown specs, images (Tripo models, concept art), audio, code. Those are DOM-native. Choosing a canvas means rebuilding all of them at the deepest zoom level, which is the level the user cares about.

## The key trick: semantic zoom is not scale
Do NOT apply `transform: scale(100)` to a giant tree. Text blurs, browsers rasterize huge layers (layer limit ~16k px, GPU memory), and nested scaling fights layout. Instead:
1. Model a **camera** `{x, y, k}` in world units. Layout (treemap/packed rects) is computed once in world coordinates by pure functions.
2. Render only nodes that **intersect the viewport** and whose **screen size** is in an LOD band: screen w or h < ~6 px: draw nothing or merge into the parent as a colour block; 6-40 px: box only; 40-160 px: box and title; > 160 px: box, title, summary; > ~480 px: mount the real detail component (markdown, preview). Expect 200-800 live nodes at any camera.
3. Each visible node is an absolutely positioned `div` with `transform: translate3d(...)` and explicit width/height computed from `world*k` (so no blurry scale). Pass geometry via CSS custom properties (`--x --y --w --h`) set through one `ref` write, since inline `style={{}}` is banned. Use `useLayoutEffect` or a ref callback that sets `el.style.setProperty`; this is the sanctioned route in `web/CLAUDE.md`.
4. The camera lives in a **ref plus a rAF-batched subscriber**, not React state, during wheel/drag (60 fps re-render of 500 nodes costs ~4-8 ms; fine but wasteful). Commit to React state (and URL) on gesture end (debounce 150 ms). Use `useSyncExternalStore` over a tiny camera store so only the viewport layer re-renders.

## Hybrid (canvas overview, DOM detail)
Defensible but defer it. It doubles hit-testing, colour/token handling and a11y. Only justified if a project has > ~20k leaf items at the overview level (lumb Assets could). Cheaper first: **aggregate**. The data layer collapses folders with > N children into one weighted node ("+312 files") that explodes on zoom, so the node count stays bounded independent of project size. This is the same LOD cut as above, just applied to data. If aggregation is not enough, put a single `<canvas>` behind the DOM layer for the "too small to be DOM" colour blocks only (no text, no interaction), as an optimisation behind the same node model. Same data, swappable renderer.

## State: zoom position in the URL
- Source of truth for "where am I" is a **node path**, not pixels: `/p/lumb/zoom?at=assets/characters/tana&v=related`. Use `useSearchParams` (react-router v7, already installed). Stable ids from the server: `kind:path` (e.g. `file:internal/core/x.go`, `ticket:T-691`, `symbol:core.Run`).
- Camera pixels are derived: on `at` change, animate the camera to fit that node's rect (400-600 ms, `requestAnimationFrame` easing, respect `prefers-reduced-motion` by jumping). Browser back/forward then retraces the zoom, which is the "one page" feel. Use `replace` during wheel-drift, `push` on explicit focus (click, breadcrumb, related-item).
- Free pan/zoom between nodes is not stored; the nearest node containing the viewport centre is written back to `at` after settle.
- Breadcrumb = path ancestors, reusing `Crumbs`. Related-panel selection `rel=` is optional URL state.

## Data flow (react-query)
- One endpoint returns the whole skeleton: `GET /api/projects/:p/zoom` giving a flat array of `{id, parent, kind, label, weight, tone?, meta}` plus `edges: {from, to, type}` for relations. Skeleton is small (50 B/node; 20k nodes about 1 MB gzip-able, fine on loopback). Key `['zoom', project]`, staleTime generous, invalidate from the existing `useProjectEvents` SSE hook.
- **Details are lazy**: `useQuery(['zoom-node', project, id], enabled: screenSize > DETAIL_PX)`. Markdown, code, image URLs load only when a node is big on screen. Use `placeholderData` from the skeleton so there is no spinner.
- Layout runs in a `useMemo` over the skeleton (pure fn, unit-tested like `treemap.ts`); for > 5k nodes move to a worker (no dep needed, `new Worker(new URL(...))` works in Vite 8).
- Related items: edges index built once (`Map<id, Edge[]>`); the related panel is a plain list, DOM, outside the transform layer, so it is always accessible. Click sets `at`.
- Errors: `InlineAlert` as the repo requires.

## Folder layout (obeys web/CLAUDE.md, each file < 100 lines)
```
pages/ZoomPage/ZoomPage.tsx            (route, reads params, composes)
pages/ZoomPage/ZoomPage.hooks.ts       (useZoomTarget: URL <-> node id)
pages/ZoomPage/components/ZoomViewport/   (pointer, wheel, keyboard; owns camera store)
  ZoomViewport.tsx / .hooks.ts / .helpers.ts / .constants.ts (LOD thresholds, min/max k)
pages/ZoomPage/components/ZoomNode/       (one visible node, LOD switch)
pages/ZoomPage/components/ZoomDetail/     (lazy detail by kind)
pages/ZoomPage/components/RelatedPanel/
pages/ZoomPage/components/ZoomCrumbs/
lib/zoomLayout.ts (+ .test.ts)            (reuses squarify from lib/treemap.ts)
lib/camera.ts (+ test)                    (fit, lerp, visible-rect cull, LOD band)
api/hooks.ts                              (useZoomSkeleton, useZoomNode)
```
Per-kind detail renderers (`DetailTicket`, `DetailMarkdown`, `DetailImage`, `DetailAudio`, `DetailCode`) are a registry keyed by `kind`: this is the "any project" extension point, all in the frontend.

## Keyboard and a11y
Nodes are `button`s in DOM order = tree order, so Tab walks siblings. Arrow keys: Right/Left siblings, Enter/`+` zoom in, Backspace/`-` zoom out (parent), `/` focus related panel. Wheel zoom has a visible +/- control pair. Only visible nodes are mounted, so screen readers see the current level only: that is correct semantic zoom, and `aria-live` announces the new breadcrumb.

## Risks
1. **Node-count blowup** at overview on big repos (lumb Assets, HiveWeb node_modules-free but still 10k+ files). Mitigation: server and client aggregation with a hard cap (about 600 mounted nodes), enforced by a unit test over fixtures.
2. **Health-guard and file-size rule vs. gesture code**: camera/gesture logic sprawls. Split strictly into `camera.ts` pure functions plus one hook; test pure parts in Vitest (jsdom has no layout, so test geometry only, never pixels).

## Likely mistake by another expert
Recommending pixi/WebGL "for performance" without counting live nodes: LOD culling gives 300-800 nodes, which DOM handles at 60 fps. The cost they will ignore is losing text, a11y, markdown/audio/image detail, jsdom tests and a new dependency. Also expect someone to propose CSS `scale()` of one giant layer as the zoom mechanism; it blurs and hits layer limits.
