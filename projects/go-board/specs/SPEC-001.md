+++
id     = "SPEC-001"
title  = "Investigate high token use per ticket (FB-002: T-015 used 5.3M)"
status = "accepted"
+++
Draft from FB-002. Find where tokens go in a Worker/Reviewer run (context re-reads, tool output size, retries, review loops) and propose reductions. ## Open questions
- Is per-run token usage recorded anywhere (per turn/tool) to analyse T-015, or must logging be added first?
- Target budget per ticket?
- Should broad tickets like T-015 (5 areas, 900 lines) be split by the Overseer to cut cost?

## Feedback
fail: Ticket: Cap and diagnose per-run token use

Background (cause already found, no investigation needed). T-015 (remove workspace git and backup push) cost 5.3M tokens and $1.33 in a single worker run: 98 turns, 5.15M cache-read tokens, 35k output. The cause is a long single session on a wide change. Every turn re-reads the whole growing context from cache, about 52k tokens per turn on average. Cache reads are about 97% of the tokens. Nothing in ov bounds this today. The worker also stalled on an unapproved gofmt call, which added turns. Evidence is in <workspace>/.cache/usage.tsv.

Problem. The run log is overwritten with only the final message and a usage line (harvestUsage, run_usage.go:60), so we can't see which turns were expensive. There is no turn or cost limit per run, and nothing warns the planner when a ticket is too wide.

Proposed changes, in priority order (each could be its own ticket):

1. Per-run turn cap.
   - Pass --max-turns to Claude, configured in ov.toml (for example max_turns = 60).
   - When a run hits it, mark the ticket "needs split or help" instead of letting it continue.
   - This is the main safeguard.
2. Per-run cost warning and abort.
   - Extend checkBudget (run_usage.go:123) with a per-run soft limit, using the running total from the result.
   - Surface it on the ticket and in the UI.
3. Keep a turn-level trace.
   - Use --output-format stream-json --verbose and save the stream to run/<id>/trace.jsonl.
   - harvestUsage would still summarise it into log.
   - Add ov usage <ticket> to show tokens per turn and per tool, so we can see what actually burned context.
4. Planner guidance on ticket size.
   - Have the planner flag tickets touching more than N areas (CLI, server, UI, tests, docs) and propose splitting them.
   - Planner runs already exist, so this is a prompt/config change.
5. Remove avoidable stalls.
   - Add Bash(gofmt:*) to the default worker --allowedTools (settings.go:79).
   - This is the unapproved call that left the worker unable to run gofmt -l.

Acceptance criteria
- A worker run stops at the configured turn cap and the ticket shows why.
- Per-run cost above the limit is flagged.
- A trace file exists per run and ov usage reports turns and tokens.
- Tests are added next to each change (*_test.go), using t.TempDir() workspaces.

Out of scope. Changing the model, or prompt caching (already working: 97% of input is served from cache).

Worker runs were 12–22 turns on small tickets and 98 on T-015, so around 50–60 seems a reasonable starting point for a default cap.
pass: Ticket: Cap and diagnose per-run token use

Background (cause already found, no investigation needed). T-015 (remove workspace git and backup push) cost 5.3M tokens and $1.33 in a single worker run: 98 turns, 5.15M cache-read tokens, 35k output. The cause is a long single session on a wide change. Every turn re-reads the whole growing context from cache, about 52k tokens per turn on average. Cache reads are about 97% of the tokens. Nothing in ov bounds this today. The worker also stalled on an unapproved gofmt call, which added turns. Evidence is in <workspace>/.cache/usage.tsv.

Problem. The run log is overwritten with only the final message and a usage line (harvestUsage, run_usage.go:60), so we can't see which turns were expensive. There is no turn or cost limit per run, and nothing warns the planner when a ticket is too wide.

Proposed changes, in priority order (each could be its own ticket):

1. Per-run turn cap.
   - Pass --max-turns to Claude, configured in ov.toml (for example max_turns = 60).
   - When a run hits it, mark the ticket "needs split or help" instead of letting it continue.
   - This is the main safeguard.
2. Per-run cost warning and abort.
   - Extend checkBudget (run_usage.go:123) with a per-run soft limit, using the running total from the result.
   - Surface it on the ticket and in the UI.
3. Keep a turn-level trace.
   - Use --output-format stream-json --verbose and save the stream to run/<id>/trace.jsonl.
   - harvestUsage would still summarise it into log.
   - Add ov usage <ticket> to show tokens per turn and per tool, so we can see what actually burned context.
4. Planner guidance on ticket size.
   - Have the planner flag tickets touching more than N areas (CLI, server, UI, tests, docs) and propose splitting them.
   - Planner runs already exist, so this is a prompt/config change.
5. Remove avoidable stalls.
   - Add Bash(gofmt:*) to the default worker --allowedTools (settings.go:79).
   - This is the unapproved call that left the worker unable to run gofmt -l.

Acceptance criteria
- A worker run stops at the configured turn cap and the ticket shows why.
- Per-run cost above the limit is flagged.
- A trace file exists per run and ov usage reports turns and tokens.
- Tests are added next to each change (*_test.go), using t.TempDir() workspaces.

Out of scope. Changing the model, or prompt caching (already working: 97% of input is served from cache).

Worker runs were 12–22 turns on small tickets and 98 on T-015, so around 50–60 seems a reasonable starting point for a default cap.
