# kitchen-assistant-nito status

## Now
No active milestone.

## Milestones
- M-001 Review hardening and improvements: shipped v0.0.1 on 2026-12-05 (30/30)
- M-002 Second-round fixes and polish: shipped v0.0.2 on 2026-12-05 (16/16)

## Waiting for you
0 tickets, 0 draft specs. Unassigned open tickets: 0.

## Recent decisions
- D-001 2026-12-05 [T-002] Account deletion: anonymise the user's public recipes and books (keep content others purchased, detach author), hard-delete likes, follows and private content, remove the Auth0 account, no data export in this ticket.
- D-002 2026-12-05 [T-028] AI Chef: remove the feature for now. Delete the Chef route, nav entry, mock openai.ts, VITE_FEATURE_AI_CHEF flag, VITE_OPENAI_API_KEY and the openai dependency; a real server-side chef can be a later ticket.
- D-003 2026-12-05 [T-029] Credits: payments were removed deliberately, so no payment provider. Grant a fixed starter balance once on signup (idempotent, recorded in token_ledger) and show a clear 'not enough credits' message in the purchase flow; users earn more via seller income.
- D-004 2026-12-05 Base branch for kitchen-assistant-nito tickets is dev (ov integration branch, tagged v0.0.1, holds all merged T-001..T-035 work). develop and main are stale and must not be used as base.
