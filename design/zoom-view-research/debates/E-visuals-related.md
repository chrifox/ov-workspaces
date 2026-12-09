# Debate E: Visual encoding and the related-items panel

Panel: 13 Dataviz, 16 Skeptic, 08 Graph, 12 UX, 11 A11y, 14 Media, 09 Unity. Chair: neutral.

## Transcript

**Dispute 1: colour and overlays**

**13:** Most nodes (art, audio, tickets, markdown) have no health score, so a health-filled map is mostly grey. Fill is kind family, as a 30% tint of --chart-1..6. Health is a left bar or corner dot plus the existing hatch. A toolbar toggle swaps the fill. Default is Kind.

**16:** That turns the page into decoration. The only job native to ov is "where is the risk and what touches it". Health first, with tickets, churn and active runs as overlays. Kind colour is something a file explorer already gives.

**13 (rebuts):** I accept the health stroke stays visible in Kind mode. I reject a default that is grey for a lumb or novel-notes project.

**16 (rebuts):** go-board is the P0 proof, and there almost every leaf has a score. A Kind default there hides the very signal the success test needs.

**09:** Kind families are real in lumb: World, Characters, Audio, Art, Code and Management are the lens split. They need hue at level 1.

**11:** Whatever the choice, every colour needs a text value (WCAG 1.4.1), and glyph shape carries the fine-grained kind.

**Dispute 2: edges**

**13:** Draw zero edges at rest. On select, draw at most 12 curves, strongest first.

**08:** Agreed. I would draw none on hover either. Highlight the neighbours instead.

**13:** Fine. Hover dims the rest to 35% and outlines neighbours. Curves appear only for the selected node, so there is no flicker.

**16:** Group-to-group aggregates add scope. Defer them.

**Dispute 3: related panel**

**12:** Docked and open at 1100px or wider. A hidden panel is not discovered, and the toolbar keeps a count badge.

**16:** Always-open shows emptiness constantly. Fewer than 30% of nodes may be empty or only containment (siblings).

**08:** Containment is not relation. For non-code nodes, relations are ov-native, GUID or convention edges. Those are tickets touching the file (via `ov/T-*` branch diffs), specs, decisions and Unity GUID edges. Markdown has link and backtick-mention edges, and co-change adds a statistical one.

**09:** Audio and characters join through convention edges: the board.json cue, the AUDIO_CREDITS line, and chapter by filename prefix. A garment links to its body.

**14:** Do not promise 3D previews. Show a glyph unless a `Foo.thumb.png` exists.

**16 (rebuts 08):** Guess-tier edges inflate the count that passes my 30% test.

**08:** Then guess edges stay out of the metric. They are hidden by default anyway.

**11:** The panel is an `<aside>` landmark with a plain list, `<h3>` groups and real links. A shortcut jumps into it.

**Dispute 4: navigation**

**12:** Click ascends to the lowest common ancestor, then descends, so the user sees the route. It pushes one history entry.

**08:** Add a "from" chip so the trail stays visible. Hover previews and never moves the camera.

**11:** Focus moves to the target treeitem and the live region announces the new location.

**16:** Animation must not block on data, and it is capped.

**Dispute 5: thumbnails and labels**

**13:** Thresholds are in rendered CSS px, with hysteresis. Caps are about 300 labels and 1500 glyphs.

**14:** Thumbnails only at the 120x48 tier, only in the viewport, after a 150ms settle, with at most 6 concurrent requests. Server-made JPEG.

**16:** Thumbnails are the first perf casualty, so they stay behind the label budget.

## Ruling

### 1. Visual spec

**Fill.** One rule, zero config. The default is Health when scored leaf area covers 50% or more of the project (go-board, HiveWeb). Otherwise the default is Kind (lumb, notes).

- Kind fill is `color-mix(in oklab, var(--chart-n) 30%, var(--panel))`, with six families: code, docs, media, world, management, other.
- Health fill reuses the TreemapCell tones.
- The other mode's signal never disappears. In Kind mode a 3px health bar and the hatch stay on scored nodes. In Health mode a family glyph in --chart-n stays.
- Add `--health-bad-ink`. No colour literals.

**Overlay toggles.**
- Fill is a single-select: Kind | Health | Churn, stored in `?color=`.
- Independent toggles stack on top: Tickets (corner dot, count) and Active runs (pulse, static ring under reduced motion). Both are zero-config and from ov data.
- Overlays never change area. Area is lines for code and log-scaled bytes for binaries, clamped to about 20x the median, with a legend line.
- A leaf under 24x16px is floored, then renormalised. Beyond that it is aggregated into a zoomable "+N small" cell.

**Glyphs.** One inline SVG sprite, about 18 distinct silhouettes, `currentColor`. No icon library. The kind survives greyscale and colour-vision deficiency. The weakest chart pairs also get a stroke dash.

**Edges.**
- At rest: none.
- Hover or focus: neighbours outlined, the rest dimmed to 35%, no curves.
- Select: up to 12 curves, strongest first, in --accent. Dash style encodes edge kind and confidence, not colour. Arrowheads only on selected edges.
- Group-to-group aggregate edges are out of v1.

