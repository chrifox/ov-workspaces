# Expert 13: Visual / data-viz design for the Zoom page

## What exists (stay consistent)
- tokens.css: neutral surfaces (--bg/--panel/--line), one accent (--accent purple), 4-step health ramp (--health-good/mid/low/bad, NOT redefined in dark mode, ink --health-ink), status dots (--dot-*), and 6 categorical --chart-1..6.
- Treemap cells (TreemapCell.module.css): SVG, fill by health tone class, `--panel` 1px stroke as gutter, hatch pattern overlay on low/bad (redundant non-colour channel, good), label only when rect >= HEALTH_LABEL_MIN_WIDTH/HEIGHT, clipPath on text, white text only on `bad`, focus ring = `--text` 2px stroke. Reuse all of this. The zoom page should look like the HealthPage treemap grew a zoom lens.
- Gap: `.cell.bad text { fill: #ffffff }` is a literal. Zoom page should not copy it; add `--health-bad-ink`.

## Position 1: colour encodes KIND by default; health is an opt-in overlay
Obvious answer is "colour by health" because the ramp exists. Wrong for a map of *everything*: most nodes (concept art, audio, tickets, markdown) have no health score, so a health map is mostly grey, and a map where red means "bad" cannot also carry kind. Two channels, never mixed:
- Fill = kind FAMILY (max 6, reuse --chart-1..6): code, docs/notes, media (image/model/audio), world/map, management (tickets/specs/milestones), other. Fill is desaturated (mix 25% toward --panel via `color-mix(in oklab, var(--chart-n) 30%, var(--panel))`) so the node is a tint, not a flood; the glyph and stroke carry the full chart colour. This keeps text contrast AA in both themes without per-theme overrides.
- Health = stroke/badge, not fill: a 3px left bar or corner dot using --health-* on nodes that have a score; hatch kept for low/bad. A toolbar toggle "Colour: Kind | Health | Churn | Age" swaps fill to the existing ramp (fully reusing TreemapCell tones). Default Kind. Persist toggle in the URL (`?color=`).
- Don't invent more than 6 kind colours. Fine-grained kind (png vs fbx vs wav) is expressed by glyph, not hue.

## Position 2: size encoding
- Area = a single honest weight: lines for code, bytes capped (log-scaled) for binaries, child-count for folders (leaf weight sum). Binary assets by raw bytes will flatten everything else (a 200MB FBX swallows a repo); use `sqrt` or log1p and clamp max/median to ~20x. State the encoding in a legend line ("area = lines / log bytes").
- Minimum visible area: floor every leaf at ~24x16 CSS px worth of weight, then renormalise; otherwise 5k-file repos produce sub-pixel cells. Aggregate beyond that into a "+N small" cell (hatch-free, dashed stroke) that is itself zoomable.
- Squarified treemap (lib/treemap.ts) for the containment levels; it is stable-ish for hierarchies. Sort children by a stable key (name) at the same level so layout does not jump on refetch; weight-sort only within the squarify step.

## Position 3: label legibility thresholds (semantic zoom is label management)
Key on rendered CSS px, not data coordinates:
- < 6px wide or high: draw nothing but fill (no stroke, drop gutter, else borders become the whole picture).
- 6-28px: fill + stroke only, tooltip on hover.
- 28-56px wide, >= 18 high: glyph only (14px).
- >= 56w, >= 20h: glyph + truncated label (11-12px, ellipsis via shortLabel, clipPath).
- >= 120w, >= 48h: label + secondary line (kind · size or score) and thumbnail if media.
- Group (folder) cells: title strip 16px tall pinned top-left, shown when group is >= 80x40; otherwise label centred-overlay only on hover. Never place parent and child labels at the same y.
- Min font 11px, max 15px (existing). Do NOT scale font with zoom; scale cell, hold text at constant screen px (counter-scale or render text in an HTML/SVG overlay layer). Fade labels with 120ms opacity as they cross a threshold to prevent popping; hysteresis +-8px so a wheel jitter doesn't flicker.
- Level of detail budget: cap on-screen drawn labels at ~300 and glyphs ~1500, pick by area descending. This is the real performance control, more than the renderer.

## Position 4: glyph system
One inline SVG sprite (`<symbol>` set in a single TSX file, 20x20 grid, 1.5px stroke, `currentColor`) - no icon library (new dependency). ~18 glyphs: folder, file-code, function, type/class, package, doc, ticket, spec, milestone, decision, run, image, model3d, audio, map, character, scene, config. Shape redundancy matters more than hue: distinct silhouettes (circle/square/triangle outline variants) so kind survives greyscale and CVD. Same glyph at every zoom so the eye can track a node while zooming. Glyph colour = --chart-n solid; fill tint is the desaturated version.

