+++
id     = "SPEC-008"
title  = "Claude Code connector: use the hosted board without installing ov"
status = "draft"
+++
## Problem
Some invited people will not install `ov`. They should still be able to use the board with their own Claude Code on their own repo. This is the default way in; the `ov` download (SPEC-009) is for the full workflow.

## What a person does
1. Signs in, creates a project and copies one `claude mcp add` command from the board.
2. Runs Claude Code in their repo and asks it to work on a ticket. They start it themselves.

## Decisions
- The board serves an MCP endpoint over HTTP, written with the standard library.
- **Tools:** list and read tickets, create a ticket, set status, add a note, read specs and docs. No tool runs anything on the server or returns settings.
- **Auth:** a personal token in a header. Each tool call checks project membership itself. The endpoint must sit behind the auth middleware, which today only guards `/api/`.
- A person can see and revoke their tokens (T-169 finding 9) before this ships to others.
- Claude's login and the code stay on their PC. Worktrees, checks, automatic review and a Run button are not part of this.

## Acceptance
- A request without a valid token is refused; a revoked token stops working at once.
- A token cannot reach another user's project through any tool.
- From a machine without `ov`, Claude Code adds the server, reads a ticket and marks it for review.
- The exact `claude mcp add` syntax is checked against the current Claude Code docs.

## Depends on
SPEC-006: invites, project creation and isolation.
