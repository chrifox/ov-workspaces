# Debate B: The Zoom Model

Panel: E02 ZUI researcher, E04 React architect, E06 Layout, E12 UX interaction, E11 Accessibility, E01 Info architect (thresholds), E05/E13 as witnesses. Chair is neutral.

## Dispute 1: continuous zoom vs discrete ladder

**E12:** Continuous scale is a trap. Users lose "where am I", thresholds flicker, keyboard and URL cannot express "k=3.7". State is a focus path; wheel, pinch and click only push or pop it. Descend on accumulated deltaY > 120 px with a 300 ms lockout so inertia cannot skip three levels.

**E02:** The user said "zoom", and the literature says the value of a ZUI is continuity of context. I agree with focus-driven state: free zoom is where people get lost. But the transition must be a camera flight (van Wijk and Nuij path, 400-700 ms), not a swap. A level swap is Prezi-minus-the-point. Scale-driven crossfade across 0.7-1.0x of each threshold, so the swap tracks the gesture.

**E04:** Agree on the focus node as truth, but I want the camera as a real `{x,y,k}` in a ref with a `useSyncExternalStore` store, pixels derived from `at`. Write `at` back only after settle, `replace` during drift, `push` on explicit focus.

**E12 (rebuttal):** "Write back the node nearest the viewport centre after settle" is exactly the history spam and unstable deep link I warned about. If free drift exists, a link is a lie.

**E04:** Then no persisted free drift in v1. The camera is transient between focus rects.

**E02 (rebuttal to E12):** A 250 ms FLIP of one rect is not a zoom, it is a modal. You lose the sense of travelling through a fixed world, and Related-click across domains (symbol to ticket) has no visible route.

**E12:** Concede: the flight should be real geometry. I only insist the resting state is always a focus node fitted to the viewport.

**E11:** Either model passes if discrete state exists and nodes are real DOM buttons with stable keys. Focus must restore on ascend and move to the first or last-remembered child on descend. Animation only on transform and opacity so reduced motion is one media query.

**Chair finding:** Discrete focus is the state and the URL; the camera is an animated presentation between two focus rects. This satisfies "zoom" visually and E12/E11 structurally.

## Dispute 2: layout ordering and fallbacks

**E06:** `treemap.ts` sorts by value descending, so a one-line edit reorders siblings and the whole map jumps. For a page people return to, spatial memory is the product. Sort by total key (kind, name, id), squarify in that order, round weights to 2 significant figures, accept 10-20% worse aspect ratios.

**E13:** Agree, sort by name at the same level, weight only inside the squarify step. Floor every leaf at about 24x16 px of weight so tickets and audio do not vanish.

**E02:** Size-ordered gives better aspect ratios and the biggest thing top-left, which is itself a stable landmark for big things.

**E06 (rebuttal):** Only while sizes stay ordered. Two near-equal siblings swap places on a refetch. Log2-bucket quantising is my fallback if ratios look bad, but stable key first.

**E12:** Fewer than 6 nodes must be a list; two blocks look broken.

**E06:** Mine is under 4 children, or one child over 80%, to list or strip. Ordered content (chapters, beats, milestones) is a reading-order strip, more than 1,500 children is a virtual list with search, and nodes with real coordinates (world map) use them.

**E12:** 4 versus 6 is cosmetic. Take 4 and let the 80% rule catch the rest.

**Chair finding:** Stable key ordering wins for the zoom page; `treemap.ts` gets a recursive, order-preserving entry point and `HealthPage` keeps its size sort.

## Dispute 3: where thresholds come from

**E01:** Never depth. A file is depth 3 in one project and 9 in lumb. Per-kind tiers (project 0, domain 1, dir 2, file/asset/doc/entity 3, symbol/subasset 4, leaf 5), single-child dir chains collapsed, synthetic domain layer.

**E05/E13:** Rendering is by projected pixels with hysteresis: under 6 px nothing, 6-28 fill, 28-56 glyph, 56+ label, 120x48+ detail line, 160+ children drawn. Cap about 300 labels.

**E02:** 160 px expands children, 24 px is a flat tile. Same idea.

