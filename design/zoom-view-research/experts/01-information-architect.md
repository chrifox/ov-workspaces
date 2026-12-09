# 01 Information Architect: ontology for the Zoom page

## Position
One containment tree plus a typed edge graph. Not a pure hierarchy, not a pure graph. The tree gives zoom its geometry (parent contains children, so scale is meaningful); the graph gives "related" (the second UI element). Conflating them is the classic failure: either everything is forced into one tree (tickets under files? no) or everything is a hairball with no zoom path.

## Core model (two tables, JSON on the wire)
```
Node { id, kind, name, parent|null, attrs{}, weight, facets{} , rev }
Edge { from, to, rel, attrs{} }
```
- `parent` is the ONE containment edge. Exactly one primary parent per node: a tree. Zoom = descend the tree.
- Everything else is an Edge with `rel` from a closed vocabulary (below). Edges never affect layout, only the Related panel and optional overlays.
- `weight`: a single numeric size proxy (LOC, bytes, duration s, tri count, word count, ticket cost). Layout reads only this. Kind-specific meaning lives in `attrs`.
- `facets`: small, uniform, cross-kind signals every renderer understands: `health` 0-100, `churn`, `status` (enum), `updated`. These let one heat/colour overlay work on all kinds.

## Stable IDs
Path-like, human-readable, derived from identity not position: `<project>:<kind>/<natural-key>`.
- code: `go-board:file/internal/codemap/codemap.go`, `go-board:sym/internal/codemap/codemap.go#Extract` (Go: pkg path + symbol; C#: namespace.type.member; TS: file#export).
- assets: path relative to repo (`lumb:asset/Assets/Models/Player.fbx`); sub-objects by fragment (`#mesh/Body`, `#clip/Walk`). Unity GUID from .meta when present as `attrs.guid` (rename-stable); the ID stays path-based for readability, with a rename map keyed by guid.
- ov data: existing ids verbatim (`T-691`, `M-021`, `D-074`).
- Concepts without files (a chapter, a character) get explicit slugs from frontmatter/config, never generated hashes.
Rules: IDs are URL-safe after encoding, usable as the hash route (`/p/:project/zoom#<id>`), and survive re-scan. Never use array indexes or scan order. Renames: emit `Edge{rel: "renamed_to"}` tombstones so bookmarks resolve (git `-M` detection for files).

## Node kinds (small closed set, extensible by registration)
Structural: `project`, `domain` (synthetic grouping layer), `dir`, `file`, `symbol` (type/func/method/component; `attrs.symKind`), `section` (markdown heading, JSON subtree).
Content: `asset` (model/texture/audio/scene/prefab; `attrs.format`), `subasset` (mesh, clip, material, track), `doc`, `entity` (character, location, chapter, faction: things described by docs but not files), `map` / `region`.
Management: `ticket`, `spec`, `milestone`, `decision`, `run`, `review`, `feedback`.
Rule: add a kind only if it needs different attrs or a different leaf renderer. `kind` selects the renderer; `attrs` is a per-kind typed record (discriminated union in TS, one Go struct per kind marshalled into `attrs`). Not a free-for-all bag: define schemas, version them.

## Edge vocabulary (closed, directional, each with an inverse for the panel)
`imports/imported_by`, `calls/called_by` (symbol level, optional, expensive), `references/referenced_by` (generic; docs linking, Unity GUID refs, prefab->mesh), `implements`, `depends_on`, `describes/described_by` (doc/spec -> entity/file), `touches/touched_by` (ticket -> files via git diff of its branch: free and high-value), `blocks/blocked_by`, `belongs_to_milestone`, `produced_by` (run -> ticket), `derived_from` (asset pipeline: Blender source -> FBX -> prefab; Suno job -> wav), `appears_in` (character -> chapter/scene), `located_at` (entity -> map region), `renamed_to`.
Each edge carries `attrs.confidence` (`extracted` | `inferred`) and `attrs.count` (e.g. 14 call sites collapsed). Related panel groups by `rel`, ranks by count, never shows more than ~50 before "show all".

## Containment vs reference: the test
If deleting the parent makes the child meaningless or it has one natural home, it is containment. If it can be reached from several places, it is a reference. Tickets are NOT children of files; they are siblings in a separate `management` subtree and linked by `touches`. A character is under `domain: Characters`, with `describes` edges from its doc and `references` from its model and clothing assets. That is how one thing appears in several lenses without duplicating.

## Levels when depth differs
Do NOT define level = depth. A file at depth 3 in one project and 9 in another means "level 4" has no consistent meaning, and semantic zoom would feel arbitrary. Instead:
1. Each kind has a `scale` (a small ordinal LOD tier): `project=0, domain=1, dir/section-group=2, file/asset/doc/entity=3, symbol/subasset/section=4, line/leaf=5`. Zoom thresholds key off tier, not tree depth.
2. Collapse chains: single-child dirs merge (`internal/server/` -> one node `a/b/c`), the way GitHub does. Removes depth noise (`src/main/java/com/...`, Unity `Assets/Art/Models/Characters/...`).
3. Synthetic `domain` layer: per-project config (`zoom.toml`) maps globs/rules to named domains, e.g. lumb: World, Characters, Audio, Story, UI, Code, Management. Default heuristics when no config: top-level dirs. This is what makes "any project type" real: the project's top level is a semantic partition, not a directory listing.
4. Layout is by weight within a parent; rendering of a node is by on-screen pixel size (a node is drawn as a card when >~120 px, a labelled box 30-120, a dot below). Depth never appears in logic.

## Zoom target + Related panel semantics
Focus = (node id). Related = union of (a) siblings/parent/children (tree neighbours, free) and (b) 1-hop edges grouped by `rel`. Click -> set focus; the camera animates to that node's bounds whatever its depth. Because routing is by ID, deep links and the browser back button work. Cross-domain jumps (symbol -> ticket) are just focus changes: camera flies along the shortest tree path, which is why the single-parent rule matters.

## Extraction strategy (Go, stdlib)
Providers behind one interface: `Provide(project) -> []Node, []Edge`. Existing: codemap (symbols), health, churn, tickets/specs. New small ones: fs walk (`git ls-files`), markdown (headings + links, regexp), Unity `.meta`/YAML GUID refs (line scan, no YAML lib needed), `project.toml` entities. Persist the merged graph as one JSON per project with per-provider `rev` so only the dirty provider rescans. Budget: lumb ~10^5 nodes; serve top 3 tiers eagerly (~10^3 nodes), children on demand (`GET /zoom/node/:id?depth=2`), never the whole graph.

## Risks
1. Entity/domain mapping is hand-curated for non-code projects (lumb characters, novel Lore). Heuristics yield junk; needs a tiny config and a "unassigned" bucket so nothing is hidden.
2. Edge explosion (calls, refs) makes Related useless. Mitigate with collapsing, counts, confidence, and per-rel caps.

## Likely mistake by another expert
A renderer/UX expert will define zoom levels by tree depth or hard-code "levels" per project type (code: repo/pkg/file/func). That breaks the moment lumb has 9-deep asset folders or novel-notes has 2. Levels must be kind-tier plus pixel-size driven.
