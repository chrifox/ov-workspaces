+++
id     = "SPEC-002"
title  = "Linear as the only ticket store"
status = "accepted"
+++
Long-term: tickets live in Linear so they are reachable from any machine and the local workspace holds no ticket files. Open design points: where ov keeps run state, attempts, flags, deps, budgets and plan text (Linear fields, labels, comments or a small local cache); how workers on a machine read a ticket offline; how milestones map (Linear cycles or projects); what happens when Linear is down. Phase 1 is M-001 tickets T-030 and T-031, which mirror and then own ticket state in Linear.


## Golden thread and paper trail
Purpose: a traceable chain for every product decision, readable from anywhere without the local workspace: vision -> spec -> decision -> ticket -> review verdict -> commit/PR -> release. Open design points: where decisions (decisions.md, `ov decide`), specs, feedback and vision live in Linear (documents, project updates, issue comments or linked issues); how each ticket links to its spec, decisions, commits and PR by stable identifier; how a decision is recorded with its why, author and date so it is not edited away; how to answer "why does this exist?" starting from a commit or an issue.

## Feedback
pass: approved