**Label and detail tiers**, in rendered CSS px, with +-8px hysteresis, 120ms fades and 11-15px text at constant screen size.

| Cell size | Draws |
|---|---|
| under 6 | fill only, no stroke |
| 6-28 | fill + stroke, tooltip |
| 28-56 wide | glyph |
| 56x20 or larger | glyph + label |
| 120x48 or larger | label + meta line + thumbnail (media only) |

- Group title strip is 16px, shown at 80x40 or larger.
- Caps: about 300 labels and 1500 glyphs, chosen by area.
- Thumbnails: only in the viewport, after a 150ms settle, at most 6 concurrent, at most 150 live images, from a server `/thumb` (PNG/JPEG, disk-cached).
- 3D is a glyph unless a prebuilt thumbnail exists.
- Audio is a glyph with no auto-decode.
- Renderer for this layer: DOM/SVG.

### 2. Related panel spec

**Placement.**
- A docked `<aside aria-label="Related items">` at 1100px or wider, open by default. It is collapsible, remembers its state, and shows a count badge on the toolbar.
- Below 1100px it opens as the existing Drawer.
- It follows the focused node, never the hovered one.

**Groups per node kind** (empty groups hidden):

| Node kind | Groups |
|---|---|
| code file/symbol | Tickets, Depends on, Used by, Docs, Changes together |
| ticket/spec/decision | Files in scope, Related tickets/specs, Milestone |
| doc/markdown | Links to, Linked from, Mentions (backtick), Tickets |
| audio | Cue/credit, Chapter, Tickets |
| character/garment | Body/garments, Animations, Used in scenes, Tickets |
| image/map | Chapter/area, Used by, Tickets |
| scene/prefab | Uses (aggregated by GUID), Used by |
| folder/package | Cross-area dependencies (counts), Tickets in scope, Health outliers |

**Ranking.**
score = kindWeight x confMultiplier x strength x 1/log(2+indegree), with a recency bonus for tickets and a penalty for same-directory edges.
- kindWeight: ticket/spec 1.0, imports/uses 0.9, doc link 0.8, calls 0.7, co-change 0.5, mentions 0.3.
- confMultiplier: exact 1, derived 0.7, guess 0.4.
- Hubs above p99 in-degree are demoted by the IDF term.

**Caps.** 5 rows per group plus "+N more", the remainder clustered by parent folder. Hard cap of 50 rendered rows.

**Row anatomy.** Glyph, name, level badge, path hint, direction arrow, and a confidence marker. Real `<a href>`, so Ctrl-click opens a new tab.
- Exact: solid.
- Derived: "~" prefix.
- Guess: hidden behind a "show weak" toggle. Co-change sits in its own labelled group.

**Never blank.**
- Ancestor inheritance: a node shows tickets and specs whose scope covers an ancestor, tagged "via parent".
- Last group: "Context", with the parent and siblings.
- Fully empty state: "No direct relations. Nearest: <ancestor> (n)", with a link.

**Kill metric.** The empty rate counts only exact or derived non-containment edges, on go-board. It must be at most 30% empty at P0. Siblings and inherited relations do not count towards passing.

**Navigation.**
- A click on a row pushes one history entry (`?node=`) and shows a "from" chip.
- The camera ascends to the lowest common ancestor and descends to the target. The total animation is at most 400ms, under 100ms with reduced motion, and never waits on data.
- Wheel bursts commit one history entry after 250ms idle.
- Focus goes to the target treeitem and the live region announces it.
- Hover previews only. Pinning an origin is out of v1.

### 3. Wireframes (1280x800)

**Zoom 1: project (lumb), Kind default**
```
L1 Project  lumb                   [-][+] [/]     Related (6) [v]
+----------------------------------+ Tickets 4  Specs 2 (via project)
|[A]Assets      |[C]Code  [!]      | Context: 6 areas
|  (chapter tint)|                 |
|---------------+-------+---------||
|[M]Mgmt T:3|[a]Audio|[D]Docs     |
+----------------------------------+
[mini+viewport]  area = lines / log bytes
```

**Zoom 2: collection (go-board / internal / server), Health default**
```
L3 Package  go-board / internal / server          Related (9)
+---------+---------+---------+------+            Tickets
|[f]a.go  |[f]b.go  |[f]c.go  | +14  |             T-691 ~ recent
|health 82|bar=mid  |hatch    |small |            Depends on
|T:2      |         |         |      |             core (42)
+---------+---------+---------+------+            Used by
 (parent ghost dimmed at the edges)                 cmd/ov
```

**Zoom 3: leaf detail, selected node, 12 curves max**
```
L5 Detail  ... / Characters / Player / player.fbx   Related (14)
+--------------------------------+                  Body/garments
| [thumb or glyph] preview       |  ~~~> Starter M    Starter_Female ~
| size, mtime, health, churn     |                  Animations
+--------------------------------+                  Used in scenes
[Open in editor] [Open ticket]                      Ch1 (aggregated)
```

### Open items
- Confirm the existing Drawer can dock non-modally. If not, build a small `RelatedPanel` and reuse the Drawer styling and Esc stack.
- A per-project empty-rate report for lumb and novel-notes should run before P2 and P3.
