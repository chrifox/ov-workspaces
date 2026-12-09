# Expert 15: Test / QA Lead — Zoom page

## Facts from the repo
- Web tests: Vitest + jsdom + Testing Library, co-located (`*.helpers.test.ts` next to `*.helpers.ts`). The pure-logic pattern is already proven: `web/src/lib/treemap.ts` + `treemap.test.ts` tests squarify via invariants (area sums, cells inside bounds, empty input), not pixels.
- Go: `internal/codemap` has one test (C# symbols), no `testdata/`. No golden-file convention exists yet.
- `webqa/runner` (Node, `.mjs`, own tests) and `qa/scenarios/*.mjs` drive a real browser. Those are the only layer that can see WebGL, and agents must never start them. So they are the author's/QA's tool, not mine.
- jsdom has no WebGL, no canvas 2D (getContext returns null/not-implemented), no layout (all `getBoundingClientRect` = 0), no ResizeObserver by default.

## Core position
Anything that is not "pixels on screen" must be a pure function over plain data. Draw the line hard: **model -> layout -> camera -> view**. Only the last is untested by Vitest.

### Pure modules (all unit-tested, no React, no DOM)
1. `buildGraph(extractorOutputs) -> ZoomGraph` (Go side ideally; see below). Nodes `{id, parentId, kind, label, weight}`, edges `{from,to,type}`. Invariants as tests: unique ids, every parent exists, no parent cycles, every edge endpoint exists, single root, ids stable across runs.
2. `layout(graph, focusId, viewport) -> Placed[]`. Reuse `squarify`. Property tests: children inside parent rect, no sibling overlap, areas proportional to weight, same input -> deep-equal output.
3. `camera.ts`: `zoomAt(cam, pointer, factor)`, `fitRect(rect, viewport, padding)`, `levelForScale(scale)`, `lodFor(rect)`. Test: zoom-at-pointer keeps the world point under the cursor fixed (within 1e-9), clamp min/max, fit then inverse round-trips, level thresholds have hysteresis (no flicker at the boundary: scale 7.99 -> 8.01 -> 7.99 must not toggle twice).
4. `related(graph, id) -> Group[]` for the second UI: ancestors, siblings, children, edge neighbours, grouped by edge type, sorted deterministically, capped with a count ("+37 more"). Test cap/sort/empty.
5. `urlState.ts`: `parse(search) <-> serialize(state)`. Test round-trip, garbage input falls back to root, deleted node id falls back to nearest existing ancestor (store the path, not just the id), encoded characters in Windows paths.
6. Hit-testing `pick(placed, point) -> id | null` as a pure function. This matters most for pixi: do NOT rely on pixi's event system for logic; compute picks yourself.

### Renderer choice and testability (the honest part)
- **Plain React DOM/SVG with CSS transforms**: best testability. Testing Library can assert aria roles, focus order, "click related item -> URL changes -> breadcrumb updates" in jsdom. a11y is a repo requirement and only works natively here. Cap visible nodes (~1-2k) via LOD culling, which is itself a pure, testable function.
- **pixi.js**: hurts testability the most. It is a new dependency (needs explicit approval), cannot initialise in jsdom (needs WebGL/canvas), and keyboard/screen-reader access means building a parallel DOM mirror, which doubles the surface to test. If chosen, the renderer must be a thin adapter (`render(placed[], camera)`) behind an interface, with a fake recording renderer in tests; logic tests then run in jsdom against the fake. Still, every real bug (z-order, text blur, texture memory, resize) is only visible to the author.
- **Canvas 2D**: middle. Can draw from the same pure `Placed[]`; a11y mirror still needed; jsdom needs `vitest-canvas-mock` (new dev-dep) or a stub.
My vote for testability: React + SVG/DOM first. Move to canvas only when a measured node-count threshold is hit, and the pure layer makes that swap cheap.

### Extractors: golden files
Extractors turn a repo or workspace into graph JSON. They are the biggest regression risk because every project type is different and real repos change daily.
- Put extractors in Go (`internal/zoom/...`), stdlib only. Tests use `t.TempDir()` to build a tiny synthetic tree per project type, run the extractor, and compare to `testdata/<type>.golden.json` (`-update` flag rewrites it; standard stdlib pattern with `flag.Bool`).
- Do NOT run extractors against the real repos in tests: non-deterministic, slow, leaks personal data into fixtures. Synthetic fixtures only (a few KB each, written by the test itself or checked into `testdata/`).
- Fixtures, one per project type, each ~10-30 files: (a) Go+React repo with tickets/specs, (b) Unity project (`Assets/`, `.asmdef`, `.unity`, `.prefab`, `.meta` GUID refs, a `.fbx` stub, `.wav`), (c) Python package, (d) TS monorepo (`apps/`, `packages/`), (e) .NET solution (`.sln`, `.csproj`), (f) markdown-only notes repo (headings as hierarchy), (g) ov management data (tickets, milestones, decisions, runs). Plus pathological ones: empty repo, one huge flat folder (5k files, assert a cap/grouping rule), binary files, symlink loop, non-UTF8 file, Windows backslash paths and `\r\n`, a file name with spaces/unicode, a malformed `.meta`.
- **Determinism requirements** (enforce by test: run twice, `bytes.Equal`): sort all slices explicitly (Go map iteration is random, `git ls-files` order depends on locale), ids derived from the normalised relative path (forward slashes) or content, never from counters or map order; no timestamps, absolute paths, or `time.Now()` in the graph (put `generatedAt` in an envelope outside the hashed body); floats rounded or kept out of the graph (layout is client-side); normalise CRLF before parsing. Run the golden test on CI for Windows and Linux, the likeliest source of drift is path separators.
- Add a schema/version field and a test that the Go JSON shape matches the TS type (generate a fixture JSON in Go, commit it, and have a Vitest test load the same file through `buildGraph`/validator: one shared contract file, two consumers).
- Extractors must degrade, not fail: a test per extractor with a corrupt input asserts partial graph plus a `warnings[]` entry, not an error.

### Health-guard consequences
Keep each pure module under ~100 lines, one concern each, `Name.helpers.ts` + `Name.helpers.test.ts`. Table-driven tests in Go and `it.each` in Vitest keep test files simple. Avoid a god `useZoom` hook; split `useCamera`, `useZoomUrl`, `useRelated`, each a thin wrapper over a pure function, tested with `renderHook` (precedent: `Drawer.hooks.test.ts`).

### What stays manual (author's playtest)
Feel of zoom (inertia, wheel vs trackpad pinch, easing); semantic-level transitions looking right (cross-fade, label pop-in); readability of text at each LOD; performance on lumb (tens of thousands of Assets); GPU/memory; touch/pinch; overall "does the whole project feel like one page". Provide a dev-only `?debug=1` overlay (node count, drawn count, frame ms) so the author can judge performance without tooling. Per memory, do not write playtest tickets; just list these in the PR description.
One cheap automated bridge: a `qa/scenarios/zoom.mjs` scenario (author-run) that loads the page, asserts a node count > 0, deep-links `?focus=...`, and screenshots at three zoom levels. Written, not run, by agents.

### Performance budgets as tests (pure)
Layout of 20k nodes under a budget in Vitest (loose threshold, e.g. 200 ms; assert complexity not wall-clock where possible, e.g. count visited nodes with culling is < N). Flaky wall-clock tests are worse than none, so prefer counting.

## Risks
1. Extractor drift: real repos change; if goldens are generated from real repos they churn constantly, and if from synthetic ones they miss real shapes. Mitigation: synthetic fixtures plus a manual "extract all 10 projects, report warnings and counts" smoke command that the author runs.
2. Renderer-coupled logic: if picking, culling, or LOD live inside pixi display objects or React effects, 90% of the feature becomes untestable.

## Where another expert will go wrong
The graphics/performance expert will treat pixi's speed as decisive and ignore that a canvas renderer discards DOM a11y, jsdom testing and the repo's a11y mandate; also expect someone to suggest golden tests against live repos.
