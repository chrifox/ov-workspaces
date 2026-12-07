# Nitoka design / UX review (read-only, branch dev)

Scope: code and style review only. No app was run, so visual claims are inferred from CSS. Contrast ratios are hand-computed from theme.ts hex values. Paths are relative to B:\Users\confo\repos\kitchen-assistant-nito.

## 0. Summary

Nitoka has a solid accessibility baseline in places (cook mode dialog with inert background, wake lock, reduced-motion handling, labelled controls on shopping list and planner). But the product story, logged-out navigation and visual system work against the goal (a product people want, funded by ads).

1. The product is positioned as a creator-monetisation platform (Home.tsx) while the useful parts (cook mode, shopping list, planner) are for cooks.
2. Nearly all content routes are behind login. Ads need public, indexable pages, so today there is nowhere to put them.
3. A global CSS rule hides every h1 (src/index.css), probably hiding the Home hero headline and visible titles on most pages.
4. The primary brand colour fails WCAG AA with white text and as text on the light background.
5. No consent mechanism, no ad infrastructure, no skip link, no landmark labels.

## 1. Ranked findings

P0 = broken or blocks the goal, P1 = major, P2 = moderate, P3 = polish.

### P0

**F1. Global rule hides all h1.** src/index.css `h1 { position:absolute; width:1px; clip:rect(0,0,0,0) ... }` ("hide and use for SEO only"). Home.tsx `Headline = styled.h1` sets font-size but never undoes position/clip, so the hero ("Publish Your Recipes. Build Your Audience.") is very likely invisible. Same for bare `<h1>` in Recipes.tsx, ShoppingList.tsx, MealPlanner.tsx, NotFound.tsx and other pages. Styled h1s in PrivacyPolicy/TermsAndConditions still inherit `position:absolute`. Result: pages with no visible title. Fix: delete the global rule; use VisuallyHidden only where intended. Confirm in a browser first.

**F2. Logged-out visitors cannot browse.** src/routes/AppRouter.tsx puts `/recipes`, `/chefs`, `/recipes/:id`, `/following` in `protectedRoutes`; ProtectedRoute.tsx calls `loginWithRedirect` immediately. Header and bottom nav (layout/constants.tsx, `requiresAuth:false` for Chefs, Recipes, Books) advertise Recipes and Chefs to everyone, so the first tap lands on Auth0. No first-run value, no SEO surface, no ad inventory. Public today: Home, terms, privacy, `/user/:id`, `/user/:id/recipes/:id`, `/recipe-books`, `/recipe-books/:id`.

**F3. Home sells to creators, not cooks.** pages/Home.tsx: badge "For Food Creators", headline about publishing and audience, cards Create/Publish/Earn, three creator steps, two CTAs that both lead to login, no recipe imagery or cook-mode demo. index.html says "for home cooks and chefs", so messages conflict. CTA hierarchy is flat (three same-weight buttons).

### P1

**F4. Brand primary fails contrast.** theme.ts `primary #cc680a`: white on it about 3.8:1 (Button primary, NumberBadge, premium badge) and as text on `#f8f6f2` about 3.5:1 (Home Label, `.active` nav). Fails 4.5:1. Dark mode primary on `#0f1113` about 4.9:1 passes. `alertWarning #ff9800` with white text fails. Secondary text uses `opacity .6-.75` (Home Text, CardText, Footer): footer copyright about 4.1:1, fail. `favourite #f3ba00` star on light surface about 1.6:1 fails 3:1 non-text. `mutedText #666` is defined but unused.

**F5. No consent or ad plumbing.** No consent/cookie/analytics/ad code found in src or index.html. Needed before any ad script (section 5).

**F6. Structure gaps.** No skip link. Two `<nav>` (Header.tsx, MobileBottomNav.tsx) without `aria-label`. No focus move or announcement on route change (SPA). `meta theme-color` is static `#ffffff`.

**F7. Focus visibility inconsistent.** index.css has a good global 2px `light-dark` outline, but ui/getInputBaseStyles.ts `&:focus { outline:none; border-color }` outranks it, so inputs/selects/textareas only change a 1px border. RecipeCard `CardLink` uses `:focus` not `:focus-visible`.

