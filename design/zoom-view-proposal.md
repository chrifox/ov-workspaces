# Zoom view: design proposal

Status: draft for review. Produced by a 16-expert panel (round 1, independent papers) and five debate panels (round 2). Raw papers and debate transcripts are in `design/zoom-view-research/`.

## 1. What this is

One page per project that starts at the whole project and lets you zoom down to the lowest level of detail, with a second element that lists everything related to wherever you are. Clicking a related item takes you to that item's level. It must work for any project type: code, game assets, maps, characters, audio, docs, and ov's own tickets and specs.

## 2. Decisions needing your call

| # | Question | Recommendation |
|---|---|---|
| D1 | pixi.js or React? | **React DOM.** No pixi, no new dependency. See section 4. |
| D2 | Continuous zoom or discrete levels? | **Both.** A free pan/zoom canvas at every level (drag to pan, wheel or pinch to zoom at the cursor), click-to-zoom in and out from the current position, and a focus level that follows the camera and is kept in the URL. See section 5. |
| D3 | Scope | **Universal core from day one, depth per kind in phases.** Section 8. |
| D4 | Lowest level for code | **Symbols** (functions, types). Calls and imports are aggregated at folder level, not drawn per function. |
| D5 | Add `zoom.toml` config? | **Optional, later (phase 4).** Zero config until then. |
| D6 | Related panel | Docked on the right at 1100px or wider, existing Drawer below that. |

D2 was revised after the panel. The panel had ruled for discrete levels only (no free pan or zoom in v1), arguing that continuous zoom hurts text legibility, URLs, accessibility and testing. You asked for free traversal and click-to-zoom at each level, so the ruling is amended: the camera is free, and the discrete focus level is derived from it. The panel's protections stay: text stays at constant screen size, the URL holds the focus, and the tree and keyboard path remain the accessible route.

## 3. How the panel agreed

All 16 experts, including the renderer, performance and accessibility specialists, independently rejected pixi.js for v1. The disagreements that were real, and how they were ruled:

