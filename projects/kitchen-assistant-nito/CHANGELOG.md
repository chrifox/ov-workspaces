# Changelog

## v0.0.5: Public, indexable Swedish site (2026-12-08)
Prerendered public recipe pages in Swedish with sitemap, OG images and cookieless analytics so organic traffic can start

- T-076 Rewrite Privacy Policy and Terms for EU and Swedish law
- T-081 Prerender public recipe pages with JSON-LD and real 404s
- T-084 Swedish-first i18n
- T-088 Cook-first Home and creators page
- T-090 Meal planner v2: synced calendar weeks and servings
- T-093 Allergen, diet and meal-type tags with avoid filters
- T-094 Simple mode for overwhelm
- T-107 Structured ingredients, one shared parser, Swedish units
- T-113 Make the Pixi food background look like real food, in light and dark mode
- T-115 Default to English, Swedish on request

## v0.0.4: Swedish and EU legal and trust (2026-12-08)
Privacy, terms, imprint, takedown and data export meet Swedish and EU law so ads and sign-ups are defensible

- T-078 Report-content and notice-and-action flow
- T-079 Self-serve data export
- T-080 Records of processing and vendor DPA pack

## v0.0.3: Foundations: safe, accessible, reproducible (2026-12-08)
Reproducible schema, EU hosting, monitoring, accessibility fixes, marketplace frozen and import safe so the project can be exposed publicly

- T-069 WCAG 2.2 AA basics: colour tokens, one visible h1, skip link, nav labels, focus
- T-071 Freeze marketplace: hide credits, likes, follows, Chefs
- T-072 Import safety: private, non-purchasable, source badge
- T-073 Add spend caps and an upgrade runbook for Vercel and Supabase
- T-074 Monitoring and CI hardening
- T-109 Recipes list 404 in local dev; fix it and cut redundant /api calls on load
- T-067 Baseline schema migration and RLS audit
- T-075 Human checks: secrets and branches
- T-108 Human checks: Auth0 and Vercel sign-in setup
- T-112 Migrate Supabase from us-east-1 to a new eu-west-1 project

## v0.0.2: Second-round fixes and polish (2026-12-05)
Fix security, deploy and test gaps found in the second review of v0.0.1, then polish UX and add the meal planner

- T-048 Show recipe tags and allow up to three
- T-050 Split Recipe.tsx, lazy-load CookMode, finish step
- T-053 Refresh TESTING.md and README for new features
- T-054 Add weekly meal planner
- T-039 Fix duplicate migration version and add RLS
- T-040 Make signup credit grant atomic and non-repeatable
- T-041 Require email_verified and key users by Auth0 sub
- T-042 Fix Pixi under CSP and add error boundary
- T-043 Revoke share links properly and trim shared-recipe fields
- T-044 Harden account deletion and deleted-seller content
- T-045 Harden shopping list API and local data
- T-047 Fix recipe list filters and empty state
- T-051 Remove dead AI chef code and dedupe storage
- T-052 Fix SW image cache keys for signed URLs
- T-055 Close safe-fetch SSRF gaps
- T-059 Test persisted query cache and owner guard

## v0.0.1: Review hardening and improvements (2026-12-05)
Fix security, correctness, performance, accessibility, testing and maintainability findings from the full project review, then close key feature gaps

- T-004 Add shopping list
- T-005 Import recipes from a URL
- T-016 Clean up CLAUDE.md rule violations
- T-020 Optimise recipe list queries
- T-024 Shared ErrorState, accessible spinner, NotFound
- T-030 Add Liked and Favourite recipe views
- T-032 Recipe search and filters
- T-033 Share, print and offline recipes
- T-035 Add jsdom test harness, co-located UI tests, CI and API handler tests
- T-002 Account deletion and data export
- T-003 Add cook mode with step timers
- T-006 Make credit purchase atomic
- T-007 Validate API request bodies
- T-008 Back rate limiting with a shared store
- T-009 Harden image uploads
- T-010 Stop leaking internal errors; fix auth error mapping
- T-011 Fix env/secret hygiene and add security headers
- T-012 Decide Auth0 token storage
- T-013 Consolidate API shared layers
- T-014 Split oversized files
- T-015 Centralise shared types and fix doc drift
- T-019 Lazy-load Pixi background and route pages
- T-021 Fix SW and HTTP caching of authed responses
- T-022 Tune token getter and React Query defaults
- T-023 Make cards keyboard/screen-reader accessible
- T-025 Replace window.confirm and fix Dialog
- T-026 Paginate lists and fix Following
- T-028 Ship a real AI Chef or remove it
- T-029 Add a way to get credits
- T-031 Structured ingredients and robust scaling