## Position 5: thumbnails
- Only for image, model-preview, map nodes, and only at the >= 120x48 tier AND when the cell is within the viewport (IntersectionObserver or the viewport cull). Render as SVG `<image>` with `preserveAspectRatio="xMidYMid slice"` clipped to the cell, under a 40% --panel scrim so label stays legible.
- Server must supply them: `GET /api/p/:project/thumb?path=&w=256` generated lazily, cached on disk in the workspace, 256px WebP/PNG (Go stdlib has image/png, jpeg, gif; NO webp encoder, so emit PNG/JPEG). Models (.fbx/.glb) have no stdlib render path: use a pre-rendered preview file that the Tripo/Blender pipeline already produced if present, else a glyph. Do not promise model thumbnails generically. Audio: waveform from a precomputed 64-bar peaks array rendered as SVG path, no image needed.
- Load at most ~12 concurrently, lowest-priority when zooming fast (debounce 150ms after zoom settles). Show the glyph until loaded; no layout shift since the cell size is fixed.

## Position 6: edges without a hairball
The brief's "related items" panel is the answer, so the canvas should draw almost NO edges.
- Default: zero edges. Relationship = the second panel (list). On hover/focus/select of a node, draw only that node's edges (cap 12, strongest first), as quadratic curves with 1.5px stroke in --accent, 0.7 opacity, to neighbours' cell centres; neighbours get a 2px --accent outline, all other cells dim to 35%. This "focus+context highlight" is cheap and never hairballs.
- If aggregate edges are wanted (architecture view of packages): edge-bundle at the group level only (group-to-group, width = log(count), max ~40 edges), never leaf-to-leaf. Show a number badge instead of lines when count > 3 between the same pair.
- Directed edges: arrowhead only on the selected node's edges; undirected rendering elsewhere.
- Edge kinds (imports, ticket->file, spec->ticket, asset->scene) differ by dash pattern (solid, dashed, dotted) not colour; legend in the related panel.

## Position 7: theming and colour-blind safety
- Add tokens in tokens.css, light+dark: `--kind-code..--kind-mgmt` aliases onto --chart-1..6, `--node-tint-mix`, `--health-bad-ink`, `--edge`, `--dim`. No literals in the module CSS (workspace rule). Charts' --chart-* are mid-lightness and work on both --bg values; the existing health ramp stays unchanged in dark.
- Run the existing 6 categorical colours through a CVD simulation: --chart-3 (green #16a34a) vs --chart-4 (amber) and --chart-1 vs --chart-2 (purple/blue) are the weak pairs under deuteranopia/protanopia. Mitigation is the glyph silhouette plus a per-family stroke dash on the cell border for the two weakest pairs. Health uses hatch for low/bad already; extend with a dotted fill pattern for `mid` so 4 tones are 3 pattern states (none/dot/hatch/dense-hatch), still readable in greyscale.
- Contrast: label text on tinted fill >= 4.5:1; check with `--text` over the 30% mix both themes. Focus ring stays `--text` 2px, never colour-only. `prefers-reduced-motion`: zoom transitions become instant crossfades. `forced-colors`: fall back to CanvasText strokes and glyphs.
- No red/green pairing for anything but the health toggle, which already is multi-channel.

## Renderer implication (visual view)
Visual quality favours SVG/DOM for <~2.5k visible nodes (crisp text, free a11y, CSS tokens work, hatch patterns, focus rings). Pixi/canvas would need re-implementing theming, text, tab focus. Recommend SVG/DOM with LOD culling (only render nodes >= 6px and in viewport), which the budget above achieves. Switch to canvas only for a root "whole workspace at 20k+ leaves" view, and there draw only group-level rects.

## Risks
1. Colour by kind makes the page prettier but loses the "where is the problem" instant read that HealthPage gives; the toggle must be one click and the health stroke must stay visible in Kind mode or the page becomes decoration.
2. Thumbnails and zoom-driven label fades are the first things to blow the performance budget and the health/size file limits; LOD caps must be designed in, not retro-fitted.

## What another expert will get wrong
Someone will argue for a force-directed node-link graph for "related items" or draw all edges at once; at 1k+ nodes it is a hairball, can't be read at any zoom, and wastes the containment hierarchy. Also expect "scale everything with zoom" including text; text must stay constant screen size.