**F8. 320px and zoom.** MobileBottomNav: five items, `min-width:60px` (300px total), 11px labels, will truncate at 200% text zoom (1.4.4/1.4.10). Fixed header 70px plus bottom nav 60px = 130px of a 568px viewport; also risks 2.4.11 Focus Not Obscured (no `scroll-padding` found). 60px is duplicated in MobileBottomNav, Footer, InstallPrompt. Labels "Plan"/"List"/"Books" are terse; no Home item.

**F9. Recipe card (RecipeCard.tsx).** Good: whole-card overlay link, hidden link text, premium badge. Weak: image is CSS `background-image` div (no alt/lazy/srcset/dimensions, fixed 120/150px crop); description hidden under 480px so mobile cards are bare; like/favourite are 32px with 1px borders next to the overlay link; hover lift and `transition: all` not gated by reduced motion; disabled "cannot like your own recipe" button is odd; inline rgba greys; fixed 290px width instead of a grid.

**F10. Recipe detail (Recipe.styles.tsx).** `RecipeContainer min-width:480px` from 480px up (no gutter on 480-519px); image capped 400x300 left-aligned (no hero); absolute top-right icon button competes with primary actions; no sticky "Start cooking" CTA found.

### P2

**F11. Cook mode (recipes/CookMode.tsx, CookMode.styles.tsx).** Good: portal dialog, aria-modal, inert siblings, focus trap and restore, Esc, arrows, swipe, wake lock with notice, 48px controls, one step at a time, auto-detected timers. Issues: step text 1.4rem is small for arm's length (use 1.75-2rem, add size control); ingredients hidden in collapsed `<details>`; no sound/vibration/notification when a timer finishes (only SR text); three progress cues (live text, aria-hidden "n/N", `<progress>`); redundant "Step n done" tick-box; Finish equals Close (no completion moment); full-surface swipe can trigger over timer buttons; Next is not visually primary. Never place ads here.

**F12. Shopping list (pages/ShoppingList.tsx).** Good: merged lines, source recipe links, clear/uncheck, labelled list. Missing: aisle grouping, checked items sinking, share/copy, undo on remove, empty state with a browse CTA; 0.6 opacity on checked rows lowers contrast; repeated "Recipe" link text.

**F13. Meal planner (pages/MealPlanner.tsx).** Seven stacked days with a native select of only the user's own first 50 recipes (`useGetUserRecipes limit 50`); no dates, week navigation, servings, saved/public recipes, or empty prompts. Plan is local (mealPlanStorage.ts), not synced. Accessibility labelling is good; delight is low.

**F14. Empty/loading/error.** `EmptyState` is a bare centred div (no icon/action slot). Spinner is accessible but there are no skeletons, so lists pop in (CLS). ErrorState with retry is good. ProtectedRoute shows plain "Loading..." / "Redirecting to login...".

**F15. Forms.** `Form` flattens FormData and has `min-width:420px` from 768px (tablet overflow). Button has no default `type` and no 44px min height. Validation messaging (`aria-describedby`, `aria-invalid`) not evident. RecipeImport exists but is not surfaced first.

**F16. Dark mode.** Follows `prefers-color-scheme` only; no toggle or stored choice. body backgrounds duplicated in index.css and theme.ts; no pre-paint theme script. Dark `border #2a2f3a` on `#0f1113` is about 1.4:1, so card edges vanish. `brandColors` are shared unchanged between modes.

**F17. Animated Pixi background (AnimatedFoodsBackground.tsx, 443 lines).** Well deferred (idle, reduced-motion off, ErrorBoundary) but brand-wrong (fast-food clip art), non-pausable moving content over text (WCAG 2.2.2 risk), costs battery and bundle on kitchen phones, hurts Core Web Vitals and therefore ad RPM.

### P3

**F18. Typography.** System stack only; no type scale tokens; sizes mix rem/em/px (0.8, 0.875, 0.95, 1.15rem, 11px, 14px); h2-h6 unstyled globally.

