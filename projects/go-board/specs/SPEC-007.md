+++
id     = "SPEC-007"
title  = "Snapshot uploads: show Atlas, Quality and Design on the hosted board"
status = "draft"
+++
## Problem
The hosted board has no copy of anyone's code, so Atlas, Quality and Design are hidden there.

## Decisions
- A local `ov` builds each page's data and uploads it. The server only stores and serves it, and never reads a repo.
- **Opt-in per project,** off by default. No source file contents are uploaded (`/health/source` stays local).
- Only the latest snapshot per project and page is kept, outside the Litestream database, because the PC can rebuild it. It counts towards the per-person storage limit of SPEC-006.
- Uploads happen after a ticket lands and on demand. A failed upload never blocks landing.
- Each page shows the commit and time it was built from, and an empty state before the first upload. Snapshots carry a format version, since PC and server builds can differ.
- Read-only on the web.

## Order
1. Upload and storage API, with limits.
2. Quality: health, churn, UX, architecture, cost, QA reports. One saved response per page.
3. Design and audio.
4. Atlas. It answers tree, related and search queries from an in-memory index, so first decide what form of the index to upload, and measure its size against the 8 MB request limit.

## Acceptance
- With upload off, nothing leaves the PC.
- Another user cannot read or write a project's snapshots.
- A hidden page reappears on the hosted board only once it can be served.

## Depends on
A working `ov login` and the isolation work in SPEC-006.
