+++
id     = "SPEC-005"
title  = "Work at scale: journal, work index, work-to-output links and the Atlas work lens"
status = "accepted"
+++
## Problem
go-board must stay understandable and fast at about 2,000 tickets per project (about 10 major milestones, sometimes many small ones) with several projects side by side. Today it does not:

- lumb has 740 tickets after 3 weeks: 239 in `tickets/` (233 closed) and 501 in `archive/`. In Atlas tickets mode the "N closed" history hex cannot be clicked (AtlasPage.tsx ignores kind `history`), hides about 99% of the work, and its count misses `archive/`.
- `closed` often means the author did the work by hand, so output links cannot rely on ov landings. 480 of 1,176 lumb commits are prefixed `T-nnn: `.
- Zone nodes in lumb `atlas.toml` declare no files and 88 of 239 live tickets have empty `files`, so file globs cannot place them.
- `p.Tickets()` is called from 18 files. `ticket_list.go` and the atlas source loader parse every ticket per request. `atlas.Version` hashes every ticket, so one status change rebuilds the whole Atlas.
- Agents write through separate `ov` processes, so in-process cache invalidation alone cannot work.
- Every ticket mutation already passes through `Project.edit` (internal/core/ticket.go, 45 call sites). Each closure returns a description string that is discarded.

## Goals
The Atlas is a zoomable view of the output. Work (tickets) and output (atlas nodes) are linked first class, with relationships and progress visible at every level. The design keeps seams for a later hosted, multi-user database without building it now.

## Decisions

### D1 Versions
Work version = journal sequence number. Output version = git state plus `atlas.toml`. They are joined at query time. Tickets leave `atlas.Version`: a ticket change must never rebuild the output index.

### D2 Journal
A journal, not event sourcing: the ticket document stays the source of truth.

- File: `projects/<p>/journal.jsonl` in the workspace, append only, one JSON object per line, written under the existing workspace lock inside `Project.edit` (and ticket creation).
- Event: `{seq, at, actor{kind, id, run}, ticket, type, from, to, note, files[]}`. `actor.kind` is `human`, `agent` or `system`; agent identity and run id come from the run environment. `type` is `created`, `status`, `field`, `landed` or `observed`. `note` carries the description string the edit closure already returns.
- Derived from the journal and git, never typed by anyone: `done_at`, outcome (`landed`, `by hand`, `dropped`), commit SHAs, touched files.
- Hand edits to ticket files bypass the journal. A reconcile scan detects them and appends `observed` events.
- `ov clean` archives both done and closed tickets after 7 days. Whether a ticket sits in `tickets/` or `archive/` stops carrying meaning.
- A backfill command builds the journal for existing projects from commits prefixed with a ticket id, the usage ledger and file mtimes. It is idempotent.

### D3 Work index
New package `internal/workindex`, one in-memory index per project over live and archived tickets.

- Holds: summary rows, dependency graph in both directions, blocked reasons (drafts included), lineage, placement, roll-ups per node and per milestone.
- Version check is one `stat` of the journal. The reconcile scan runs at most every 5 s while clients are connected and re-parses only files whose size or mtime changed.
- Snapshot at `.cache/index/<p>.json` with a format version. A mismatching version is discarded and rebuilt. CLI processes load the snapshot and replay the journal tail.
- The ticket list, dashboard, SSE fingerprint and core `Index` read from it.

### D4 Links between work and output
Two new optional ticket frontmatter fields:

- `node = ["slug-or-path-id"]`: explicit placement. Unknown ids warn and never block.
- `parent = "T-123"`: lineage only. It must never gate anything: not `BlockedBy`, the milestone gate, overlap checks, sequence checks or release.

Placement precedence, first match wins, and the source of every link is shown:

1. `node`.
2. Files changed by commits whose subject starts with `<ticket id>: `, filtered by the project's ignore and generated rules.
3. `files` globs.
4. An "Unplaced" hex at the root.

A broad ticket is no longer dropped: it attaches at the lowest common ancestor of its files. Overseer and planner prompts list the declared node ids and set `--node` at creation. An empty value never blocks.

### D5 Atlas work lens
Tickets mode becomes a Work lens on the one output tree and the one camera. The mode switch stays. Removed: the separate tickets tree, the `TicketChildren` nearest-ancestor fallback and `from`, `broad` and `broadScopeShare`, the `FacetWork` hack, and the history click-ignore.