**F19. Tokens.** AppTheme has colours and `spacing()` only. Radii 4/8/12/16/24px, breakpoints 480/640/768/900 hard-coded per file, z-index 1/10/997-1000, rgba shadows inline. `navItemBg` doubles as secondary-button colour; `textContrast`/`borderContrast` names are ambiguous.

**F20. Buttons.** ui/Button.tsx `flex-direction: row nowrap` is invalid CSS, `white-space:nowrap` overflows at 320px for long labels, no sizes/loading variant, `clear` hover uses `border` colour.

**F21. Imagery.** One shared placeholder JPEG for every photo-less recipe; static og-image; `imageCompression.ts` exists (good).

**F22. Alerts (GlobalAlertSystem.tsx).** Every alert is `role="alert"` assertive, including success. Use `status` for success/info. Needs a shared bottom-layer offset with nav, install prompt and consent banner.

**F23. Misc.** `scroll-behavior:smooth` ignores reduced motion; `overflow-x:hidden` on body/layout hides reflow bugs and breaks sticky; `100vh` should be `dvh`; InstallPrompt (z 997) will collide with consent and sticky ads; AccountMenu uses `role="menuitem"` buttons, verify arrow-key menu pattern or drop roles.

## 2. Information architecture proposal

Now: Chefs, Recipes, Books, Plan, List plus account menu; logged-out gets login walls.
Proposed bottom nav: Discover, Recipes (search), Plan, List, Me. Chefs and Books become sections of Discover/Recipes (Chefs is a creator surface, not a cook tab). Same five for logged-out; Plan and List work locally (storage hooks already exist: mealPlanStorage.ts, shoppingListStorage.ts) and ask for an account only to sync. This is the best first-run value and drives return sessions (ad impressions).

## 3. Design direction

Tone: warm, practical, a little playful, British English, never "creator economy". Copy: "What are we cooking?"

Palette (verify with a tool): Paprika primary `#B4440E` light (white text about 5.6:1) / `#F0793A` dark (dark text on it); Basil secondary `#2F6B3A` / `#7CC48A`; Cream page `#FBF7F0`, cards `#FFFFFF`; dark page `#14110F` warm black, cards `#1E1A17`, border `#3A332D`; Ink `#231F1B`, muted `#5E554D` (about 6.5:1), no opacity dimming; Turmeric `#E8A317` for stars and timers (never as text on cream). Semantic: error `#B3261E`, info `#0B5CAD`, warning text `#8A5A00` on `#FFF1D6`.

Type: self-hosted variable serif for headings and recipe titles (Fraunces or Source Serif 4, size-adjusted fallback to avoid CLS) plus system sans/Inter for UI. Scale 14/16/19/23/28/34/44; body 17px; tabular numerals for quantities; cook-mode step text 28-32px.

Shape: 12px cards, 8px controls with 44px min height, pill chips, one shadow token. Imagery: 4:3 `<img>` with lazy loading, srcset, blur placeholder, generated tiles for no-photo recipes.

Signature interactions: (1) Cook mode as hero with inline ingredient chips, sound/haptic timers and a finish screen; (2) tap ingredients to add to list, aisle grouped; (3) servings scaler that rewrites steps; (4) week strip planner with "add to Thursday" from any card; (5) In-store list mode (big rows, checked items sink, share as text, offline); (6) pantry-first search ("I have chicken, rice, lemon").

## 4. WCAG 2.2 AA status

| Criterion | Status | Evidence |
|---|---|---|
| 1.4.3 text contrast | Fail | F4 |
| 1.4.11 non-text contrast | Partial | favourite star, dark borders |
| 1.4.4 / 1.4.10 resize, reflow | Risk | F8, F10 |
| 1.3.1 headings/landmarks | Partial | h1 hidden, unlabeled navs |
| 2.4.1 bypass blocks | Fail | no skip link |
| 2.4.3 / 4.1.3 route changes | Fail | no focus/announce |
| 2.4.7 focus visible | Pass, weak on inputs | F7 |
| 2.4.11 focus not obscured | Risk | fixed bars, no scroll-padding |
| 2.2.2 pause/stop/hide | Fail (conditional) | Pixi background |
| 2.5.7 dragging | Pass | no drag-only UI in planner (verify RecipeForm step reordering) |
| 2.5.8 target size 24px | Pass | 32px small icon buttons |
| 3.2.6 consistent help | n/a | no help/contact mechanism |
| 3.3.7 redundant entry | Verify | |
| 3.3.8 accessible authentication | Delegated | Auth0; allow password managers/passkeys |
| 4.1.2 name/role/value | Mostly pass | verify AccountMenu menu pattern |
| Reduced motion | Good | Spinner, CookMode, background; not card hover/smooth scroll |

