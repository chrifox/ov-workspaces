# Expert 16: Product skeptic / devil's advocate

## Position in one line
Do not build "the zoom page for any project". Build a **zoomable code-and-work map for projects ov already understands** (Go/C#/TS repos plus ov's own tickets/specs/health/churn), prove it on go-board, and treat game assets, novels and audio as separate, later, per-kind lenses that must each earn their way in.

## What is the real job to be done?
The stated feature is a form ("one page, semantic zoom, everything"). The job is not stated. Candidates, in order of how much ov owner pain they plausibly relieve:

1. **"Where is the thing, and what does it touch?"** Orientation for the human (and for Workers) in a repo they did not write this week. ov's whole premise is that AI writes the code and the human reviews. The human's scarce resource is a mental model of codebases they no longer type in. A map restores that.
2. **"Where should the next ticket go / where is the risk?"** Overlay of health, churn, open tickets and active runs on the structure. This is the only job that is native to ov; no generic file explorer does it.
3. **"What did that ticket/run change, in context?"** Review aid.

"Contains everything" is not a job. It is a completeness aspiration, and completeness is the enemy of the first two jobs. A map that shows everything at every level is a different product from a map that answers "what is risky and what is related".

## Who is it for?
One person, the author, across ~10 repos. So the honest test is: **will the author open this instead of an existing page weekly?** Existing pages already cover treemap-of-health (HealthPage), churn (ChurnPage), concept/audio/UX/QA for lumb. The zoom page competes with those. If it only re-renders their data in a new frame it will be admired once and then ignored.

## Is "any project" a trap?
Yes, with high confidence. Reasons:

- Universal viewers converge on a lowest-common-denominator node: `{id, label, kind, children, links}`. That model is fine, but it carries no meaning. A zoomed Unity prefab, a Swedish vocab note and a .NET controller have nothing in common at the leaf. Leaf-level detail is exactly where value lives, and exactly where generic breaks. You end up with a file tree with extra steps.
- Every project kind in the test set already has a *different* best leaf: code leaf = symbol + source + callers; asset leaf = the asset itself (mesh, audio waveform, image); prose leaf = the text. Rendering these requires per-kind viewers anyway. "One page" then means one shell hosting N bespoke viewers, which is a router with a zoom animation.
- Relationships are the actual hard problem ("a second UI element shows all RELATED items"). For code, relations are extractable (imports, calls) but ov's codemap only does symbol extraction, not a call graph. For assets, relations are conventions (names, folders, scene references) that need per-project parsers. For novel notes there are none unless someone writes wiki-links. A related panel that is empty for half the projects reads as broken.
- The test set (lumb, novel-notes, language-notes) is a tell: it is the author's life, not a user base. Optimising for "everything" is optimising for the author's anxiety about coverage, not for a recurring task.
- Maintenance cost: each project kind adds an extractor, a layout, a leaf renderer, tests. ov's own rule (small files, health guard, every behaviour tested, stdlib-only, no added friction) makes this multiplicative. Note the pixi.js question is secondary: pixi is a new dependency, which requires explicit approval and fights the "dependency-free" priority 4.

## Smallest slice that proves value
**One project (go-board), one structure (repo -> top dir -> package/folder -> file -> symbol), one overlay set, one related panel, plain React/SVG/CSS (no pixi).**

Concretely:
- Levels: workspace projects -> project -> dir -> file -> symbol. Data: `internal/codemap` already yields symbols from `git ls-files`; `web/src/lib/treemap.ts` already lays out squarified rectangles.
- Zoom = animated viewBox/CSS-transform into the clicked rect plus level-of-detail swap (labels at depth N, children at N+1). Cap rendered nodes (~500) by culling below a pixel threshold. This is plain DOM/SVG territory; no GPU needed.
- Colour by an ov signal, switchable: health score, churn, "has open ticket", "touched by active run".
- Related panel v0 is **not call graph**. It is ov's existing links: tickets whose file scope matches this node, specs that mention it, decisions, recent commits, co-changed files (from churn history). All already exist as data. This is the differentiator and it costs almost no new extraction.
- Deep-linkable URL per node (`/p/:project/map/<path>`) so Tickets and Runs can link in. Without inbound links from where work already happens, nobody will arrive.

Success test (decide before building): the author uses it to answer "which files does T-xxx's scope hit and how healthy are they" or "what should I ticket next" in under 30 seconds, unprompted, at least once a week for a month.

## Phasing (MVP per project kind)
- **P0 (go-board)**: as above. Go + TS (web/) files, tickets/specs/health/churn as overlays and relations.
- **P1 (other code kinds)**: C# and TS repos (HiveWeb, HiveTickets, CommunityAPI, kitchen-assistant). codemap already reads C#; TS symbol extraction is the main new work. Same shell, same overlays. Python (unity-tools) by regex symbol extraction only if wanted.
- **P2 (lumb)**: only the code half plus ov data. Do **not** attempt scene/prefab/model parsing. For assets, show them as files with thumbnails/links to existing Audio/Concept pages. Existing lumb pages are the per-kind lenses; the map links to them rather than replacing them.
- **P3 (prose repos)**: markdown headings as symbols, file tree as structure. Cheap, but treat it as a bonus; value is doubtful for notes the author reads in another editor.
- **Never (until asked by evidence)**: Unity YAML graph, Blender/Tripo model viewers, audio waveforms in the map, pixi.js/WebGL.

Phase gate: do not start P(n+1) until the P(n) success test passes.

## What ov data to lean on first
1. Tickets + their file scope (already used for run overlap/blocking, per D-003 notes): node -> tickets. Highest-signal relation.
2. Health scores per file (internal/health): colour and "worse than before" badges.
3. Churn: size/heat and co-change relations.
4. Specs and decisions: text match on file paths and symbol names.
5. Runs/reviews: "being touched right now" pulse. Cheap, feels alive.
Only after these, codemap symbols and imports.

## Constraints the feature must respect (from memory and VISION)
- **No added friction / no human review work**: the page must be zero-config. No tagging, no manifest files per project, no "map.toml" to hand-maintain. If a project kind needs configuration to render, that kind is out. It must also never become a ticket-type or a review gate.
- **Token conservation**: do not feed the map to agents as extra context by default. If it ever generates a summary for a Worker, that is a separate ticket with measured savings, not a free side effect.
- **Small files / health guard**: a zoom engine tends to become one 800-line component. Budget it as a lib (pure layout/LOD functions, unit tested) plus tiny presentational components from day one.
- **Stdlib-only, local-only**: server work is just one JSON endpoint returning a pre-aggregated tree; do not stream the whole repo. Cache by git HEAD.
- Never start dev servers (so no visual QA by running; tests must be pure-function tests on layout/LOD).

## Kill criteria
Kill or freeze the feature if any is true:
1. After P0 ships, the author does not open it unprompted in 4 weeks (usage is checkable from `ov serve` request logs if added cheaply, or by simply asking).
2. Related panel is empty or obvious (just the folder listing) on more than ~30% of nodes in go-board.
3. P0 takes more than ~10 tickets or any file in it exceeds the health threshold repeatedly, signalling the model is fighting the codebase's rules.
4. Rendering stays janky at go-board scale (a few hundred files, a few thousand symbols) after LOD culling. If go-board janks, lumb (tens of thousands of assets) will be unusable and the "any project" promise is dead.
5. Each new project kind needs a bespoke extractor plus a bespoke leaf viewer, i.e. the generic core carries none of the weight.

## Where I disagree with the obvious answer
The obvious answer is "define a universal node schema and a plugin per project kind, then pick pixi for performance". I say: write **no universal schema yet**. Ship a code-specific tree; extract the generic schema only after a second kind (C#, then lumb) forces the shared shape. Premature generality is how this becomes the mediocre-at-everything viewer. And choose React + SVG first; the performance problem is unproven, and pixi costs a dependency approval, a canvas a11y gap (the project requires keyboard/ARIA), and testability.