- Amended 2026-12-12 after the author used it: Tickets mode shows ONLY tickets (and group hexes past the budget). It never shows output nodes (directories, files, zones). Atlas mode is the product and its proofs; Tickets mode is the work, for developers. The features a ticket touches appear in the related panel by display name, never as paths, ids or code symbols.
- A ticket hex border colour shows the ticket type (the `change` field: feat, fix, breaking; default fix), not its status. Status shows only in the pill. A blocked ticket gets a small marker, not a border colour.
- Output nodes in Atlas mode keep their progress ring (finished, in flight, ready, blocked, draft), running pulse and needs-you count, rolled up from the subtree.
- Budget: at most 30 work hexes per layer. Past it, group by status bucket (Needs you, Running, Ready, Blocked, Draft, Finished), then by milestone, then by recency pages. Group hexes are drillable and addressed in the URL, and always show their count.
- The Finished group is the history drill. It includes the archive, newest first by `done_at`.
- Edges: none at rest. Focusing a ticket draws its dependencies, at most 12, aggregated onto group hexes. A hidden endpoint is lifted to its visible ancestor.
- Order inside a bucket: topological, then id.
- The docked ticket list stays the dense, always complete view: virtualised and grouped by milestone.

API:

- `GET /api/p/{p}/work?node=&milestone=&status=&label=&q=&cursor=&limit=` returns rows plus facet counts. ETag = work version.
- `GET /api/p/{p}/work/graph?focus=T-1` returns one hop in and out.
- The atlas tree accepts `lens=work` and returns per node `work{draft, ready, active, review, waiting, blocked, human, done, closed, total}`.

### D6 Milestones
Milestones stay flat. They gain roll-ups and are a grouping key.

## Rejected
- Event sourcing: the ticket file must stay hand-editable and the source of truth.
- Far, mid and near semantic zoom: zoom depth already means output hierarchy; a second meaning confuses.
- Epics or nested milestones: flat milestones plus node roll-ups already give the hierarchy.
- Typed relations: `deps` and `parent` cover the need; more types add required thinking.
- Drag to reparent: placement is derived or one field; dragging invites accidents.
- Estimates: nobody maintains them and nothing reads them.
- Required fields: ov changes must never add blockers or human review work.
- Placing tickets by `files` globs alone: zones declare no files and many tickets have none.
- Links from ov landings only: most lumb work was done by hand and closed.
- In-process invalidation only: agents write from separate processes.

## Later phases (not part of this spec's tickets)
- A `TicketStore` interface with a file adapter, a revision per ticket with `If-Match` optimistic concurrency, and SSE driven by the journal.
- A workspace-level overview across projects.
- A hosted Postgres adapter: one driver behind a `hosted` build tag so the local binary stays standard library only. That change updates the VISION.md "Not goals: hosted" line and folds into the existing draft T-169.

Keep the seams for these now: callers read through the work index, not ticket files, and versions are opaque values.

## Performance budgets
On a generated fixture of 2,000 tickets in each of 3 projects:

| Measure | Budget |
| --- | --- |
| Cold index build | under 300 ms |
| Start from snapshot | under 30 ms |
| Ticket parses on a warm request | 0 |
| Version check | 1 stat |
| Reconcile scan | under 20 ms |
| `/work` page of 50 rows, server side | under 5 ms |
| Atlas tree with work lens | under 10 ms |
| Output index rebuilds on a ticket status change | 0 |
| Work hexes per layer | 30 or fewer |
| Focus edges | 12 or fewer |
| Status change visible in the UI | under 500 ms |
| Index memory per project | under 5 MB |

Verification:

- A fixture generator builds the workspace under `t.TempDir()`.
- Tests assert counters (ticket parse calls, output index Build calls, stats, hex counts, edge counts), never wall clock time. No wall-clock assertions in CI.
- `testing.B` benchmarks cover the timed budgets and are run by hand.
- A Vitest test asserts the DOM cap (hexes and edges rendered).

## Risks
- Hand edits bypass the journal. Mitigation: the reconcile scan writes `observed` events.
- Commit-derived links are noisy (Unity `.meta` files, generated scenes). Mitigation: filter with the ignore and generated rules and show the provenance of each link.
- Wide refactors hit the health guard. Mitigation: new code goes in new small packages and files; call sites stay thin.
- A worker changes the snapshot format while the author's `ov` is serving. Mitigation: the snapshot carries a format version and is discarded on mismatch.
- Grouping hides tickets. Mitigation: group hexes always show counts and the docked list is always complete.

## Docs to update in the same changes
- `docs/tickets.md`, `docs/cli.md` and `docs/web-ui.md` with each change that touches what they describe.
- `design/zoom-view-proposal.md` (in the ov workspace root, outside the repo): mark it superseded by this spec when the work lens lands.
- The VISION.md "Not goals: hosted" line belongs to the later hosted phase. Do not change it in these tickets.

## Rules for every ticket under this spec
- Go stays standard library only.
- Never run `go install`, `ov serve` or `ov dev`. Tests create their own workspace under `t.TempDir()`.
- No behaviour change may add a blocker or a required step for the human.

## Feedback
pass: go ahead
