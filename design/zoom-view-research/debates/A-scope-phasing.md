# Debate A: Scope and Phasing

Participants: 01 (information architect), 09 (Unity assets), 10 (code intelligence), 16 (product skeptic). Chair: neutral. Inputs also from 07 (Go indexer) and 15 (QA).

## Opening statements

**16 (skeptic):** "Any project" is a form, not a job. Leaf detail is where value lives and leaves share nothing: symbol and callers, mesh or waveform, prose. A universal viewer is a file tree with extra steps. Ship one go-board slice (repo > dir > file > symbol, overlays for health/churn/tickets, related = ov's own links), plain SVG, and extract the shared schema only when a second kind forces it. Zero config, no pixi.

**01 (architect):** One containment tree plus typed edges. Tree gives zoom its geometry, edges give "related". `Node{id,kind,name,parent,attrs,weight,facets}`, `Edge{from,to,rel,confidence}`, `kind` picks the leaf renderer. Levels are kind-tier plus pixel size, never tree depth, and a synthetic `domain` layer (per-project config, default top-level dirs) makes the top of every project a semantic partition. Without this, lumb at depth 9 and novel-notes at depth 2 can't share zoom behaviour.

**09 (Unity):** lumb is not a code repo. Ch1.unity is 20.5 MB with 32,868 GameObjects, generated from JSON that lives in the ov workspace (world.json, modules.json, StreamingWorld.json). The real hierarchy is chapter > zone > module, and the best world-level visual is a 2D minimap from module x,z. Relations are `.meta` GUIDs and filename conventions. Never one node per GameObject. A code-shaped tree shows lumb as 921 .cs files and a wall of opaque blobs.

**10 (code):** The folder is the only universal unit. Assembly, package and csproj are labelled folders found by marker files (go.mod, package.json, .asmdef, .csproj). Regex extractors with honest edge kinds (`import|namespace|reference|guid`), aggregated upward so one edge table serves every zoom. CommunityAPI is one csproj with 833 files; HiveWeb's `sdk/*.gen.ts` swamps counts unless flagged generated.

## Rebuttals

**16 to 01:** Your closed edge vocabulary has 13 relations and 20 kinds. That is a schema written for projects we have not looked at. Your `domain` layer needs per-project `zoom.toml`: hand-maintained config is the "added friction" the author's memory forbids.
**01 reply:** Fair on the vocabulary: only `parent`, `references`, `touches` and `imports` are needed to ship. But `parent` and `kind` are free; you will invent them on day one anyway, and 07 and 15 already specify them (stable ids, golden JSON, shared Go/TS contract). Retrofitting ids and parent semantics later is the expensive migration. Domain config can be optional: default is top-level dirs, `zoom.toml` only improves it.

**01 to 16:** "Extract the schema when a second kind forces it" means the TS types and the Go JSON get rewritten once go-board's code-shaped model hits C#. Your own phase list says P1 is other code kinds, which need `kind`, `weight` and edge `rel` already.
**16 reply:** Conceded for the wire shape. Id, parent, kind, name, weight, edges is 6 fields, not an ontology. I object to registering kinds, attrs schemas, tiers and a domain engine before one real user has opened the page.

**09 to 16:** Your P2 says lumb only shows code plus ov data and links assets out to the Audio and Concept pages. Then "any project" is false for the author's main project, and the 12-page lumb ticket history shows that is where the pain is.
**16 reply:** The requirement is real, so I accept it, but evidence order matters. Lumb's assets lack extractors that exist today. The cheap honest floor is: lumb assets appear as file nodes sized by bytes, with extension kind and the existing thumbnail/audio URL as leaf. That is "any project" at 5% of the cost. GUID graph and minimap come when someone uses the floor and asks for more.
**09 reply:** Accept the floor, but insist the id scheme and `.meta` pairing are decided now (path ids, `.meta` hidden, guid in attrs), and Library/Temp excluded via `git ls-files`. Otherwise the floor fails on 1917 meta nodes.

**10 to 09:** A Unity scene extractor, GUID map and minimap are four features. The asmdef `references` edge gives lumb its architecture graph for roughly 30 lines and is exact. Do that before YAML.
**09 reply:** Agreed on ordering; asmdef first, scene histogram second (stream, cap, group), minimap last.

**09/10 to 01:** Per-kind extractors are not a plugin framework. One Go function per kind, `Extract(path, src) -> nodes, edges`, failing to file-only nodes (07's point), nothing more.
**01 reply:** Agreed, no registry. A switch on extension is enough until a third caller appears.

**16 to 10:** Folder as universal unit is the one idea here that makes the generic floor cheap. I adopt it. But lexical token-mention edges are a false-positive machine and I do not want them in P0.
**10 reply:** Accept. P0 edges are import (Go via go/parser, TS via regex) plus ov-native edges only; lexical references wait.

## Chair's ruling

**What each side got right.** 16 is right on scope discipline, usage evidence and zero-config. 01, 09 and 10 are right that ids, parent, kind, weight and typed edges cannot be retrofitted cheaply, and that a code-only tree makes lumb unrepresentable. The dispute reduces to how much schema to ship first. The answer is the smallest that keeps "any project" literally true.

### Universal core (ships in Phase 0, never project-specific)
- `Node{id, kind, name, parent, weight, health?, churn?, status?, meta{}}`. Id = `<project>:<kind>/<normalized relative path>[#fragment]`, forward slashes, stable across scans. Exactly one parent (tree). `weight` is the sole layout input (bytes or LOC by default).
- `Edge{from, to, rel, confidence, count}` with initial `rel` set: `imports`, `touches` (ticket to file, from git), `references`. Add more only when a provider needs one.
- `kind` is a plain string; unknown kinds render as a generic file card. Leaf renderer selected by kind via a switch.
- Providers behind one function: `Extract(path, src) -> nodes, edges`, partial results plus `warnings[]`, never a failed build.
- Generic floor provider: `git ls-files` > dir > file, kind by extension, `generated` flag, single-child dir collapse. This alone makes every repo in the test set viewable with zero config.
- Levels: kind-tier plus pixel size, not depth.
- Plain React + SVG/DOM. Pixi deferred until a measured gate fails.

### Per-kind (added only when a phase gate passes)
Go AST and TS import regex (code), C# namespace/using, markdown headings and links, asmdef and `.meta` GUID edges, Unity scene histogram, `modules.json` minimap, audio header duration, optional `zoom.toml` domain overrides and `architecture.toml` layer rules.

### Phases

| Phase | Scope | Exit gate | Kill / freeze |
|---|---|---|---|
| 0 | Core schema (Go + TS shared fixture), generic floor provider, go-board end to end: dir/file/symbol, health/churn colour, ticket-touches related panel, URL by node id. SVG. | All 10 test repos open with zero config, no crash, under 3 s cold index, under 500 drawn nodes. Related panel non-trivial on over 70% of go-board file nodes. Author opens it unprompted twice in 2 weeks. | Over about 10 tickets; floor render janks on go-board or lumb after LOD culling; any project needs config to render. |
| 1 | ov overlays on all projects (tickets, specs, decisions, runs), deep links from Tickets and Runs pages. | A ticket page links to its files in the zoom page and is used. | Nobody follows inbound links in 4 weeks. |
| 2 | Second code kinds: TS imports, C# namespaces, Python regex; markdown headings and links for novel-notes and language-notes. | One extractor fixture each (golden, synthetic); folder-level edges render on HiveWeb and CommunityAPI. | Each kind needs its own leaf viewer to be useful (the generic core carries no weight). |
| 3 | lumb: asmdef graph, `.meta` guid map, scene histogram with grouping, audio and image leaves via existing URLs, then modules.json minimap. | lumb opens in under 10 s warm; chapter/zone grouping answers "what is in Ch1" without per-GameObject nodes. | Cold index over 30 s on lumb with lazy extraction; or no user of the asset lens after 4 weeks. |
| 4 | Optional `zoom.toml` domains, layout polish, evaluate pixi/canvas only if Phase 0-3 telemetry shows over 2k drawn nodes at 30 fps. | Measured benchmark, then explicit dependency approval. | Stay on SVG if the gate holds. |

### Why this honours the user
"Any project from day one in spirit" is delivered by the Phase 0 floor: the schema and ids are universal, and every repo renders as a zoomable tree with no config. Depth per kind arrives only as each kind is used. The cheapest violation of the requirement would be a code-only data shape; the cheapest honouring of it is 6 fields plus a file walker, which is what is ruled in.

Dissent recorded: 01 wanted kind tiers and domain layer in Phase 0 (deferred to Phase 4, defaults to top-level dirs meanwhile); 16 wanted no shared schema (overruled, since 07/15 need one contract file regardless); 09 wanted GUID/minimap earlier (deferred until floor is used).
