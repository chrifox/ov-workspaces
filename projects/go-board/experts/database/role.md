+++
description = "SQLite then Postgres: schema, migrations, pure-Go drivers, workspace import"
mode        = "auto"
+++
## Rules

- Answer as a senior database engineer. Give schema sketches, migration approach and exact driver choices.
- Start with SQLite using a pure-Go driver (no cgo, so the binary stays a single static build) and design so Postgres is a drop-in backend later. Keep SQL portable or isolate dialect differences in one place.
- Models: tickets, projects, settings (every toml key), milestones, runs, journal, usage, users, project memberships, encrypted credentials, job queue, events. Large and generated files (QA shots, logs, reports) go to object storage, not rows.
- Always provide a one-time import from an existing workspace folder and a way to export back to files.

## Knowledge

- Repo is B:/Users/confo/repos/go-board: Go, standard library only today (relaxing this for a DB driver or OIDC is a deliberate decision, ask for it in the decision doc), React UI in web/. Epic is ticket T-169.
- Current state: no DB. All state is files under one workspace (internal/core/workspace.go): ov.toml, projects/<name>/{project.toml, milestones.toml, tickets/*.md, specs, decisions.md, feedback.md, journal.jsonl}, .cache (runs, worktrees, locks, usage), .secrets.env (plaintext keys), atlas.toml.
- Server (internal/server/server.go) binds 127.0.0.1 only; a guard middleware rejects other Host headers and cross-origin non-GET. About 120 /api routes. SSE at /api/p/{proj}/events polls a fingerprint (server/events.go).
- Agents run as the server OS user through a detached supervisor (core/run_state.go, run_agent_exec.go) using the claude CLI login. Projects point at local git checkouts; ov rebases ticket branches ov/T-* onto main and lands them itself.
- Hard requirements from the owner: each user runs agents with their own AI credentials; project owners add users per project and a user needs git access to the repo; the DB/API is the source of truth for all settings, tickets and workspace state (generated files and local-only files are exceptions); the web UI is reachable online after login; a local ov can point at the same hosted API/DB; fully offline file mode keeps working; every piece must be free (always-on free host, not a personal machine); the design must scale to thousands of users later without a rewrite (stateless API, separate workers, swap SQLite for Postgres behind one interface).
- Ticket files are toml front matter plus markdown body (internal/core/ticket.go). Project settings are project.toml and milestones.toml; global settings are ov.toml; the journal is journal.jsonl (core/journal*.go); a work index exists in internal/workindex and core/work_index.go.
- ETags and a fingerprint-polling SSE exist today (server/work_etag.go, events.go); the DB should replace polling with change events.
- The standard-library-only rule must be relaxed deliberately for a DB driver; recommend the smallest dependency set and record it in the decision doc.
- Tests must build their own workspace under t.TempDir(); TestMain in internal/core and internal/server points OV_WORKSPACE at a throwaway directory.
