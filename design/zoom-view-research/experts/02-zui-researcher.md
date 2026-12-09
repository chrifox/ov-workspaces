# Expert 02: ZUI / Semantic Zoom

## 1. What semantic zoom is (and is not)

Geometric zoom scales the same pixels (Figma at 400%). Semantic zoom (Pad++, Bederson/Hollan 1994; Jazz; Piccolo) changes the *representation* with scale: a file is a dot, then a labelled box, then a function list, then source. Pad++'s core insight: each object has a visibility-by-scale rule, and the *layout is spatial and stable*, so zooming is movement through a fixed world, not a page swap.

Honest finding from the literature (Pad++ studies, Hornbæk/Frokjaer 2002 on overview+detail vs zoom, Cockburn's 2008 survey): ZUIs rarely beat overview+detail or plain navigation on task time. They win on *spatial memory* and *continuity of context*, and lose on *efficiency and orientation* when the world is large and unstructured. Prezi, Pad++, Jazz and Microsoft Pivot-style ZUIs mostly died as general UIs. Maps, Figma, Miro and Google Earth survived because the world has intrinsic geography or user-authored spatial layout. **Our world (a code/asset hierarchy) has no intrinsic geography, so the layout algorithm is the product.**

## 2. Recommendation: it is a tree-with-LOD, not a free canvas

Data shape: a single `ZoomNode` tree: `{id, kind, label, weight, children, related: id[], rect}` where `rect` is a precomputed layout in world coordinates (nested treemap/pack, which `web/src/lib/treemap.ts` already provides). Hierarchy depth maps to zoom level. Each node has a *detail threshold*: when its on-screen width exceeds ~160 px it expands children; below ~24 px it renders as a flat tile with no label. This is the "map LOD" model (Google Maps tiles, Mapbox zoom-dependent layers).

Key design rules:
- **Zoom is driven by a focus node, not a free scale.** State = `focusId` plus an animated camera. Scroll/pinch is secondary. Expose "zoom to node" (click child, double-click, `Enter`) and "zoom out one level" (`Esc`/`Backspace`). Free-form zoom is where users get lost.
- **Camera animation: van Wijk & Nuij smooth zoom-and-pan** (optimal path, ~400-700 ms, ease in-out). Linear interpolation of the viewport feels wrong; the van Wijk path keeps perceived speed constant. About 30 lines of math, no dependency. Respect `prefers-reduced-motion` (jump cut or 120 ms crossfade).
- **LOD transitions: crossfade, never pop.** Cross-fade child content in over the 0.7 to 1.0x range of the threshold (opacity tied to scale, not time), so the swap is continuous with the gesture. Jarring swaps are the number one reported ZUI failure.
- **Text legibility**: label is *screen-space constant size* (clamped 11 to 16 px) and placed at the top-left of its tile; it hides if the tile is < ~60 px wide. Never let labels scale geometrically (unreadable at both ends). Keep the parent label visible as a sticky header while inside it (breadcrumb-in-world).
- **Always-visible orientation**: breadcrumb path (clickable, doubles as zoom-out), plus a minimap/overview rectangle. Without these, people get lost; this is the single best-documented failure mode. A URL must encode `focus=<id>` so back/forward and deep links work (react-router search param, fits the existing `/p/:project/...` routes).
- **Zoom-to-fit** is the primary nav verb: any click on any item (including from the Related panel) animates the camera to that node's rect with padding. "Home" = fit root.

## 3. The Related panel

A side panel (plain DOM, not canvas, so it is accessible, searchable and keyboard-navigable) listing `related` of the focused node grouped by edge type (parent/siblings/depends-on/referenced-by/tickets/specs). Click = `focusId` change = animated flight. Hover = draw a faint highlight/line to the target in the canvas, but do **not** draw all cross-links as lines on the main canvas; edge bundling at scale is a hairball. Related edges are the part that makes this more than a treemap, so invest in the edge model (imports, ticket-touches-file, spec-describes-module), not in rendering.

## 4. Rendering

Do not pick pixi.js. For under ~5k visible nodes after LOD culling, **plain DOM/SVG with a CSS `transform: translate() scale()` on one container, plus culling by rect-vs-viewport and by threshold,** gives crisp text, free a11y, free focus handling, no new dependency, and fits the repo conventions (CSS modules, no deps). Canvas/WebGL helps only past ~10k simultaneous items, and costs you text quality (bitmap font blur on zoom), a11y, and dependency approval. The trap with a CSS-scaled container is blurry text and huge compositing layers at high scale: avoid it by *re-laying out at the focus* (camera transform, but children are rendered at world coords of the focus subtree only, and everything off-focus is replaced by a flat tile). Culling is the real performance work, not the renderer.

LOD cull rule: render a node's children only if its screen width > 160 px AND it intersects the viewport (+20% margin). That caps DOM nodes at a few hundred regardless of project size (lumb with thousands of assets: collapse leaves into a "+312 more" tile by size bucket).

## 5. Known failure modes and counters

| Failure | Counter |
|---|---|
| Getting lost | Breadcrumb, minimap, URL focus, Esc = up |
| Illegible text | Screen-constant labels, min tile size gating |
| Jarring LOD swap | Scale-driven crossfade, one threshold per level |
| Desert fog (zoom into empty space) | Clamp camera to the focus rect's bounds; no free pan beyond |
| Heterogeneous projects look wrong under one layout | Per-kind renderers (code tile, audio waveform tile, image thumb) behind one `renderTile(node, scale)` contract |
| Unstable layout between refreshes | Sort children deterministically (kind, then name), key rects by path |
| Scroll hijack | Wheel zooms only with Ctrl/Cmd or when canvas is focused; default scroll goes to the page |

## 6. Mapping "any project"

Levels are generic: workspace -> project -> area (code/assets/docs/mgmt) -> folder/assembly -> file -> symbol -> body/preview. Non-code repos (novel-notes) use folder -> file -> headings. Leaf level opens a real preview (markdown, code, image, audio) as ordinary DOM, which is where "lowest detail" lives; do not try to render source inside a canvas.

## 7. Verdict on scope

Ship v1 as: treemap layout + focus-node camera + crossfade LOD + breadcrumb + Related panel, over the existing codemap and ticket data. Defer free pan/zoom, minimap, and pixi. The risk is building an impressive demo that is slower to use than the existing pages.
