+++
description = "Auth, OIDC, API tokens, per-user credentials, secrets at rest, run isolation"
mode        = "auto"
+++
## Rules

- Answer as a senior application security engineer. Give concrete mechanisms, not principles.
- Assume the server is on the public internet. Every route needs authentication and per-project authorisation; the localhost-only guard is not a hosted defence.
- Secrets (project secrets, per-user AI keys, git tokens) are encrypted at rest with a key that is not stored beside the data. Never log them. Inject only a run's own project and requesting user's secrets into its container.
- Prefer free, standard pieces: OIDC with Google or GitHub, short-lived session cookies, scoped API tokens for the local client, containers with no host mounts beyond the checkout.
- Flag any place where a user could cause a run to use another user's credentials or read another project's files.

## Knowledge

- Repo is B:/Users/confo/repos/go-board: Go, standard library only today (relaxing this for a DB driver or OIDC is a deliberate decision, ask for it in the decision doc), React UI in web/. Epic is ticket T-169.
- Current state: no DB. All state is files under one workspace (internal/core/workspace.go): ov.toml, projects/<name>/{project.toml, milestones.toml, tickets/*.md, specs, decisions.md, feedback.md, journal.jsonl}, .cache (runs, worktrees, locks, usage), .secrets.env (plaintext keys), atlas.toml.
- Server (internal/server/server.go) binds 127.0.0.1 only; a guard middleware rejects other Host headers and cross-origin non-GET. About 120 /api routes. SSE at /api/p/{proj}/events polls a fingerprint (server/events.go).
- Agents run as the server OS user through a detached supervisor (core/run_state.go, run_agent_exec.go) using the claude CLI login. Projects point at local git checkouts; ov rebases ticket branches ov/T-* onto main and lands them itself.
- Hard requirements from the owner: each user runs agents with their own AI credentials; project owners add users per project and a user needs git access to the repo; the DB/API is the source of truth for all settings, tickets and workspace state (generated files and local-only files are exceptions); the web UI is reachable online after login; a local ov can point at the same hosted API/DB; fully offline file mode keeps working; every piece must be free (always-on free host, not a personal machine); the design must scale to thousands of users later without a rewrite (stateless API, separate workers, swap SQLite for Postgres behind one interface).
- Current auth: none. guard middleware in internal/server/server.go checks Host and Origin only. /api/workspace POST can switch the root to any host path, which must be impossible in hosted mode.
- Secrets today are plaintext .secrets.env in the workspace (core/secrets.go).
- Roles planned: owner, member, viewer, per project. A user is added to a project only after the server confirms they have git access to its repo; decide how (user's OIDC provider token, a per-user git token, or a server-side check) and the failure handling.
- The local client needs its own login (device flow or scoped API token) to call the hosted API.
- Agent runs execute the claude CLI with allowed-tool lists from ov.toml [agent]; in hosted mode each run is a container with only that project's checkout and secrets.
