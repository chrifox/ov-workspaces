# Nitoka business review (2026-12-07)

Read-only review. Inputs: ov STATUS/decisions/CHANGELOG, repo README/branches, web searches. Numbers marked [V] were verified against a source found in search, [U] are unverified estimates or my judgement.

## 1. Verdict

Nitoka is a competent personal-recipe tool (recipes, books, shopping list, planner, cook mode, URL import, offline, share links), not yet an ad business. Passive ad income is plausible only as a modest side income (tens to low hundreds of EUR/month at 10-50k monthly visits) and only if the product gets organic search traffic. Nothing in the repo today produces that traffic: it is a logged-in app, not an indexable content site. Honest expected revenue in 12 months with typical solo effort: EUR 0-50/month [U]. The credits/seller marketplace adds liability and no revenue; freeze it.

## 2. Ranked findings

1. **No acquisition channel.** Ad and affiliate revenue is a function of indexable pages. A SPA behind Auth0 with user recipes has near-zero SEO surface. Public recipe pages need SSR/prerendering, schema.org Recipe JSON-LD, sitemap, and real content volume (hundreds of pages minimum). This is the gating fact; everything else is secondary. [U]
2. **Competition is brutal.** Free incumbents: Paprika (one-off purchase), Mealime, Whisk/Samsung Food, Cookidoo, Yummly, Pestle, ICA/Coop/Arla/Mathem/Tasteline/Receptfavoriter (Swedish, own grocery affiliate or retail funnel and huge domain authority), plus every recipe blog. Import-from-URL and planner are table stakes, not a moat. [U]
3. **Swedish ad RPM is weak and volatile.** No authoritative Swedish/Nordic food RPM exists. A 2026 marketing guide gives Nordic AdSense at ~USD 7-20 RPM, unsourced; a WebmasterWorld thread reports a ~70% Swedish AdSense RPM drop from 29 March 2026 (anecdotal). [V that both exist, figures unreliable]. Planning figure: EUR 3-8 per 1,000 pageviews on AdSense for Swedish food traffic, EUR 8-15 on a premium network [U]. Swedish-language only caps the audience (~10M speakers).
4. **Premium ad networks are reachable but need traffic.** Raptive cut its minimum to 25,000 monthly pageviews in Oct 2025 [V]. Mediavine main programme figures conflict (50k sessions vs revenue-based); Journey tier needs 1,000 sessions from Tier-1 countries (US, CA, UK, AU), which Sweden is not [V per search, verify with Mediavine]. So Swedish-only traffic is likely a poor fit for these networks; AdSense or Nordic networks are the realistic option.
5. **Free-tier infra is not safe for a commercial site.** Vercel Hobby is non-commercial only; any ads or subscriptions need Pro [V]. Pro is a flat monthly fee plus usage credit; check current fee at vercel.com/pricing (commonly USD 20/seat [U]). Supabase Free pauses projects after 1 week inactivity, 2 projects max; Pro from USD 25/month, 100k MAU included [V]. Auth0 Free: 25,000 MAU [V]; paid B2C Essentials from USD 35/month for 500 MAU, USD 70 per 1,000, so a 1k+ MAU paid Auth0 plan is a cost cliff [V]. Upstash free tier is fine at this scale [U].
6. **Auth0 is the wrong long-term cost shape.** 25k MAU free is generous, but the step to paid is steep and it is a lock-in. Supabase Auth (included in the Supabase plan) would remove a vendor and a cost cliff. Low priority until MAU approaches ~10k; do not migrate now. [U]
7. **Credits/seller/cashout is a liability, not a feature.** Payments were deliberately removed (D-003); cashout would reintroduce money transmission questions: Stripe Connect KYC for sellers, platform liability for stolen/copyright recipes, refunds/chargebacks, Swedish VAT on digital goods (platform as deemed supplier for B2C is a real question [U]), income reporting duties for the platform under DAC7 (EU rules reporting seller income to tax authorities; Stripe offers tooling, Swedish specifics unverified [V general, U Sweden]), seller income tax. A solo passive-income developer should not own this. Recipes are also largely uncopyrightable lists of ingredients, so a paid recipe marketplace has weak willingness-to-pay. [U]
8. **Cost to run is trivially low until it is not.** At <1k MAU: ~EUR 0-5/month (domain only) if non-commercial; ~EUR 45-55/month once on Vercel Pro + Supabase Pro [U: 20+25 USD]. Break-even on ads at EUR 5 RPM needs ~10k pageviews/month. That is achievable only with SEO traffic.
9. **Data/privacy.** Account deletion exists (D-001). Ads require a consent management platform (TCF, Swedish IMY/GDPR; Google requires a certified CMP for EEA) and a privacy policy. Missing today. [V-ish: Google EEA CMP requirement is long-standing]

