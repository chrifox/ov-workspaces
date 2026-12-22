+++
id     = "SPEC-009"
title  = "ov download and web Run button: the full workflow from the hosted board"
status = "draft"
+++
## Problem
The full workflow (worktrees, checks, review, starting agents from the board) needs `ov` on the person's PC. The source repo is private, and the hosted board has no way to start anything.

## Decisions
- **Download:** signed-in people get a built `ov` for Windows, macOS or Linux from the board. CI builds them. No source is shared. They also need git and Claude Code.
- **Tickets live on the hosted board by default.** Local storage is an opt-in per project (SPEC-010); without it, a logged out or offline `ov` creates and changes no tickets.
- **Run button:** the board records a request (ticket and role only). Their `ov`, while running, picks it up, starts the agent locally and reports status and a log tail back.
- The server never sends commands, paths or agent settings. Those come from the person's PC.
- Running requests from the board is off until turned on on that PC, and one person's requests only ever reach their own machines.
- The board shows whether their `ov` is connected; without it the Run button is disabled and says why.
- Run and agent controls return to the hosted board only for this.

## Acceptance
- A downloaded `ov` that is logged out, or offline, changes no tickets of a project without local storage.
- A person with no repo access downloads `ov`, logs in and completes a ticket.
- Pressing Run on the board starts a Worker on their PC and shows its progress.
- A request for another user's project is refused, and a PC with the option off ignores requests.

## Depends on
SPEC-006, including the local settings overlay.
