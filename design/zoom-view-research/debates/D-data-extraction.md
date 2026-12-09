# Debate D: Data, Extraction and Security

Panel: 07 Go indexer, 08 Graph, 10 Code intel, 14 Media, 09 Unity, 01 Info architect, 15 QA. Chair: neutral.
Repo evidence: `internal/codemap/codemap.go` (132 lines, `git ls-files`, go/ast plus two C# regexes, returns a text string, one bad file fails the build). `internal/server/server.go:291-299` already rejects any `Host` other than `127.0.0.1:port` / `localhost:port` and any mismatched `Origin`.

## 1. Depth: symbols or lowest level?
**Skeptic-of-depth (10):** Stop at symbols. Call graphs without type resolution are lexical guesses. Folder-level aggregate edges are where the value is (CommunityAPI is one csproj and 833 files, so folders are the only architecture).
**07:** Agreed on edges, but symbols are cheap if lazy. Do not hold 500k symbol nodes (~150 MB). Parse a file when its node is expanded and cache by blob hash. Only file names go in the global search index.
**01:** The user said "lowest level". Define it per kind through a `scale` tier (file/asset=3, symbol/subasset/section=4, line=5) rather than tree depth. Markdown sections and Unity sub-assets (mesh, clip, GameObject) are the symbols of non-code projects.
**08:** Symbol-level related items are callers and callees. Only Go can supply them. Elsewhere offer "mentions", never "calls".
**10 rebuts 01:** A "line" tier means rendering function bodies. That is a text viewer, not zoom.
**01 concedes:** The lowest tier is a source excerpt through the file endpoint. It is not a node kind.
**Ruling:** Lowest nodes are symbols, sections and sub-assets. Line level is an excerpt in the leaf viewer (`/file` with a `lines=a-b` range, 256 KiB cap). Edges are stored at file and symbol granularity only where honest, and aggregated to ancestors at query time. Edges between folders are summed, never stored per level.

## 2. Regex extractors vs false precision
**07:** Regex plus brace/indent tracking after a string/comment stripper gives roughly 90% on normal C#/TS. Failure must yield the file node plus a warning, never a failed build (codemap fails the build today).
**08:** Honest labels or nothing. Exact means a deterministic rule produced it. Mentions and co-change get a visible "~" and sort below exact.
**15:** Every extractor needs synthetic fixtures with golden JSON, a corrupt-input test asserting `warnings[]`, and a double-run byte-equality determinism test.
**10 rebuts 08:** Three tiers is too many to show. Users need two: solid and approximate.
**08 rebuts 10:** A three-value field in the data is cheap and the UI can fold it to two.
**Ruling:** Data keeps `conf` in `exact|derived|guess`. The UI shows exact as solid and derived/guess as approximate with a toggle "exact only", default on for dependency groups. See tier table below.

## 3. Zero-config vs curated config
**01:** "Any project" is only real with a semantic top level. Without it, lumb opens as `Assets/`, `Packages/`, `ProjectSettings/`. Needs `zoom.toml` mapping globs to domains.
**10:** Hand authoring is justified only for externals and layer rules (`architecture.toml`).
**16-style objection from 09:** Unity needs no config for edges (GUIDs and asmdef are exact), only for naming domains.
**07:** The repo already has `project.toml`, and a config file per project is more friction (memory: "no added friction").
**01 rebuts:** Heuristics (marker files, top-level dirs) are the default and config only overrides. A wrong default is cheaper than a mandatory file.
**Ruling:** Zero-config by default, with one optional `zoom.toml` per project, never required. It has `[[domain]] name, globs`, `extra_roots`, `exclude`, `generated`, and `[[layer]]` rules with `[[external]]`. Default domains come from marker files (go.mod, package.json workspaces, *.csproj/*.sln, *.asmdef, pyproject.toml) and fall back to top-level folders. Single-child directory chains collapse.

## 4. Indexing cost
**07:** Cold build for 10k files under 3 s. Unity 50k assets takes 10-30 s, so file nodes come first and deep YAML extraction runs lazily per scene. `building:true` with 202 until the first index.
**09:** Scenes reach 20-50 MB. Stream with `bufio.Scanner` and a raised buffer, split on `--- !u!`, cap work per file, and build the GUID map from `.meta` in pass one.
**08:** Cache by blob hash. Co-change only over the last ~500 commits, skipping commits that touch more than 30 files.
**14:** Use the `git ls-files` list (never a per-request walk). Hide `.meta`. A "png" may be an LFS pointer, so `DecodeConfig` failure degrades to an icon.
**10 rebuts 07:** Why not hash everything? **07:** `git ls-files -s` gives blob hashes without reading files. Untracked non-ignored files fall back to `(size, mtime)`.
**Ruling:** see Caching.

## 5. /file and /thumb security
**14:** Allowlist of tracked paths. EvalSymlinks containment, deny `.env`, `*.pem`, `.git`. nosniff plus `CSP: sandbox`, extension-based Content-Type, text capped at 256 KiB.
**07:** Added `http.ServeContent` for Range, and extra roots from config need their own allowlist.
**Chair evidence:** DNS rebinding and CSRF are already covered by the Host/Origin check in `server.go`, so the new endpoint inherits it only if registered on the same mux. A test must assert a foreign Host gets 403 on `/file`.
**15 (rebut):** Add symlink-loop and `..`/backslash/ADS/device-name tests (Windows).
**14 rebuts 07 on extra roots:** Extra roots are outside git, so allowlisting is a directory-walk set refreshed by dir-mtime.
**Ruling:** see Security rules.

## 6. API shape: lazy per level vs one skeleton
**04 (as cited by 07):** One skeleton payload is simplest for the client and for pixi.
**07:** A skeleton for 50k+ nodes is 5-10 MB and Unity breaks it. Lazy per parent, with precomputed aggregates, keeps the top level O(children).
**10:** A skeleton is fine if it stops at folders. **01:** Folders for lumb alone can reach thousands.
**08:** Related is per node anyway.
**Ruling:** Lazy per parent (children with rollups), plus a bounded skeleton for the first paint: `tree?parent=root&depth=2` capped at 2,000 nodes with an `other` rollup. No whole-graph endpoint.

---
# RULING

## Node schema (`internal/zoom`)
`Node{id, kind, name, parent, path, line, weight, tier, childCount, facets{health, churn, status, updated}, generated bool, src "ast|scan|stat|ov", attrs}`
- id = `<kind>:<forward-slash rel path>[#symbol]`; ov ids verbatim (`ticket:T-12`); no counters or absolute paths.
- Exactly one parent (tree). Kinds: project, domain, dir, file, symbol, section, asset, subasset, doc, entity, ticket, spec, milestone, decision, run, review. `attrs` is a per-kind typed struct, versioned by `schema`.
- `tier` per kind (project 0, domain 1, dir 2, file/asset/doc 3, symbol/section/subasset 4). Zoom keys off tier, not depth.

## Edge schema
`Edge{from, to, rel, conf "exact|derived|guess", count, evidence "path:line"}`. Rels: imports, references (called "mentions" in the UI), calls (Go only), guid_ref, depends_on, touches, describes, derived_from, cochange. Each stored once, inverse labels derived. Folder/ancestor edges are summed at query time.

## Go layout
`internal/zoom/{model,index,store}.go`, `extract/{golang,csharp,ts,python,markdown,unity,asset}.go` (one file each, interface `Extract(path, src) ([]Node, []Edge, []Warning)`), `rollup.go`, `related.go`, `config.go`, `cache.go`, plus `internal/server/zoom*.go` handlers. `codemap` is refactored to consume `zoom` rather than duplicated. `glob.Match` gets a compiled-pattern cache first.

## Endpoints (GET, JSON, ETag = index version)
- `/api/p/{p}/zoom/tree?parent=&depth=1` -> `{version, building?, nodes:[Node-lite], edges:[[i,j,rel]] (sibling edges), other?}`; cap 2,000.
- `/zoom/node?id=` -> `{node, symbols[], excerpt, previewUrl, warnings}`; triggers lazy extraction.
- `/zoom/related?id=&limit=` -> `{groups:[{rel,label,items:[{node,conf,count}],more}]}`; both directions, hub-suppressed, ancestor rollup when empty.
- `/zoom/search?q=` -> top 50.
- `/file?path=` and `/thumb?path=&w=`.
- Not-ready: 202 `{building, progress}`.

## Extractor tiers
| Kind | Method | Conf |
|---|---|---|
| Go | go/ast, ImportsOnly | imports exact; same-package calls derived |
| Unity GUID, asmdef, .csproj/package.json refs | deterministic | exact |
| ov ids, tickets touching files (branch diff), markdown links | exact rules | exact |
| TS/TSX | tokenizer + aliases/tsconfig | imports derived; symbols = exports only |
| C#, Python | state-machine scan | symbols derived; `using` namespace-level guess |
| Token mentions, co-change (>=3, lift) | lexical/statistical | guess |
| Binary assets | stat plus DecodeConfig/GLB JSON/WAV header | metadata only |

## Caching
In-memory `atomic.Pointer[Index]`, persisted under `<workspace>/cache/zoom/`. Version key = HEAD + hash of `status --porcelain -z` (polled at most every 2 s, reusing `fingerprintCache`). Per-file key = blob hash from `ls-files -s`, else (size, mtime); only changed files re-extract; edges and aggregates recomputed after any delta. Symbols are lazy per file. Deep Unity YAML is lazy per scene. Reuse `/events` with a `zoom` fingerprint; the client invalidates queries.

## Security rules
1. Same mux as other routes (inherits Host/Origin checks); test foreign Host = 403.
2. Path must be in the tracked-file set or an `extra_roots` allowlist set; deny `.git`, `.env`, `*.pem`, `*.key`.
3. Clean, `FromSlash`, EvalSymlinks, and containment check against the EvalSymlinks'd root (case-fold on Windows); reject `\\?\`, `:` streams, reserved device names.
4. nosniff, `CSP: sandbox`, Content-Type from an extension map; svg only as image; html/js as text/plain; unknown = octet-stream attachment.
5. Text is capped at 256 KiB with `truncated`; thumbs are PNG/JPEG/GIF only, JPEG-cached by hash(path,mtime,size,w), concurrency 2; WebP/PSD/TGA show an icon.
6. Failures degrade to a placeholder and are not cached beyond seconds.