## 3. Revenue model options ranked (for passive, Sweden, solo)

| Rank | Model | Fit | Realistic yield | Notes |
|---|---|---|---|---|
| 1 | Affiliate grocery (shopping list to retailer) | High: shopping list + planner already exist | Small; commission per order uncertain in Sweden [U] | Check Adtraction/Adrecord/Awin for Mathem, Willys, Coop, ICA availability. Works for logged-in users too, so it does not need SEO. |
| 2 | Display ads on public recipe pages | Medium, needs SEO | EUR 3-8 RPM [U] | Only on public/indexed pages, never inside cook mode or planner. Needs CMP. |
| 3 | Freemium premium (ad-free, planner sync across devices, import limits) | Medium | 1-3% conversion of MAU [U]; 1,000 MAU x 2% x EUR 3 = EUR 60/month | Needs payments (Stripe Billing, simple, no Connect). Much lower liability than marketplace. Only after 5k+ MAU. |
| 4 | Sponsored content / brand recipes | Low | Needs audience; manual selling, not passive | Skip until 50k+ visits. |
| 5 | B2B / white-label | Low | Lumpy, needs sales | Skip. |
| 6 | Data | Very low | Privacy and trust risk; no volume | Cut. |
| - | Credits/seller marketplace | Negative | Zero, plus liability | Freeze (see below). |

## 4. Credits/seller marketplace: freeze, then cut

- Keep the starter-credit grant code frozen (D-003 already). Do not build cashout or Stripe Connect.
- Hide seller/purchase UI behind removal rather than a flag (project rule: no feature flags). Cutting reduces attack surface (T-006, T-040 show past atomicity bugs) and maintenance.
- Decision gate: revisit only if there are >=500 MAU AND >=20 organic user requests to sell. Otherwise delete in a later cleanup. Prefer converting "earn credits" mechanics into nothing; a premium subscription replaces the economic model.
- Do not delete the `payments` branch; leave it as archived reference.

## 5. Unit economics (illustrative) [U]

- Ad: 10k visits/month x 1.8 pages x EUR 5/1000 = ~EUR 90/month; minus Vercel Pro + Supabase Pro ~EUR 45 = ~EUR 45 net. 50k visits = ~EUR 450 gross.
- Premium: EUR 3/month x 2% of 2k MAU = EUR 120/month, less Stripe fees (EU cards ~1.5% + EUR 0.25 [U]) and Swedish VAT 25% on digital services (price incl. VAT; net ~EUR 2.4).
- Time cost: the owner's hours dominate; passive means maintenance under ~2h/month.

## 6. Moat

None today. Candidate small moats: Swedish-language, Swedish-grocery-aware structured ingredients (T-031) mapped to retailer products; offline cook mode; clean URL import. A Swedish ingredient-to-product mapping for affiliate checkout is the only plausibly defensible asset.

## 7. Risks

Traffic never arrives (primary). Ad RPM collapse (Sweden 2026 reports). Google AI overviews eroding recipe click-through [U]. Scraping/copyright via URL import (T-005; keep it personal-use, no republishing of imported recipes publicly). Vendor cost cliffs (Auth0, Vercel Pro). GDPR/CMP compliance. Bus factor of one.

## 8. Recommended strategy and decision gates

Phase 0 (now): keep v0.0.2 as the base. Freeze marketplace. Move hosting off Hobby only when ads/affiliate go live.
Phase 1 (4-8 weeks): make public recipes indexable (prerender, JSON-LD, sitemap), seed ~100 quality Swedish recipes, add privacy policy and basic analytics (privacy-friendly, e.g. Plausible/Umami [U]).
Gate A (month 3): >=1,000 monthly organic sessions. Pass: add CMP + AdSense on public pages and grocery affiliate links on shopping list. Fail: stop feature work, keep running at near-zero cost for 3 more months.
Gate B (month 6-9): >=10,000 sessions/month or >=1,000 MAU. Pass: move to Vercel Pro/Supabase Pro, add premium (ad-free + sync) via Stripe Billing. Fail: archive to maintenance mode.
Gate C (month 12): net revenue >= running costs and >=EUR 100/month trending up. Pass: continue passively. Fail: shut down or open-source.
Kill criteria: <300 sessions/month at month 6, or ad+affiliate revenue <EUR 20/month at month 12, or any legal/compliance issue exceeding 5 hours/month.

