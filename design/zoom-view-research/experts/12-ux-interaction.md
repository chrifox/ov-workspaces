# Expert 12: UX / Interaction Design

## Core position
Semantic zoom must be a **discrete ladder of levels with animated transitions**, not a free continuous scale. Continuous zoom is a trap: users lose "where am I", detail thresholds flicker, and a11y/keyboard is impossible. Model = a **focus path** (list of node ids from root) plus a level derived from path depth. Wheel/pinch/click are all just ways to push or pop the path.

## Interaction model
- **State = URL.** Route `/p/:project/zoom/*path` (e.g. `/p/lumb/zoom/assets/characters/player`). Splat path of slugs; optional `?rel=1` (related open), `?q=`. Each descend = `navigate()` push; ascend = push too, so Back/Forward retraces the journey. Wheel bursts must be debounced into ONE history entry (commit on 250 ms idle), else Back becomes useless. Deep links resolve by walking the path; an unknown segment falls back to the deepest valid ancestor with an InlineAlert "X no longer exists, showing Y".
- **Descend:** click/Enter/double-tap on a node; wheel-in over a node (threshold: accumulated deltaY > 120 px, one level per gesture, 300 ms lockout so a trackpad inertia tail cannot skip three levels); pinch-out with scale > 1.25.
- **Ascend:** Esc, Backspace, wheel-out, pinch-in, click a crumb, click the backdrop/parent ghost. Esc ascends one level (matches Drawer's escape stack: Drawer/search close first, then zoom ascends).
- **Drag = pan only inside a level that overflows** (e.g. 400 siblings laid out as a grid). Never use drag to change level. Plain wheel zooming the page steals scrolling; so: wheel zooms only with Ctrl/Cmd held OR when the pointer is over the canvas and the page is in "zoom mode" (default on for this page, since it is full-viewport with no page scroll). Provide a visible `+ / -` button pair for mouse users and tests.
- **Animation:** 200-280 ms FLIP-style: clicked node's rect scales to fill the viewport while children fade in at their final positions; reversed for ascend. Honour `prefers-reduced-motion` (instant swap, crossfade 0). Pure CSS transform on a wrapper works for <~500 DOM nodes; do not let animation requirements force pixi.

## Where am I
1. **Breadcrumbs** (extend existing `Crumbs`, which is `/`-separated, `aria-current="page"` last; keep look, add per-crumb level glyph). Clickable ancestors = ascend N levels. Truncate middle crumbs with "..." past 5 deep.
2. **Level badge** left of crumbs: "L2 of 5 - Characters". Level NAMES come from the project type adapter (game: Project / Domain / Collection / Asset / Detail; code: Repo / Package / File / Symbol / Body). Never show raw numbers alone.
3. **Minimap/overview** (bottom-left, 140x90): the root as a treemap (reuse `web/src/lib/treemap.ts`) with a rectangle for the current viewport. Click a spot to jump. Collapsible; hidden below 900 px width. This is the single best orientation device and cheap, since it is the level-1 layout rendered tiny.
4. Dim, still-visible **parent ghost** at the edges: ascending is spatially obvious.
5. Document title updates (AppShell already does `titleFor(pathname)`); AppShell refocuses `<main>` on path change - for the zoom page this must be suppressed or it steals focus from the canvas on every descend. Flag: needs a `data-keep-focus` opt-out.

## Related-items panel
Use the existing `Drawer` (position right, Esc-stack aware, focus management) - do NOT invent a new panel. Behaviour:
- Default **open on desktop >= 1100 px, closed below** (then a "Related (7)" button opens it as drawer). Count badge always visible on the toolbar.
- Content grouped by relation kind (tickets, specs, used-by, uses, same-folder siblings, decisions), each row = glyph + name + level badge + path hint. Max 8 per group then "show 40 more".
- **Click = navigate there** (push history, animate via common ancestor: ascend to LCA then descend, so the user sees the route). Ctrl/Cmd-click opens in new tab (it is a real `<a href>`). Hover a row = highlight node on canvas if visible.
- Related to the *focused* node, never the hovered one; hover only previews.
- Placement conflict: right drawer overlaps the minimap? Minimap lives bottom-left, drawer right. Fine.

## Search / jump-to
`/` or Ctrl+K opens a command-palette dialog (reuse ConfirmDialog's modal pattern; role="dialog", combobox/listbox ARIA). Client-side fuzzy over a flat index of node names+paths (a few 10k entries is fine, subsequence match, no new dep). Enter = navigate to node's path; result row shows breadcrumb path. The index is also the data for related-items, so build once.

## Empty, loading, error, first-run
- **Loading:** show level 1 skeleton as a treemap of grey blocks (matches final layout, no spinner-jump). Use existing `Spinner`/`Loaded` only for the secondary per-level fetch. Children load lazily on descend: show parent blocks immediately with the shimmer, never block the animation on data.
- **Empty level:** a leaf with no children shows the detail view, not an empty canvas. A project with no data (novel-notes with 3 files) must still render a sensible level 1: fall back to a list layout when node count < 6 (treemap of 2 blocks looks broken).
- **Error:** InlineAlert (per web/CLAUDE.md), retain last good level on screen.
- **First run:** one dismissible inline strip, "Scroll or click to zoom in, Esc to zoom out, / to search" stored in localStorage; plus a pulsing affordance on the largest node. No modal tour. (Per memory: no added friction - nothing blocking.)

## Wireframes (viewport ~1280x800)

**Level 1 - Project**
```
[Projects Agent Workspace]                         [account]
L1/5 Project  lumb                          [-][+] [/ Search]
+----------------------------------------------+ Related (12)
| Assets (38k)        | Code (C#)              | -----------
|                     |                        | Tickets 4
|                     +------------+-----------+ Specs 3
|---------------------| Design docs| Audio     | Milestones 2
| Tickets  | QA       | Models     | Concept   |
+----------------------------------------------+
[mini: treemap + viewport box]   hint: scroll to zoom
```
**Level 3 - Collection (lumb / Assets / Characters)**
```
L3/5 Collection   lumb / Assets / Characters         [-][+] [/]
 (parent ghost dimmed at edges)                  Related (9)
 +--------+ +--------+ +--------+ +--------+     Tickets 5
 | Player | | Tana   | | Scruff | | Guard  |     T-612 Tripo swap
 | 4 sub  | | 3 sub  | | 2 sub  | | 1 sub  |     Uses
 +--------+ +--------+ +--------+ +--------+       Clothing build
 (cards show kind glyph, size, health dot)         Used by
[mini with box]                                     Scene Ch1
```
**Level 5 - Detail (a file/symbol/model/clip)**
```
L5/5 Detail   ... / Characters / Player / player.fbx   [-][+] [/]
 +--------------------------------------+        Related (14)
 | preview (image / waveform / code     |        Tickets ...
 |  excerpt / markdown / 3D thumbnail)  |        Same folder ...
 | metadata: size, modified, health,    |        Referenced by ...
 |  churn, owner ticket                 |
 +--------------------------------------+
 [Open in editor] [Open ticket]   (no deeper level; wheel-in = nudge)
```

## Risks
1. **Gesture conflicts**: wheel capture breaks page scroll, trackpad inertia skips levels, pinch triggers browser zoom (need `touch-action: none` + `preventDefault` on non-passive wheel listener; Ctrl+wheel is browser zoom on desktop unless intercepted).
2. **History spam / unstable deep links** if node ids are path-derived and files get renamed; use stable slugs and graceful fallback to nearest ancestor.

## Likely wrong elsewhere
The renderer experts will assume continuous camera zoom (pixi world scale) is the natural model. It makes level-of-detail, accessibility, URLs and testing harder; a discrete level ladder rendering real DOM (or a canvas fed by it) wins for a local tool of <5k visible nodes.
