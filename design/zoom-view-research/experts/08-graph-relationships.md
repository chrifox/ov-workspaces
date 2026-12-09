# Expert 08: Graph / Relationships ("related items" panel)

## Position
Related items is a typed, weighted, bidirectional edge store, queried per node. The panel is a ranked, grouped, capped view of that store. It is not a graph visualisation. Do not draw node-link diagrams for it; the treemap/zoom is the spatial view and the panel is the lookup.

Existing `internal/codemap` produces a text map only (`Build(dir) (string, error)`), not structured edges. Anything here needs a new structured extractor beside it, or a refactor of it. Stdlib Go only, so no tree-sitter. That caps edge quality, so every edge must carry honest confidence.

## Data shape
```
Edge { From, To NodeID; Kind string; Conf "exact"|"derived"|"guess"; Weight float; Evidence string(file:line) }
NodeID = "<kind>:<project-relative-path>[#symbol]"   // file:internal/core/x.go#Foo, ticket:T-691, prefab:Assets/..., doc:VISION.md#heading
```
Store each edge once, with a canonical direction and a stored inverse label ("imports" / "imported by"). The API returns `GET /api/p/:project/related?node=...` as groups, so the client never sees all edges. Persist the index as one JSON file per project, rebuilt incrementally keyed on `git ls-files` plus mtime/blob hash. A 10k-file repo yields about 50-200k edges, which fits in memory and takes about 10 MB serialised. No DB.

## Edge kinds, extraction, cost, confidence
| Kind | How (stdlib) | Cost | Conf |
|---|---|---|---|
| imports | go/parser ImportsOnly; TS/JS regex on `import ... from`/`require` plus tsconfig `paths` and `@/` alias resolution; C# `using` is namespace-level, so weak; Python `import`/`from` regex | cheap | Go exact; TS derived (aliases, barrel files); C# guess |
| calls | go/ast same-package and selector calls only. No type resolution outside Go. Skip for TS/C# in v1 | medium | Go derived; elsewhere do not offer it |
| references (symbol use) | Identifier-token match against a symbol table, name must be unique repo-wide and 4+ chars | medium | guess. Label it "mentions", not "calls" |
| same-owner | `.csproj`/`.asmdef`/`package.json`/Go package/dir | free | exact (containment). It is hierarchy, so treat it as siblings rather than an edge |
| tickets touching file | The ticket branch `ov/T-*` diff (`git diff --name-only main...branch`), plus the run/review records ov already holds | cheap, ov-native | exact. This is ov's unique edge and the highest-value one |
| prefab uses model, scene uses prefab | Unity YAML: `.meta` GUIDs; grep `guid: <32hex>` in `.prefab`/`.unity`/`.mat`. Build a guid->path map from `.meta` files | cheap, text only | exact (GUID match is deterministic) |
| doc mentions symbol/file | Markdown: link targets (exact), backticked tokens that match a symbol or path (derived), bare words (drop) | cheap | link exact; backtick derived |
| ticket mentions / spec <-> ticket / milestone contains | ov's own TOML/MD ids (`T-\d+`, `D-\d+`, `M-\d+`) regex | free | exact |
| churn co-change | Walk `git log --name-only` over the last ~500 commits. Skip commits touching >30 files. Count pairs; score is Jaccard or lift, not raw count. Keep pairs with co-occurrence >=3 | medium; run once, cache by HEAD sha | derived, statistical |
| asset-to-asset (audio to character, concept to model) | Only via naming convention or explicit manifest (lumb has Suno/Tripo registries in the workspace) | project-specific | derived. Ship as per-project-type adapters |

Hard rule: an edge is exact only if a deterministic rule produced it. Co-change and token mentions are rendered visually differently (dotted/"~" prefix) and sorted below exact ones. Never mix confidence tiers within a group without a visible marker.

## Ranking
score = kindWeight * confMultiplier * strength, where:
- kindWeight (default): ticket/spec exact 1.0, imports/uses 0.9, prefab/scene 0.9, doc link 0.8, calls 0.7, co-change 0.5, mentions 0.3
- confMultiplier: exact 1, derived 0.7, guess 0.4
- strength: for co-change, lift; for calls and mentions, log(count+1); otherwise 1
- recency bonus for tickets (open or done within 30 days)
- distance penalty for same-directory edges, to avoid showing obvious siblings

## Grouping and caps (so it is not a 500-row dump)
- Group by user-meaningful relation, not raw kind. Examples: "Depends on", "Used by", "Tickets", "Docs", "Changes together". Two to six groups appear per node, and empty groups are hidden.
- Collapse fan-out: if one group has more than 8 items, show the top 5 plus "+N more", and cluster the remainder by parent folder ("12 in internal/server"). Clicking the cluster opens the filtered list. Hard cap of 50 rows rendered, with virtualisation behind that.
- Hub suppression: nodes with in-degree above about p99 (utils, constants, logger) are demoted. Use IDF-style weighting, weight *= 1/log(2+indegree), or every file will "relate" to `types.ts`.
- Show the semantic-zoom level's own scope: at project level, related means cross-package or cross-area aggregates (edge counts between folders, "internal/server -> internal/core: 42 imports"). At file level it means individual files. At symbol level it means callers and callees. Aggregate edges upward by folding child edges onto ancestors (`count`), computed on the fly from the leaf edges. Do not store them per level.

## Bidirectional
Every query returns both directions, labelled with both verbs, with an out/in arrow glyph. Keep the inverse implicit, so that one stored edge gives two reads and the inverse can never be forgotten.

## Click-to-navigate semantics
- Click navigates the zoom to the target node's own level. Which level to land on is determined by the node kind: file lands at file level, ticket lands at its detail view. If the target is a folder aggregate, it lands there.
- Push a history entry (URL `?node=` param) so Back returns, and keep a "from" breadcrumb chip on the related panel so the trail is visible.
- Keep a pinned-origin: clicking while holding a modifier pins the current node, so you can see the relation path A -> B without losing A. Skip this in v1.
- Hover previews the target's location in the main view (highlight). Do not move the camera on hover.
- Related items for a non-code node (ticket) reuse the same panel, so one component serves all types.

## Per-project-type reality
- Unity (lumb): the GUID edges are the best-quality edges in the whole system, and give scene -> prefab -> model/material/animator for free. Binary-serialised assets (force-text off) give no edges, so detect and say "no edges: binary asset serialisation".
- Python (unity-tools): imports by regex is fine, calls is not available.
- Markdown repos (novel-notes, language-notes): there is no code graph. Edges are wiki links, headings, shared character/place names from a per-project glossary, and co-change. Expect sparse panels, and show an honest empty state rather than low-confidence filler.
- .NET: `using` plus `ProjectReference` give assembly-level edges. Type-level references are guess-tier unless Roslyn is used (not available).

## Risks
1. False precision. Token-mention and co-change edges look as authoritative as exact ones, and users act on them. Mitigation is the confidence tiers above, shown in the UI and filterable with an "exact only" toggle, default on for dependency groups.
2. Index staleness and cost on large repos (Unity library folders, node_modules). Index only `git ls-files`, honour .gitignore, cache by blob hash, and rebuild incrementally on `HEAD` change. A full rebuild must stay under a few seconds, or run async with a "indexing..." state.

## What another expert will likely get wrong
The treemap/visualisation experts will want the graph drawn (edges over the map, force layout, pixi). A 50k-edge overlay is unreadable and adds a rendering cost with no navigation value. The panel plus hover-highlight on the existing map covers the need. Also expect someone to propose "related = the same folder", which is containment, not relation.