| Dispute | Sides | Ruling |
|---|---|---|
| Any project vs one slice first (expert 16, devil's advocate) | 16: ship a go-board slice only. 01/09/10: universal model | A minimal universal core (about 6 node fields) plus a generic `git ls-files` floor makes every repo viewable with zero config. Per-kind extractors follow behind phase gates. |
| Continuous vs discrete zoom | 02/04 camera; 12/11 discrete | Panel: discrete focus, transient flight. Amended on your request: free camera, with focus derived from it (section 5). |
| Size-ordered vs stable layout | existing treemap vs expert 06 | Stable order by (kind, name, id) so spatial memory survives. |
| DOM vs DOM plus Canvas2D layer (expert 05) | 05 vs 03/04/11/15 | DOM only for v1. Canvas layer is the named v2 escape hatch with numeric triggers. |
| Function-level depth (your brief) vs folder-level edges (expert 10) | | Nodes go to symbols. Edges are stored per file/symbol and summed at query time. No call-graph drawing. |
| Colour by kind (13) vs health first (16) | | Default Health when 50% or more of the project is scored, otherwise Kind. The other signal stays visible. |
| Config vs zero-config (01 vs 16) | | Zero-config defaults, optional `zoom.toml` later. |

## 4. Pixi.js vs React: the answer

Use plain React DOM with level-of-detail (LOD) culling.

- **Scale:** the largest repo measured is lumb at 3,685 tracked files (1,917 are `.meta`). Realistic worst case is about 20k nodes in the data model. LOD keeps mounted elements to about 200-800, hard cap 1,500. That is well inside DOM limits.
- **Text:** the content is text-heavy hierarchy data. Pixi text blurs when scaled and needs workarounds. DOM text is crisp and respects theming and forced-colors.
- **Accessibility:** the repo requires keyboard and ARIA support. Pixi needs a full parallel DOM tree anyway, and the two drift apart.
- **Testing:** jsdom has no WebGL, so a Pixi surface is untestable in Vitest.
- **Cost:** about 120-150 KB gzip plus `@pixi/react` as a second reconciler, against the repo's no-new-dependencies rule.
- **Escape hatch:** the renderer sits behind a narrow interface (`placed[] + camera + focusId + onPick`). All layout, camera, LOD, culling, picking and URL logic are pure modules. A canvas layer can be added later without rewriting anything.

Triggers to revisit, measured with a dev-only `?debug=1` overlay:
- Add a Canvas2D context layer if p95 frame time exceeds 16.6 ms with 1,500 or more mounted elements, or the overview needs more than 2,500 elements to be legible.
- Consider pixi only for more than 10k individually interactive visible items, or a whole graph above 100k nodes. Needs your explicit dependency approval.
- Move layout to a worker if a single level above 2k nodes takes more than 8 ms.

## 5. Zoom model

- **State:** two layers. The camera `{x, y, k}` is free and lives in a ref store (never React state per frame). `focusId` (a stable node id) is derived from it: the deepest node whose rect covers about 60% of the viewport, with hysteresis. Focus lives in the URL: `/p/:project/zoom?at=<id>`, plus optional `color=` and `rel=`. The camera is not in the URL; a reload or shared link fits the focus rect. An unknown id falls back to the nearest ancestor with an InlineAlert.
- **Traversal at every level:** the only pointer inputs are left click and the mouse wheel. Left-button drag pans anywhere on the canvas, the wheel zooms anchored at the cursor, so the point under the pointer stays fixed. Pan is clamped to the focus node's parent bounds plus a margin, so you cannot get lost in empty space. A "fit" button and `0` return to the focus rect.
- **Click to zoom:** a single click on a node flies the camera to that node's rect (zoom in from where you are). Click empty space inside the parent, or the breadcrumb, or Backspace, flies out one level. A click is only a click if the pointer moved under 4 px, so drags never trigger it. Flights use a van Wijk path, 350 ms (500 ms max across a Related jump: ascend to the common ancestor, then descend).
- **Data follows the camera:** a node's children are fetched and laid out when its rect passes 160 px on screen, so free zoom never waits on a whole-graph payload. Layout is in per-parent local coordinates, so panning never relayouts.
- **Layout:** the existing squarified treemap in `web/src/lib/treemap.ts`, made recursive, in the browser. Children sorted by (kind, name, id), weights rounded to 2 significant figures. Each view lays out the focus plus 2 levels; cells under 24x16 px merge into a "+N" cell.
- **Fallbacks:** list layout for fewer than 4 children or one child over 80%; reading strip for ordered kinds (chapters, milestones); virtual list with search above 1,500 children; stored coordinates for maps.
- **What draws at each size** (rendered px, with 15% hysteresis): under 6 fill only; 6-28 box; 28-56 glyph; 56 wide and up label; 160 and up expand children; 480 and up detail component. Depth in the tree is never used, because lumb is 9 deep and novel-notes is 2.
- **Gestures:** the wheel zooms the canvas only while the pointer is over it; the rest of the page scrolls normally. The wheel listener is non-passive so it can stop the page scrolling. No double-click, right-click, middle-click, pinch or touch gestures. Visible +, - and up buttons. `AppShell` gets a `data-keep-focus` opt-out because it refocuses `<main>` on every path change. History: focus changes push one entry after 250 ms idle, so Back ascends a level, not a wheel tick.
- **Keyboard:** one `role="tree"` with roving tabindex. Arrows move between nodes, Shift+arrows pan, + and - zoom at the focused node, Enter descends, Backspace or Esc ascends, 0 fits the focus, `/` or Ctrl+K searches, Alt+R jumps to Related. One polite live region announces focus changes after the camera settles.
- **Reduced motion:** no flight, a 0-100 ms fade, same end state. Wheel and drag still move the camera one-to-one (that is direct manipulation, not animation).

## 6. Data model and backend

New Go package `internal/zoom` (standard library only). `internal/codemap` is refactored to consume it.

```
Node{id, kind, name, parent, path, line, weight, tier, childCount,
     facets{health, churn, status, updated}, generated, src, attrs}
Edge{from, to, rel, conf: exact|derived|guess, count, evidence}
```

- **IDs:** `<kind>:<forward-slash rel path>[#symbol]`, for example `file:internal/server/zoom.go#Handler`. ov ids stay verbatim (`ticket:T-12`). No counters, no absolute paths. These double as URL ids.
- **Tree vs graph:** one parent per node gives zoom its geometry. Typed edges give "related". Tickets and specs live in their own subtree and link to files through `touches` edges, never nested under files.
- **Tier per kind** (project 0, domain 1, dir 2, file/asset/doc 3, symbol/section/subasset 4) names levels. Single-child directory chains collapse.
- **Generic floor provider:** `git ls-files` to dir to file, kind by extension, `generated` flag. This alone makes all 10 test repos viewable with no config. Untracked and huge directories (Unity `Library`, `node_modules`) never enter the index.

Endpoints (GET, JSON, ETag = index version), all on the existing mux so the Host/Origin check applies:
- `/api/p/{p}/zoom/tree?parent=&depth=1` returns one level, capped at 2,000 nodes.
- `/zoom/node?id=` returns detail and triggers lazy extraction.
- `/zoom/related?id=&limit=` returns grouped, capped relations.
- `/zoom/search?q=` returns the top 50.
- `/file?path=` and `/thumb?path=&w=` for media.
- A cold build returns 202 `{building, progress}`.

There is no whole-graph endpoint. Layout runs in the browser per visible level; the server only does roll-ups.

**Extractors** (one file each, `Extract(path, src) -> nodes, edges, warnings`, partial results, never a failed build):

| Kind | Method | Confidence |
|---|---|---|
| Go | `go/ast` | imports exact; same-package calls derived |
| Unity GUID, asmdef, csproj and package.json refs | deterministic | exact |
| ov ids, ticket touches files (branch diff), markdown links | exact rules | exact |
| TS/TSX | tokenizer plus tsconfig aliases | imports derived; symbols are exports only |
| C#, Python | state-machine scan | symbols derived; namespace level guess |
| Token mentions, co-change | lexical or statistical | guess |
| Binary assets | stat plus header decode | metadata only |

Tree-sitter and LSP are out (stdlib-only rule). The UI labels non-exact edges honestly: solid for exact, "~" for derived, hidden behind "show weak" for guesses.

**Caching:** in-memory index, persisted under `<workspace>/cache/zoom/`. Version key is `HEAD` plus a hash of `git status --porcelain`, polled at most every 2 s through the existing `fingerprintCache`. Per-file key is the blob hash from `git ls-files -s`. Symbols and Unity YAML extract lazily. Updates ride the existing `/events` stream.

**File serving security** (a localhost endpoint that reads disk is a real risk): path must be in the tracked-file set; deny `.git`, `.env`, `*.pem`, `*.key`; clean, `EvalSymlinks` and containment check (case-folded on Windows); reject `\\?\`, `:` streams and device names; nosniff and `CSP: sandbox`; Content-Type from an extension map (svg only as image); text capped at 256 KiB; thumbnails PNG/JPEG/GIF only.

## 7. Project types

| Project | What the zoom shows |
|---|---|
| go-board and other code | repo, dir, file, symbol. Imports, tickets touching files, health and churn overlays. |
| lumb (Unity) | Lenses (World, Characters, Audio, Art, Code, Management) over one graph. Unity scenes are aggregated into a GUID-count histogram and name-prefix clusters. `Ch1.unity` is 20.5 MB with about 32.9k objects and is a generated artefact, so it never becomes per-object nodes. The real world data is JSON (`world.json`, `modules.json`); a 2D minimap from module coordinates is a later add. Audio and concept art link to the existing Audio and Concept pages instead of replacing them. |
| HiveWeb, CommunityAPI | package markers (`package.json`, `.csproj`, asmdef) give the architecture level. CommunityAPI is one csproj with 833 `.cs` files, so its architecture is its folders. Generated code (`*.gen.ts`, migrations, `bin/obj`) is flagged and excluded. |
| novel-notes, language-notes | markdown headings and links; reading strip for ordered chapters. |
| ov management data | tickets, specs, milestones, decisions, runs as their own subtree plus overlays on files. |

## 8. Visuals and the Related panel

**Fill:** single select (Kind, Health, Churn) in `?color=`. Default Health when scored leaf area is 50% or more of the project, otherwise Kind. Most nodes have no health score, so health-first would be mostly grey on lumb. Kind uses the six chart tokens as 30% tints. In Kind mode a 3 px health bar stays on scored nodes; in Health mode a kind glyph stays. Independent toggles for Tickets (corner dot) and Active runs (pulse). Area is lines for code and log-scaled bytes for binaries, clamped to about 20x the median.

**Glyphs:** one inline SVG sprite of about 18 silhouettes, no icon library, so kind survives greyscale.

**Edges:** none at rest. Hover dims non-neighbours to 35%. Select draws at most 12 curves in the accent colour; dash style encodes edge kind and confidence.

**Thumbnails:** only at 120x48 px or larger, after a 150 ms settle, at most 6 concurrent. 3D models show a glyph. Audio never auto-decodes.

**Related panel:** a docked `<aside aria-label="Related items">` at 1100px or wider, existing Drawer below that (open item: confirm the Drawer can dock without being modal). It follows the focused node, not the hovered one.
- Groups depend on node kind, empty ones hidden. Code: Tickets, Depends on, Used by, Docs, Changes together. Audio: Cue and credit, Chapter, Tickets. Scene or prefab: Uses (aggregated), Used by. Folder: Cross-area dependencies, Tickets in scope, Health outliers.
- Ranking: `kindWeight x confMultiplier x strength x 1/log(2+indegree)`, with a recency bonus for tickets and a penalty for same-directory edges. Hubs above the 99th percentile in-degree are demoted.
- Five rows per group plus "+N more"; hard cap 50 rows. Rows are real links, so Ctrl-click opens a new tab.
- Never blank: it inherits tickets and specs from ancestors, tagged "via parent", then falls back to Context (parent and siblings).
- Clicking a row pushes one history entry and shows a "from" chip. The camera goes via the lowest common ancestor in 400 ms or less.

Wireframes at three zoom levels are in `design/zoom-view-research/debates/E-visuals-related.md`.

## 9. Performance budget

| Item | Budget |
|---|---|
| Data nodes | 25k typical, 100k hard cap |
| Mounted DOM elements | 1,500 hard (CI fixture test), target 200-800 |
| Labels and glyphs drawn | 300 and 1,500 |
| Frame time | 16.6 ms; scripting 8 ms during pan or zoom |
| Camera updates | one rAF batch, CSS variables via ref, zero React renders per frame |
| Initial payload (levels 0-2) | 50 KB gzip, 2k nodes |
| Time to interactive | under 500 ms cached, under 1.5 s cold |
| JS heap at 20k nodes | under 150 MB |
| New JS dependencies | 0 |

## 10. Code layout and repo rules

Follows `web/CLAUDE.md`. Pages and components each get a folder, under 100 lines per file, CSS modules, `@/` imports, no `index.ts`, react-query in `src/api/`.

```
web/src/pages/ZoomPage/ZoomPage.tsx
web/src/pages/ZoomPage/components/{ZoomSurface,ZoomNode,RelatedPanel,ZoomCrumbs,ColorControls}/
web/src/lib/zoom/{layout,camera,lod,cull,pick,urlState,related}.ts   pure, each with *.test.ts
web/src/api/zoom.ts                                                  react-query hooks
internal/zoom/{model,index,store,rollup,related,config,cache}.go
internal/zoom/extract/{golang,csharp,ts,python,markdown,unity,asset}.go
internal/server/zoom*.go
```

Route added in `App.tsx`: `p/:project/zoom`. The camera and gesture code is the most likely to break the health guard (small files, no allocation in hot loops), so it is split into the pure modules above.

## 11. Testing

- Pure modules (layout, camera with hysteresis, LOD, cull, pick, URL round-trip, ranking) are plain Vitest tests. Hit-testing and culling never live in the renderer.
- A CI fixture test asserts the 1,500 element cap and visited-node counts, not wall-clock time.
- Go extractors use synthetic fixtures built under `t.TempDir()` for each project type (Go plus React, Unity, Python, TS monorepo, .NET, markdown notes, ov data) with `testdata/*.golden.json` and an `-update` flag. Determinism is checked by running twice and comparing bytes; output is sorted, CRLF is normalised, ids come from normalised relative paths.
- Security tests: foreign Host returns 403, symlink escape, `..` and device names rejected.
- Left to you: a manual playtest of feel (flight timing, wheel lockout). Per project notes, no playtest tickets are created.

## 12. Phases

| Phase | Scope | Exit gate | Freeze if |
|---|---|---|---|
| 0 | Core schema, generic floor provider, go-board end to end: dir, file, symbol; health and churn colour; ticket-touches related panel; URL by node id | All 10 test repos open with zero config, under 3 s cold index, under 500 drawn nodes. Related panel non-trivial on over 70% of go-board file nodes. You open it unprompted twice in 2 weeks. | Over about 10 tickets; janks on go-board or lumb after culling; any project needs config |
| 1 | ov overlays on all projects (tickets, specs, decisions, runs); deep links from Tickets and Runs pages | A ticket page links into the zoom view and the link is used | Nobody follows inbound links in 4 weeks |
| 2 | TS imports, C# namespaces, Python regex; markdown headings and links | One golden fixture per kind; folder edges render on HiveWeb and CommunityAPI | Each kind needs its own leaf viewer to be useful |
| 3 | lumb: asmdef graph, `.meta` GUID map, scene histogram, audio and image leaves, then `modules.json` minimap | lumb opens in under 10 s warm; "what is in Ch1" answered without per-object nodes | Cold index over 30 s with lazy extraction |
| 4 | Optional `zoom.toml` domains, layout polish, canvas or pixi only if measured | Benchmark, then explicit dependency approval | Stay on DOM if the gate holds |

Kill criteria for the whole feature (expert 16): no unprompted use in 4 weeks; the related panel trivial on more than 30% of go-board nodes (counting only exact or derived non-containment edges); jank at go-board scale; a bespoke extractor plus viewer needed per kind.

## 13. Risks

1. **It becomes a file tree with extra steps.** Mitigation: the Related panel and ov overlays (tickets, health, churn, active runs) are the differentiator no generic viewer has, so they ship in phase 0.
2. **Lexical edges look authoritative.** Mitigation: confidence tiers shown in the UI; exact-only by default.
3. **Getting lost.** ZUI research shows they rarely beat overview-plus-detail on task time, and free pan makes it worse. Mitigation: pan clamped to the parent bounds, a fit button, breadcrumbs, a level badge ("L3/5 Collection"), a minimap (pulled forward from deferred, since free pan needs it), Back ascends.
4. **Cold index on lumb.** Mitigation: `git ls-files` only, blob-hash cache, lazy symbols, 202 building state.
5. **Camera and gesture code sprawl** fighting the file-size and health rules. Mitigation: pure modules, renderer behind a seam.
6. **Gesture conflicts** with page scroll, browser pinch and `AppShell` focus.
7. **Friction.** ov changes must not add blockers or review work: this page is read-only, zero-config and generates no tickets.

## 14. Open items

- Can the existing `Drawer` dock non-modally, or is a small `RelatedPanel` needed?
- Per-project empty-rate report for lumb and novel-notes before phases 2 and 3.
- `glob.Match` needs a compiled-pattern cache before the indexer leans on it.
- Minimap: moved into phase 0 because free pan needs an overview and a viewport box. It reuses `treemap.ts`.
- Phase 0 now also includes the camera, drag and wheel handling, and click-to-zoom, which makes it larger than the panel estimated. The 10-ticket freeze limit may need raising.

---

## v2 (2026-12-09): from treemap to focus plus one layer

Why: the treemap showed only name and size. Seven UI/UX experts agreed boxes carry no meaning and that the page must show content itself (thumbnails, excerpts, outlines) and stay calm (one layer).

Decisions
- The page shows the focus node as a header and its DIRECT children as one flat grid of cards. No nesting, no grandchildren.
- One card face per media kind: image = thumbnail; folder = 2x2 mosaic of its images or a media-mix bar; document = title, lead excerpt, heading chips; code = top symbols; ticket = status; audio/model/other = labelled plate (audio shows WAV length).
- Folders with more than 24 children split into shelves by media with "+N more". Cards for folders show a stacked-edge cue and a child count.
- Navigation: left click a card to enter; click a breadcrumb to go up; wheel in over a card enters it, wheel out goes up (a scrollable layer scrolls first). Free pan and the continuous camera are removed (the one deviation from the earlier "left click and wheel" brief).
- Related: right drawer (closable, remembered), items shown as cards with thumbnails. Search box finds anything by name or path.
- Backend: node gains media, summary, outline, mosaic, mix. New endpoints /zoom/thumb (stdlib resize, disk cache, indexed files only) and /zoom/search.
- Removed: nested treemap layout, camera, level-of-detail, focus derivation, colour toggle.

Not yet
- Concepts, designs, ideas, vision and QA reports from the ov stores (Design page images, Vision) are not nodes yet; only tracked repo files and tickets are.
- Health and churn badges on cards, audio waveforms, baked model previews, glyph contact sheets, curated notes, force-clustering.

## v3 (2026-12-09): circular clusters with a real camera

The card grid felt like "just folders". Now: the focus is a circle at the centre and its direct children are circles around it (golden-angle spiral relaxed once per layer, sibling import edges pull linked circles together). Faces are the same card art clipped to a circle. Wheel zooms the camera at the cursor; as a child grows its own children fade in inside it (one layer mounted, the next previewed), and past ~80 percent of the final size the page commits to it (URL `?at=`). Click a circle to fly in, click the centre or empty space to fly out, drag to pan (clamped). Zooming out below 75 percent of the base scale goes up a level.

Server: `/zoom/tree` also returns `edges` (imports between sibling children, capped at 200).
