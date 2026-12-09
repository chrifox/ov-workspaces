# Expert 11: Accessibility and keyboard interaction

## Position
Accessibility is the strongest argument for plain React/DOM/SVG over pixi.js. The repo rule (all interactive elements keyboard-navigable, ARIA where semantics are insufficient) is cheap to meet in DOM and expensive to meet in WebGL. A canvas is a single opaque node: every item needs a shadow DOM anyway for focus, screen readers, find-in-page, and Playwright/QA selectors (ov already has a QA tool). So with pixi you build the full React tree AND the renderer, and keep them in sync. Choose DOM/SVG first; add canvas only for a leaf layer (e.g. dense minimap or 10k+ glyph heat layer) that is `aria-hidden` and purely decorative, backed by the real tree.

## Semantic model: it is a tree, not a map
The project is a hierarchy (project > area > group > item > detail). Expose it as `role="tree"` / `treeitem` with `aria-level`, `aria-setsize`, `aria-posinset`, `aria-expanded`. Do NOT use treegrid (there are no columns) and do NOT use `role="application"` (it disables SR browse mode). "Zoom level" == "which subtree is expanded and which node is the focus root". Semantic zoom thus equals expand/collapse state, which is exactly what the AT model already understands. Spatial layout (treemap, `lib/treemap.ts`) is a visual projection of the same tree and must never be the only path.

Large trees: virtualise visually but keep ARIA honest. Set `aria-setsize`/`aria-posinset` on rendered nodes only; render at most ~200 treeitems at once, collapsing deeper levels into one summary treeitem ("412 functions, expand"). Do not render 50k hidden DOM nodes; `content-visibility: auto` is fine for off-screen siblings but is not a substitute for a render cap.

## Keyboard bindings (follow WAI-ARIA APG tree pattern, plus zoom)
- Roving tabindex: one `tabindex=0` item, the rest `-1`. Prefer roving over `aria-activedescendant` (better SR and scroll-into-view behaviour in DOM). The whole tree is ONE tab stop; Tab leaves to the related panel.
- Up/Down: prev/next visible node. Home/End: first/last. Type-ahead: first-letter jump.
- Right: expand, or move to first child if open. Left: collapse, or move to parent.
- Enter or `+`: descend (zoom into node, making it the focus root). Backspace or `-` or Escape: ascend one level. `0`: reset to project root.
- Arrow keys do NOT pan. Panning is a side effect of focus: focused node scrolls/fits into view (`scrollIntoView({block:"nearest", inline:"nearest"})`, `focus({preventScroll:true})` when animating yourself). Provide explicit pan only if there is a free-pan canvas: Shift+Arrows. Never hijack Ctrl+wheel/Ctrl+plus (browser zoom) unless the pointer is over the surface; mouse wheel zoom must also have the button/key equivalent (WCAG 2.5.1 and 2.1.1).
- Visible controls: zoom in, zoom out, "up one level", breadcrumb (`nav` with `aria-label="Zoom path"`, `aria-current="location"` on the last crumb). The breadcrumb doubles as the ascend UI and the SR orientation.
- `?` opens a keybinding help dialog (native `<dialog>`, which gives focus trap and Esc for free).
- Focus-visible ring on every node, >=3:1 contrast (WCAG 2.4.11/1.4.11).

## Focus management on zoom
The sharpest failure mode: the focused node is unmounted or reparented when the level changes, focus falls to body, SR users lose position. Rules:
1. Node identity is a stable key (path id), never array index. Same element persists across zoom where possible.
2. Descend: move focus to first child (or last-focused child, remembered per node in a `Map<id,id>`). Ascend: restore focus to the node you came from. This is the muscle-memory contract.
3. If the focused node must unmount, focus the nearest surviving ancestor in the same task via `useLayoutEffect`/ref callback, never `setTimeout`.
4. Zoom is NOT a route change, but do push history state (`/p/:project/zoom?at=<path>`) so Back ascends and links are shareable. Do not move focus on popstate except to the restored node.

## Announcements
One visually-hidden `aria-live="polite"` `aria-atomic` region (`role="status"`), owned by the page, updated once per settled zoom (debounced ~250ms, not per animation frame): "Level 3 of 5: lib/treemap.ts, 6 functions. Related: 4." Never put `aria-live` on the tree itself. Use `aria-label`/`aria-description` for per-node detail ("Go package, 14 files, health 82"). Colour (health heat) must carry a text value too (WCAG 1.4.1); add a hidden text span or `aria-description`.

## Reduced motion
Semantic zoom normally animates scale+fade. Gate every transition behind `@media (prefers-reduced-motion: reduce)` in the CSS modules: instant swap or a <=100ms opacity fade, no scaling/parallax/crossfade of levels. If JS drives animation (d3-zoom style interpolation or pixi ticker), read `matchMedia("(prefers-reduced-motion: reduce)")` once with a change listener and set duration 0. Cheapest in DOM: animate only `transform`/`opacity` via CSS transitions, then reduced-motion is one media query. In pixi it is a custom branch in every tween. Also provide an in-app "reduce motion" toggle (OS setting is often unset on Windows).

## Related-items panel (SR story)
Second UI element = `<aside aria-label="Related items">` after the tree in DOM order, with a `<ul>` of real `<a>`/`<button>` items grouped by relation under `<h3>`s ("Tickets (3)", "Imports (7)", "Specs (1)"). Each item reads "Ticket T-691, QA plan, zooms to it". Activating one runs the same descend/jump as the tree, then focus goes to the target treeitem and the live region announces the new location. Provide a shortcut to jump into the panel (e.g. `Alt+R` or F6-style landmark) and Esc returns to the tree. Keep it a plain list; no nested widgets; cap at ~50 with "show all". It is a landmark, so SR users can reach it without tabbing through the tree.

## Renderer cost matrix
| Choice | A11y cost |
|---|---|
| React DOM + CSS transforms | Cheap. Native focus, find-in-page, SR, Playwright selectors, forced-colors mode, text zoom. |
| SVG | Cheap-moderate. `role`/`tabindex` on `g` is flaky in some SR; text reflow poor. OK if tree is separate DOM. |
| Canvas 2D | Painful. Shadow DOM mandatory; `drawFocusIfNeeded` is spotty. |
| pixi.js WebGL | Worst. Shadow DOM mandatory, plus pixi's `AccessibilityManager` (div overlay, own tab stops) which is mid-quality, absolute-positioned divs that fight roving tabindex and tree roles. Also a new dependency (forbidden without approval). Text rendering ignores browser font size and forced-colors. |

## Risks
1. Dual-tree drift in any canvas design: visual state and ARIA state diverge (what is drawn is not what is announced). Fix: single state store, both views are pure projections.
2. Focus loss and announcement spam during animated zoom; wheel/trackpad zoom firing continuous events.

## What another expert will get wrong
The renderer/performance expert will say "pixi for 60fps, add accessibility later via AccessibilityManager". It is never "later"; retrofitting a tree role model onto a canvas costs more than the rendering saved. Real perf win is rendering fewer nodes (LOD cap), which also helps AT.
