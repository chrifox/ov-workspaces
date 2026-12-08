# kitchen-assistant-nito status

## Now: M-006 Core utility: plan, list, cook
0 of 1 tickets done.

Goal: Make the plan, shopping list and cook mode loop good enough to return to weekly, in Swedish units

Exit criteria:
- Structured ingredients with Swedish units
- Shopping list and planner v2 synced
- Cook mode v2 and first-win onboarding

Open:
- T-095 [hold] Human checks: seed 60 original Swedish recipes

## Milestones
- M-001 Review hardening and improvements: shipped v0.0.1 on 2026-12-05 (30/30)
- M-002 Second-round fixes and polish: shipped v0.0.2 on 2026-12-05 (16/16)
- M-003 Foundations: safe, accessible, reproducible: shipped v0.0.3 on 2026-12-08 (10/10)
- M-004 Swedish and EU legal and trust: shipped v0.0.4 on 2026-12-08 (3/3)
- M-005 Public, indexable Swedish site: shipped v0.0.5 on 2026-12-08 (10/12)
- M-006 Core utility: plan, list, cook: active (0/1)
- M-007 Monetise (after Gate A): planned (0/1)
- M-008 Premium and retention (after Gate B): planned (0/3)

## Waiting for you
0 tickets, 0 draft specs. Unassigned open tickets: 0.

## Recent decisions
- D-016 2026-12-07 [T-112] New prod project is in eu-west-1 (Ireland); no staging project, local testing only.
- D-017 2026-12-07 Single environment: prod only (Supabase eu-west-1, Vercel dub1), local testing via supabase start; no staging. Auth0 stays on the UK-region tenant nitoka-dev (tenant limit; region cannot change). Old us-east-1 Supabase project kept until about 2026-12-21 as rollback.
- D-018 2026-12-08 Positioning: English-first with Swedish as a full second locale. English is the default and fallback; Swedish is chosen via localStorage or a Swedish navigator.language. Reason: the English-speaking audience is much larger, while Swedish home cooks stay a core target (amends D-005).
- D-019 2026-12-08 Business plan review 2026-12-08 (market, legal/tax, economics reviewers; mostly unverified web estimates): D-018 English-first stands. Proposed amendments, owner to accept: (1) D-007 reorder to ads on public pages first (AdSense or Mediavine Journey), grocery affiliate only as an experiment after confirming approval and commission in Awin, Impact and Adtraction, premium after Gate B; (2) Gate C restated as about EUR 150 gross or EUR 100 net after about EUR 50 infra (about 7k sessions/month at English premium-network RPM, about 20k at AdSense), Gate B needs about 17k sessions for Raptive; (3) D-009 upgrade trigger becomes projected ad revenue above EUR 50/month (ROPA says Vercel Pro already on since 2026-12-08); (4) T-095 seed recipes become original English with Swedish translations, and add a metric/imperial toggle in M-006; (5) track session country and device from day one; (6) legal: UK representative decision and Ofcom Online Safety self-assessment, merchant of record or UK VAT before Premium outside the EU, region-aware consent (EU/UK opt-in, US opt-out and GPC), English ad and affiliate labels, DMCA agent, add Vercel analytics and CMP vendors to ROPA, extend T-106 with UK VAT, US nexus and UK representative; (7) differentiation vs Samsung Food and Paprika is weak, the claim to test is a free no-login planner with correct units and a simple mode.
- D-020 2026-12-08 [T-076] T-076 no longer waits on T-106: write the imprint and operator sections with clearly marked placeholders (operator name, address, org number, contact email) and do not block on them. Tax, F-skatt, moms, DSA and copyright answers stay parked in T-106 until before ads or Premium; the site must not get real traffic or sign-ups until the placeholders are filled in.
