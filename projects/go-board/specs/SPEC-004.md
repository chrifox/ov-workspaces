+++
id     = "SPEC-004"
title  = "Cut cross-run prompt-cache misses"
status = "accepted"
+++
## Problem
A ledger review (684 runs, $113) showed cache writes are about half of spend. Every fresh run (reviewer, planner, overseer, first worker run) writes about 17-30k tokens of fixed prefix, and the reviewer's cache write is the same (about 19.3k) whether or not another reviewer run finished under 5 minutes earlier in the same project. Cross-run prefix sharing is effectively not happening, although --exclude-dynamic-system-prompt-sections is already set.

## Goals
- Find out what differs between the first ~20k tokens of two consecutive reviewer runs and why the prefix does not match.
- Make the stable part (Claude Code system prompt and tools, CLAUDE.md, role, vision, stack notes, decisions) byte-identical across runs of the same role and project, and put anything ticket-specific after it.
- Show the effect in the usage ledger: reviewer avg cache write for runs started under 5 minutes after a same-project reviewer run drops clearly below the 5-minute-or-older average.

## Out of scope
- Compaction (contexts are 20-30k, far below any compact threshold).
- Changing worker resume, which already sends only a delta.
- Per-review incremental diffs and planner/overseer map bundles (possible later tickets).

## Open questions
- Does the CLI itself vary the prefix (cwd, worktree path, env, date, model)? If so the fix may be limited to ov's own bundle ordering.

## Feedback
pass: approved
