# kitchen-assistant-nito status

## Now: M-003 Foundations: safe, accessible, reproducible
2 of 10 tickets done.

Goal: Reproducible schema, EU hosting, monitoring, accessibility fixes, marketplace frozen and import safe so the project can be exposed publicly

Exit criteria:
- Schema applies from scratch in CI
- WCAG 2.2 AA colour and keyboard basics fixed
- Marketplace UI hidden and imports private

Open:
- T-069 [ready] WCAG 2.2 AA basics: colour tokens, one visible h1, skip link, nav labels, focus
- T-071 [ready] Freeze marketplace: hide credits, likes, follows, Chefs
- T-072 [ready] Import safety: private, non-purchasable, source badge
- T-073 [draft] Add spend caps and an upgrade runbook for Vercel and Supabase
- T-074 [ready] Monitoring and CI hardening
- T-075 [ready] Human checks: secrets and branches
- T-108 [ready] Human checks: Auth0 and Vercel sign-in setup
- T-109 [ready] Recipes list 404 in local dev; fix it and cut redundant /api calls on load

## Milestones
- M-001 Review hardening and improvements: shipped v0.0.1 on 2026-12-05 (30/30)
- M-002 Second-round fixes and polish: shipped v0.0.2 on 2026-12-05 (16/16)
- M-003 Foundations: safe, accessible, reproducible: active (2/10)
- M-004 Swedish and EU legal and trust: planned (0/5)
- M-005 Public, indexable Swedish site: planned (0/6)
- M-006 Core utility: plan, list, cook: planned (0/7)
- M-007 Monetise (after Gate A): planned (0/2)
- M-008 Premium and retention (after Gate B): planned (0/5)

## Waiting for you
0 tickets, 0 draft specs. Unassigned open tickets: 0.

## Recent decisions
- D-013 2026-12-07 Auth0 audience is the project's own API https://api.nitoka.dev, never the Management API; the SPA calls getAccessTokenSilently() with no options. Reason: the Management audience caused Consent required and a failed sign-in.
- D-014 2026-12-07 [T-073] Supabase project is in us-east-1 but EU is the target: migrate to a new Supabase project in eu-north-1 (Stockholm), then pin Vercel functions to arn1. Best practice is DB and functions colocated in the EU.
- D-015 2026-12-07 [T-073] Supabase prod region is eu-west-1 (Ireland); pin Vercel functions to dub1, not arn1. Supersedes the eu-north-1/arn1 note.
- D-016 2026-12-07 [T-112] New prod project is in eu-west-1 (Ireland); no staging project, local testing only.
- D-017 2026-12-07 Single environment: prod only (Supabase eu-west-1, Vercel dub1), local testing via supabase start; no staging. Auth0 stays on the UK-region tenant nitoka-dev (tenant limit; region cannot change). Old us-east-1 Supabase project kept until about 2026-12-21 as rollback.
