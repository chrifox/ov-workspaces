# Changelog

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