## 9. What "stable" means

(a) No open security/correctness tickets; CI green on dev; migrations applied and documented. (b) Public pages pass Lighthouse SEO/perf, structured data valid. (c) Costs capped: budget alerts on Vercel/Supabase, Upstash rate limits, image upload size limits. (d) Backups: Supabase PITR needs Pro; until then, weekly pg_dump export [U]. (e) Under 2h/month maintenance, with dependency updates automated. (f) Legal basics: privacy policy, terms, CMP, deletion flow (exists).

## 10. Cost control

Stay Hobby only while strictly non-commercial (no ads, no paid tier). Set Vercel spend management and Supabase spend cap on. Cache public pages at the edge (static prerender) so ad traffic does not hit serverless/DB. Compress/resize images and use signed-URL caching (T-052 exists). Defer Auth0 paid tier by staying under 25k MAU; consider Supabase Auth only if MAU >10k.

## 11. Recommended tickets

1. **Freeze credits/seller marketplace** (S)
   Hide seller, purchase and credits UI; keep DB and data intact; no new cashout work. Record as decision.
   AC: no credit/seller entry points in nav or recipe pages; existing tests updated; decisions.md entry added.

2. **Public SEO recipe pages** (L)
   Prerender/SSR public recipe and book pages with Recipe JSON-LD, canonical URLs, OpenGraph, sitemap.xml and robots.txt.
   AC: Google Rich Results test passes on a sample recipe; sitemap lists all public recipes; page works without JS auth.

3. **Privacy-friendly analytics and traffic dashboard** (S)
   Add cookieless analytics (organic sessions, top pages, countries). Needed for the gates.
   AC: sessions/month visible; no personal data; documented in privacy policy.

4. **Privacy policy, terms and consent banner (CMP)** (M)
   Swedish/English policy pages and a TCF-compatible CMP that only loads ad scripts after consent.
   AC: no ad/tracking script before consent; policy linked in footer; consent choice persisted and revocable.

5. **Grocery affiliate on shopping list** (M)
   "Order these" links to a Swedish retailer via an affiliate network; clearly labelled; opt-in link-outs only.
   AC: links carry affiliate tag; disclosure shown; click events counted; works without login.

6. **Ad slots on public pages only** (M)
   Add a lazy-loaded ad component on public recipe pages (not in cook mode, planner or shopping list), gated by consent, layout-shift safe.
   AC: CLS under 0.1; zero ads on authenticated app routes; ads off when consent denied.

7. **Cost guardrails and hosting plan** (S)
   Set spend caps and alerts, document when to move to Vercel Pro/Supabase Pro, weekly DB export script.
   AC: runbook in repo docs listing limits and upgrade triggers; alerts configured; export restores in a test.

8. **Premium subscription (ad-free + planner sync) via Stripe Billing** (L, gated on Gate B)
   Single plan, Stripe Checkout and customer portal, webhook-driven entitlement, VAT handled by Stripe Tax.
   AC: entitlement toggles ad-free and sync; cancel works; webhook idempotent; no Stripe Connect.

9. **Swedish recipe content seeding** (M)
   Author or licence about 100 original Swedish recipes with photos and structured ingredients.
   AC: 100 public recipes indexed; each with unique text, image and valid structured data.

10. **Remove or archive marketplace code** (M, gated)
    After the Gate A review, delete seller/purchase/ledger code paths if unused, keeping starter-credit-free flows.
    AC: no references to purchases in API/UI; migrations drop unused tables; tests updated.

## 12. Sources

- Vercel fair use / Hobby: https://vercel.com/docs/limits/fair-use-guidelines, https://vercel.com/docs/plans/hobby
- Supabase pricing: https://supabase.com/pricing
- Auth0 pricing: https://auth0.com/pricing
- Raptive 25k requirement: https://www.searchenginejournal.com/raptive-drops-traffic-requirement-by-75-to-25000-views/558780/
- Mediavine requirements: https://www.mediavine.com/?p=19304
- AdSense Nordic RPM (unsourced guide): https://passiveincomeideazz.blogspot.com/2026/01/adsense-rpm-explained-complete-guide.html
- Swedish RPM drop thread (anecdotal): https://www.webmasterworld.com/google_adsense/5130569.htm
- Stripe DAC7 / platform tax reporting: https://docs.stripe.com/connect/platform-tax-reporting

Not verified: Swedish Stripe Connect fees, Skatteverket DAC7 specifics, Swedish grocery affiliate commissions, Vercel Pro current fee, `payments` branch contents (not inspected in depth).
