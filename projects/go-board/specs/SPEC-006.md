+++
id     = "SPEC-006"
title  = "Invite-only sharing: invited people use the hosted board with their own projects"
status = "accepted"
+++
## Problem
The hosted board at https://go-board.duckdns.org admits only the IDs in `OV_OPERATORS`. The owner wants to invite people who use it for their own projects and see only their own data.

## What an invited person does
1. Gets an invite (their GitHub username).
2. Signs in with GitHub.
3. Creates a project on the board and becomes its owner.
4. Connects Claude Code to the board (SPEC-008, the default), or downloads `ov` for the full workflow (SPEC-009). Agents, code and their Claude login stay on their PC.

## Decisions
- **Invites:** an operator-only People page takes a GitHub username, resolves it to the numeric ID and stores the ID. No SSH needed. A refused sign-in shows a readable page.
- **Removing someone:** disables the user and revokes their sessions and tokens at once. Their projects are kept until the owner deletes them.
- **Creating a project:** an exclusive insert plus the owner membership in one transaction. A taken name returns 409; `_workspace` is reserved. `CreateProject` is `INSERT OR IGNORE` today, so it must not be reused for this.
- **Git access:** a creator is verified on their own project. This amends the git-access criterion of T-169.
- **The owner's view:** the board and `ov` list only projects the signed-in person is a member of, operators included. Imported projects get owner memberships.
- **Local settings:** agent commands, repo paths and every other setting that runs a command or names a local path come from the person's own PC, never from the server.
- **Limits:** 5 projects and 100 MB stored per person. Operators have no limits.
- **Privacy:** the invite says the person running the server can read their data.

## Isolation gaps to close first
- `AutopilotLoop` and other loops over `ProjectNames()` would act on every project the server returns. For an operator after `ov login` that includes invitees' projects, on the operator's PC.
- A local `ov` reads `ov.toml` from the `_workspace` scope, which answers 403 to anyone who is not an operator. It has to be per person.
- A project owner writes settings and the hosted server runs git in `p.Repo` (`internal/server/settings.go`). The hosted server must never read or run anything at a path taken from project settings.
- Check every allowed hosted route with two users: read, write, stream and project list.

## Build order
Every landed ticket deploys, so sign-in for invitees comes last.
1. Import the owner's board (it replaces the database, so it must precede any invite).
2. Isolation gaps and two-user tests.
3. Local settings overlay (T-169 finding 13) and a real `ov login` run by a non-operator.
4. Project creation and limits.
5. Sign-in button (T-201) and refused page.
6. People page, which is what lets invitees in.

## Acceptance
- A test with two users proves neither can read, write, list or stream the other's project on any hosted route.
- A person who is not invited is refused; a removed person is refused on their next request.
- Creating a project with an existing name changes nothing.
- A local `ov` never runs a command or uses a repo path received from the server.
- A non-operator completes `ov login`, creates a ticket and runs a Worker on it.

## Out of scope
Sharing one project between people, open sign-up, hosted agent runs, billing. Moving or editing existing tickets from the web stays as it is today.

## Feedback
pass: go ahead