Legal (not legal advice): the European Accessibility Act (Directive 2019/882) applies from 28 June 2025. Sweden implements it in lag (2023:254) om tillgänglighet till vissa produkter och tjänster, supervised by PTS for these services; benchmark EN 301 549 (aim WCAG 2.2 AA). It covers e-commerce services, meaning distance contracts with consumers over a site or app. Applicability to Nitoka is unclear: payments are removed and credits are granted free (decisions D-003), so today it is arguably not a paid e-commerce service; if real-money credit purchase or subscriptions return, it likely is. Microenterprises (under 10 staff and turnover or balance sheet up to EUR 2m) are exempt from service requirements, which probably covers a solo owner but must be demonstrable. The Swedish public-sector law (DOS-lagen, 2018:1937) does not apply to private firms. Note the domain is nitoka.co.uk; UK Equality Act duties also apply. Owner should confirm with PTS guidance or a lawyer, and publish an accessibility statement if in scope.

## 5. Ads: placement, performance, consent

Business reality: display revenue depends on search traffic to public, crawlable pages. Nitoka is a Vite SPA with client-side meta (useSeo), so prerender/SSR for public recipe pages plus Recipe JSON-LD is a prerequisite. Premium (paywalled) recipes conflict with ads: no ads beside locked previews or for users who own the content (policy risk; "ad-light for buyers" is a natural perk).

Consent: EEA/UK personalised ads need a Google-certified CMP using IAB TCF v2.2 plus Consent Mode v2, with reject as easy as accept. Design: non-modal bottom sheet above the bottom nav (`bottom: calc(60px + safe-area)`), three equal-weight buttons (Accept all, Reject all, Manage), link to /privacy, no pre-ticked purposes, remembered about 6 months, re-openable via footer "Cookie settings"; keyboard reachable, labelled region, polite not assertive; suppress InstallPrompt and toasts while visible. No ad/analytics request before choice; refusal falls back to non-personalised ads.

CLS and speed rules: reserve fixed min-height for every slot before script load (250px for 300x250, 280px for 336x280, 100px for 320x100); load ad scripts after consent and idle (pattern exists in DeferredBackground.tsx); lazy-load below-fold slots with IntersectionObserver; disable auto-ads overlay formats (anchor, vignette, interstitial, pop-ups); at most one sticky element (the bottom nav); visible "Advertisement" label and titled iframes; max 3 units per page on mobile, 600px apart, none above first content, at least 16px from buttons (accidental-click policy; small like/favourite icons).

Ad-slot map:

| Page | Slot | Position | Reserve | Notes |
|---|---|---|---|---|
| Home (logged out) | none | | | conversion first |
| Recipes list | A1 in-feed | after card 6 then every 12 | card-sized 290x250 | styled as card, never first row |
| Recipes list | A2 | end of list above pagination | 280px | |
| Recipe detail (public, free) | R1 | after image/meta and ingredients, before method | 250px | mobile and desktop |
| Recipe detail | R2 | after method, before related | 280px | |
| Recipe detail desktop | R3 | right rail, 1100px+ | 600px | the only slot allowed to stick, outside content column |
| Books / chefs lists | B1 | after item 6 | as A1 | |
| Shopping list | S1 | below the list, never between rows | 100px | contextual grocery |
| Planner | P1 | bottom only | 100px | |
| Profile, create/edit forms, unlock/purchase, login, legal, 404 | none | | | transactional or legal |
| Cook mode | NONE, EVER | | | AdSlot must refuse to mount while cook mode is open; pause refresh; also none in PrintRecipe |