**E01 (rebuttal):** Pixels alone say how to draw, not what a "level" is. Breadcrumb "L2 of 5" needs tiers, and the leaf renderer (markdown, image, audio) has to be chosen by kind, not size.

**E13:** Fine, but a tier cannot decide whether a label fits.

**Chair finding:** Both, with distinct jobs. Kind tier decides identity: level name, where the treemap stops and a detail renderer begins, breadcrumb text. Pixel size decides drawing only. Tree depth is never used.

## Dispute 4: wheel, pinch, AppShell focus

**E02:** Wheel zooms only with Ctrl/Cmd or when the canvas is focused.

**E12:** The page is full-viewport with no scroll, so plain wheel over the canvas can zoom one step. Provide `+`/`-` buttons. Pinch arrives as `ctrlKey` wheel on trackpads, so intercept on a non-passive listener or the browser zooms the page. Wheel over a scrollable overflow list scrolls it.

**E11:** Never hijack Ctrl+plus; every wheel action needs a key and a button (WCAG 2.1.1, 2.5.1).

**E02 (rebuttal):** Hijacking plain wheel breaks scrolling the Related drawer and any long preview.

**E12:** Only over the canvas element. Drawer and previews are outside or scrollable and keep native wheel.

**E12 (flag):** AppShell refocuses `<main>` on every path change; that steals focus from the tree on each descend, so it needs a `data-keep-focus` opt-out.

**Chair finding:** E12's rule plus E02's guard: wheel is captured only over the canvas and not over a scrollable descendant.

---

# RULING

**State.** `focusId` (stable node id, `kind:path`) is the single source of truth, held via URL. Camera `{x,y,k}` lives in a ref store and is derived: always the fit of the focus rect, transient during flights. There is no persisted free pan or zoom in v1.

**Transitions.** Descend, ascend or Related-jump runs a camera flight to the target rect (van Wijk path, 350 ms; across a Related jump, ascend to the common ancestor then descend, 500 ms max). LOD fades are scale-driven, not time-driven. Data refresh animates rect to rect in 200 ms and never re-sorts.

**Layout.** Pure `layout(node, rect)`: children sorted by (kind, name, id), squarified in that order, weights rounded to 2 significant figures, floor of 24x16 px. Fallbacks: under 4 children or one child over 80% gives list/strip; ordered kinds give a reading strip; over 1,500 children gives a virtual list with search; nodes carrying coordinates use them. Each view lays out the focus plus 2 levels; smaller cells aggregate into "+N".

**Thresholds.** Kind tier (E01 table) names levels and ends the treemap at the leaf renderer; single-child dirs collapse. Pixels draw: under 6 nothing, 6-28 fill, 28-56 glyph, 56+ label, 160+ expand children, with +/-15% hysteresis and a cap of about 300 labels. Depth is never used.

**URL.** `/p/:project/zoom?at=<encoded id>` plus optional `rel=1`, `color=`. `push` for explicit focus; wheel bursts debounce to one entry after 250 ms idle. Unknown `at` falls back to the nearest valid ancestor with an InlineAlert.

**Gestures.** Wheel over the canvas (not over a scrollable descendant): one level per gesture, 120 px accumulation, 300 ms lockout. Ctrl-wheel and pinch map the same way via a non-passive listener. Drag pans only inside an overflowing list. Visible `+`/`-`/up buttons. AppShell gets `data-keep-focus`.

**Keyboard.** Single roving-tabindex tree: Up/Down, Left/Right siblings and parent, Home/End. Enter or `+` descends; Backspace, `-` or Esc ascends (open Drawer or dialog closes first); `0` goes to root; `/` or Ctrl+K opens search; Alt+R jumps to Related, Esc returns; `?` help. Focus restores to the node you came from on ascend. One polite live region announces after settle.

**Reduced motion.** `prefers-reduced-motion` gives duration 0 or a 100 ms opacity fade, no camera flight, same final state; JS reads `matchMedia` once with a change listener.

**Deferred.** Minimap and parent ghost, free pan/zoom and persisted camera, in-app reduce-motion toggle, spatial layout for maps (until the first map node exists), Web Worker layout, canvas overview layer, thumbnails, pixi.
