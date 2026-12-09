# Expert 10 - Code intelligence / architecture visualisation

## Observed structure (read-only)
- go-board: ~30.7k Go lines; `internal/{codemap,core,gitx,glob,health,lock,proc,server,textedit,toml,ux}` + `cmd/` + `web/src/{pages,components,lib,...}`. Go packages = folders, imports are in-file `import` blocks. `internal/codemap` already does go/ast symbol extraction (132 lines) and a regex C# symbol pass.
- CommunityAPI: ONE csproj (`CommunityApi`) + `Tests`; 833 .cs files. Inside the assembly, "architecture" is folders: Controllers, Services, Interfaces, DTOs, Models, Data, Migrations, Authorization. C# `using` lines name NAMESPACES (`CommunityApi.Authorization`), not files. Namespace ~ folder by convention, so folder-level edges work; file-level edges don't.
- HiveWeb: npm workspaces (`apps/{admin,shop,web}`, `packages/{auth,sdk,shared,ui}`) + ~406 TS files. `sdk/src` is generated (`*.gen.ts`) - must be flagged and collapsed or it dominates every count.
- Lesson: the real hierarchy is project > stack/workspace member > package/assembly > folder > file > symbol. "Assembly" is a poor universal; the folder is the only universal unit.

## Levels and what to show
1. Workspace: project tiles. Size = LOC or file count; colour = health score. 
2. Project: stacks (go, web, docs, tickets). Detect by marker file: go.mod, package.json (+workspaces), *.sln/*.csproj, *.asmdef (Unity), pyproject.toml. Fall back to top-level folder.
3. Package/assembly: Go package dir, npm workspace member, csproj, asmdef. Show dependency arrows between siblings (the only edges that are cheap AND reliable here).
4. Folder: treemap of children, size LOC, colour churn/health (reuse web/src/lib/treemap.ts).
5. File: header with exports, LOC, health, last-touched, owning ticket(s), import list in/out.
6. Symbol (type/func): name, kind, line range, signature. STOP here. Do not render function bodies as a graph.
Rule: level N+1 only materialises when its parent is >~ screen area; below that show a count badge ("14 types"). Cap ~300 drawn nodes per view; above that aggregate to a "+N more" tile.

## Extraction without tree-sitter: honest ladder
- Go: go/parser with ImportsOnly for imports (stdlib, fast, exact); go/ast for decls (already there); exact call edges need go/types = heavy and needs a buildable module; skip. Call edges: only same-package "identifier mentions decl name" - label as "references", not "calls".
- TS/JS: regex on `import ... from '...'`, `export ... from`, `import('...')`, `require(...)`. ~95% accurate. Resolve relative paths + extensions + `index` + tsconfig `paths` (`@/` alias) + workspace package names via package.json "name". Known misses: barrel re-export chains (treat barrel as a node), dynamic template imports, strings/comments containing "import" (strip comments first).
- C#: `namespace X` declarations + `using X` lines -> namespace graph, map to folder/assembly. Type decls by regex `(class|interface|record|struct|enum)\s+(\w+)`. File-level edges: approximate by "file mentions identifier that is declared exactly once elsewhere" (word-boundary token scan against a symbol table). It is a lexical reference graph, tell the user so.
- Python: `^(from|import)` regex; relative imports resolved by dir.
- Unity: `.asmdef` JSON has real `references` (GUIDs or names) = true assembly graph for free. Also `.meta` GUIDs link scenes/prefabs to scripts: grep `guid:` in YAML. That is better than any parser for the lumb test project.
- Universal fallback for any text: the token-mention symbol table above. One tokenizer (strip comments/strings, split identifiers, >=4 chars, declared in exactly 1 file) works for every language and is ~150 lines of Go. Edge weight = mention count.
- Honesty rule: every edge carries `kind` in {import, namespace, reference, guid} and the UI never calls reference edges "calls". Show an "approximate" mark.
- Not worth it: real call graphs, type resolution, dataflow, LSP/ctags/gopls (external binaries - cross-platform and dependency risk). If the user later accepts optional `ctags` or `gopls` detection, make it an enhancer, not a requirement.

## Data shape (server, one endpoint per level, lazily)
`Node{id, kind, name, path, parent, loc, files, health, churn, lang, generated}` and `Edge{from, to, kind, weight}`. Id = repo-relative path (+ `#Symbol`). Index cache keyed on git HEAD + dirty-file mtimes, stored in workspace `cache/`; rebuild on `git ls-files` change. Budget: 833 + 406 files must index <1s (read file once, regex, no AST except Go). Edges aggregate bottom-up at query time: edge between folders = sum of file edges, so the same data serves every zoom.
Rollups matter: folder shows fan-in/fan-out counts. Fan-in is the "related items" panel at code levels: imports, imported-by, tests for this file (name convention `X.test.ts`, `XTests.cs`, `_test.go`), tickets/specs touching it (git log --name-only joined to ticket branches `ov/T-*`), health and churn.

## C4 mapping on the same zoom
C4 L1 System Context = workspace/project tile + external systems (declared, not inferred). L2 Container = stack (HiveWeb apps/web vs apps/shop vs CommunityApi, DB). L3 Component = package/folder cluster (Controllers, Services). L4 Code = file/symbol. So C4 is NOT a separate view; it is named labels on levels 1-4. Inference gives L3/L4 for free; L1/L2 externals (Postgres, Discord, Stripe) cannot be inferred honestly. Offer an optional hand-edited `architecture.toml` per project (containers, externals, layer rules such as Controllers -> Services -> Data) and show violations of the layer rules as red edges. That is the Structure101/ArchUnit value; it is the only place hand-authoring is justified.

## Layout
Dependency graphs at folder level: layered (Sugiyama-lite: rank by topological depth, 3 passes of barycentre ordering) is readable; force-directed hairballs are not. Implement in ~120 lines; cycles get collapsed to SCC nodes and flagged (cycles are the headline finding). Treemap for containment, arrows only for the selected node's neighbourhood (1 hop, bundle the rest). Never draw all edges at once.

## Recommendations
1. Make the folder the universal unit; derive package/assembly as a labelled folder via marker files. Aggregate file edges upward so one edge table serves every zoom.
2. Ship regex/stdlib extractors with explicit edge kinds and an "approximate" label; add the asmdef/GUID extractor for Unity since it is exact.
3. Related panel = fan-in/fan-out + tests + tickets + health, driven by the same Node/Edge tables; C4 is just level names plus an optional architecture.toml for externals and layer rules.

## Risks
- Generated code (sdk `*.gen.ts`, EF Migrations, obj/bin, node_modules) swamps size and edges; need exclusion by git ls-files plus a `generated` flag, or every treemap is a lie.
- Lexical edges produce confident-looking false positives (common names); thresholds and a visible "approximate" mark are mandatory.

## What another expert will get wrong
Someone will propose tree-sitter/WASM or LSP for "proper" call graphs, or force-directed graphs of everything. The value is in aggregated import/namespace edges at folder level, not function-level call graphs.