No refresh-based reloads. Complement: affiliate "send ingredients to supermarket basket" on the shopping list (no CLS, matches intent) and sponsored recipe cards in the existing format.

## 6. Design-system gap list

Existing (src/ui): Badge, Button/ButtonLink, Dialog (native, good), Dropdown, EmptyState, ErrorBoundary, ErrorState, ExternalLink, FileInput, Form, Input, InputLabel, IconButton, LoadingOverlay, LoadingSpinner, LogoLink, PaginationControls, PremiumBadge, QueryStateHandler, Section, Select, TextArea, VisuallyHidden, DangerZone.

Missing or weak: (1) tokens: type scale, radius, elevation, z-index, breakpoints, motion, per-mode semantic colours; (2) Button sizes, loading, icon, correct default type, 44px min; (3) one Card primitive (RecipeCard, RecipeBookCard, UserCard, Home Card are four re-implementations); (4) responsive Grid; (5) Skeletons; (6) EmptyState with icon/action; (7) Toast/Alert with status vs alert semantics; (8) Field (label, hint, error), Checkbox, Radio, Switch, Chip/ToggleChip, Segmented control, Stepper; Tabs lives in layout; (9) SkipLink, PageHeader; (10) Image; (11) BottomSheet; (12) Menu with roving focus; (13) AdSlot; (14) ConsentBanner; (15) Theme toggle; (16) styleguide route or Storybook; (17) lint rule against hard-coded colours and px breakpoints (Biome is configured).

## 7. Recommended tickets

Sizes: S under half a day, M 1-2 days, L 3+ days.

**T-A. Remove global h1 hiding and add a visible PageHeader (S).** Delete the h1 block in src/index.css; add `PageHeader` (visible h1, actions slot) and use on Recipes, ShoppingList, MealPlanner, NotFound and similar. AC: each route has one visible h1; Home hero visible at 320 and 1280px; screen readers still get one h1 per page; tests updated.

**T-B. Public browsing for /recipes, /chefs and recipe view (M).** Move these out of `protectedRoutes`; gate only save/like/favourite/plan/list with inline sign-in prompts that return to the same page; hide owner-only filters when logged out. AC: logged-out user can search, filter, open a free recipe and run cook mode with no Auth0 redirect; sitemap includes public recipes; ProtectedRoute tests updated.

**T-C. Cook-first Home plus /creators page (M).** New Home: search ("What are we cooking?"), featured public recipe cards, three value tiles (cook mode, list, plan) with visuals, small creator strip; move current copy to /creators linked from footer; align index.html/useSeo copy. AC: 6+ real recipe cards above the second fold; one primary CTA that needs no login; creators page holds old content; Lighthouse a11y 95+.

**T-D. Contrast-safe colour, type, radius and z-index tokens (M).** Replace primary, add `textMuted`, `surface`, `onPrimary`, per-mode semantics; remove opacity text dimming; add type/radius/shadow/z-index/breakpoint tokens; migrate Button, Cards, Header, Footer, Home. AC: unit test computes contrast for all theme pairs (4.5:1 text, 3:1 UI); no hex/rgba literals in src/layout and src/ui outside theme.ts; favourite icon passes 3:1.

**T-E. Accessibility foundations (S).** SkipLink to `main#content`; aria-labels on both navs; announce/focus title on route change; `scroll-padding` for fixed bars; gate smooth scroll and card hover by reduced motion; inputs use the global focus outline; `:focus-visible` on CardLink. AC: keyboard user can skip nav; SR announces new page; focused items never hidden under bars; axe has zero serious/critical issues on Home, Recipes, Recipe, List, Planner.

**T-F. Consent banner and AdSlot infrastructure (L).** TCF v2.2 CMP (or compliant own sheet with Consent Mode v2), equal-weight Accept/Reject/Manage, footer "Cookie settings", `AdSlot` with reserved height, label, lazy load, consent gate, and a hard no-render guard for cook mode, print, forms, legal pages; single config switch off by default. AC: no ad/analytics request before consent; rejecting leaves site fully usable; CLS from slots under 0.02 on throttled mobile; unit tests for consent, cook mode, reserved height; banner does not overlap bottom nav or InstallPrompt.

**T-G. Prerender public pages for SEO and ad eligibility (L).** Prerender or SSR /, /recipes, public /recipes/:id, /chefs, /recipe-books with title, canonical, Recipe JSON-LD and content in HTML; generate sitemap from data. AC: curl of a public recipe returns title, ingredients, steps; Rich Results test passes; mobile LCP under 2.5s.

**T-H. Cook mode v2 (M).** Step text >=28px with A-/A+ control (persisted); inline ingredient chips with quantities; Next as primary button and larger target; timer sound/vibration/Notification; finish screen (rate, note, mark cooked); remove redundant tick-box and duplicate progress cues. AC: no horizontal scroll at 320px; timer alert within 1s even backgrounded where supported; focus trap, Esc and SR announcements retained; existing CookMode tests pass; new tests cover finish and timers.

**T-I. Recipe card and list redesign (M).** `<img>` with lazy, width/height, srcset, alt; 4:3 ratio; generated placeholder tiles; two-line description on mobile; 44px like/favourite targets; responsive CSS grid (1 col at 320, 2 at 560, 3+ above) with slot cells for AdSlot. AC: list CLS 0; card focus ring unclipped; tap targets >=44px; no horizontal scroll at 320px.

**T-J. Shopping list v2 (M).** Aisle grouping, checked items sink to a collapsed group, share as text, undo on remove, offline-first, richer empty state with "Browse recipes". AC: grouped render with manual override; share outputs grouped plain text; undo restores item; axe clean; usable offline and syncs on reconnect.

**T-K. Planner v2 (M).** Dated week strip with navigation; "Add to plan" from any recipe (own, saved, public); servings per entry; empty-day prompts; summary preview before "Make shopping list"; sync to account. AC: plan a public recipe in two taps from its page; persists across devices after login; list generation merges quantities; fully keyboard operable.

**T-L. Retire or restrain the Pixi background (S).** Remove AnimatedFoodsBackground/DeferredBackground or limit to Home hero with visible Pause, off on mobile, recipe and cook pages; replace with static warm gradient. AC: Pixi not in the bundle for non-Home routes; 2.2.2 satisfied; performance score improves.

**T-M. Navigation restructure (M).** Bottom nav Discover, Recipes, Plan, List, Me; Chefs and Books under Discover/Recipes; desktop header search; full labels at >=360px; 12px labels, 48px targets; Home link. AC: fits at 320px with 200% text zoom without truncation; active state not colour-only; logged-out sees same five with local-first Plan/List.

**T-N. Theme toggle and pre-paint theme (S).** System/light/dark setting in localStorage; inline script sets `data-theme` and `theme-color` before paint; generate CSS variables from theme and remove duplicate body colours. AC: no theme flash on reload; theme-color matches mode; contrast test passes both modes.

**T-O. Forms and validation (M).** `Field` component with hint/error/`aria-describedby`/`aria-invalid`; apply to RecipeForm, RecipeBookForm, Profile; recipe draft autosave; surface URL import first; fix Form min-width; Button default `type="button"` and 44px height. AC: invalid submit focuses first error and announces count; draft restored after refresh; no overflow at 320px; axe clean.

**T-P. Accessibility statement and compliance decision (S).** Decide EAA / lag 2023:254 applicability (microenterprise exemption, e-commerce scope), publish an accessibility statement with contact, add axe checks to CI on main routes, manual SR pass on cook mode. AC: statement linked from footer; CI fails on new serious axe violations; decision recorded in decisions.md.

## 8. Suggested order

1. T-A, T-E, T-D (cheap defect removal).
2. T-B, T-C, T-M (first-run value and public surface).
3. T-G, T-F, T-I (monetisation prerequisites: indexable pages, consent, slots, fast images).
4. T-H, T-J, T-K (retention features that drive repeat sessions).
5. T-L, T-N, T-O, T-P.

Not reviewed in depth: RecipeForm.tsx, RecipeFilters.tsx, Recipe.tsx, ViewRecipe.tsx, Profile, Chefs, tests. Nothing was rendered, so confirm F1 and F4 in a browser before work starts.
