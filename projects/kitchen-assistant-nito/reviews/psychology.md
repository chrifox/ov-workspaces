# Nitoka: behavioural and product psychology review

Evidence base: STATUS/decisions/CHANGELOG (v0.0.2), src/pages/Home.tsx, MealPlanner.tsx, ShoppingList.tsx, src/recipes (CookMode, RecipeImport, RecipeScaleControl), src/meal-plan, src/shopping-list, CreditsDisplay/CreditsExplanation, PrivacyPolicy. No ads or analytics code exists today (grep found none). Statements about user behaviour are established findings from habit/decision research, not Nitoka data; there is no Nitoka usage data yet.

## 1. The real human problem

Nitoka's strongest assets are not what the homepage sells. The recurring pain:
1. "What's for dinner?" decision fatigue at 16:30-17:30 on weekdays. The cost is the deciding, not the cooking.
2. Planning that collapses by Wednesday (plan too ambitious, life changes, no way to cheaply re-plan).
3. Food waste from buying for recipes never cooked, and half-used ingredients with no next use.
4. Cooking confidence: timing, "am I doing this right", hands messy, phone screen sleeping.

What the code already serves well: import from URL (RecipeImport), cook mode (one step at a time, wake lock, step timers, tick-boxes), scaling, shopping list merge by ingredient, offline/print/share. That is a genuine "my recipes in one place, then shop, then cook" tool.

What the code does not yet serve: deciding. The planner picks only from the user's own recipes (useGetUserRecipes, limit 50) via a native select per day, with zero suggestion. A new user has no recipes, so planner = empty.

## 2. Ranked findings

### F1 (critical). Positioning mismatch: the homepage sells a creator monetisation platform, the code is a home-cook tool
Home.tsx: "Publish Your Recipes. Build Your Audience.", badge "For Food Creators", CTA "Start Creating for Free" goes to /recipes/create. Features are about earning. The loop that has real demand (plan, shop, cook, repeat) is not mentioned. A solo-run product cannot compete with creator platforms or build a two-sided marketplace; it can win as a calm personal kitchen tool. Visitors who want dinner help bounce; visitors who want to monetise find no audience.

### F2 (critical). No first-win path
Signup lands on create-recipe or profile. Time-to-first-win for a cook is: have one recipe saved and cooked. Today: sign up, write a recipe by hand (RecipeForm is large) or find import. Nothing guides a new user to "paste a link, see it cleaned up, cook it". No starter recipes, no sample plan. Habit research: the first reward must arrive in the first session or the cue never forms.

### F3 (high). Planner has no decision support and no recovery
- Pure manual assignment; no "suggest a week", no "pick 3 dinners", no "I don't know".
- Fixed Monday-Sunday, one flat list, not tied to a calendar week (storage key is per-user only; plan appears to persist forever with no "this week" reset, so a stale plan sits there). Stale plan = guilt artefact.
- No "cooked it / skip it / move to tomorrow". Missed meal has no graceful path, which is exactly where weekly plans die.
- Plan to shopping list adds everything; no "I already have this" step (pantry staples), driving waste and shopping-list bloat.
- Storage is local (localStorage) while the shopping list is server-side: plan does not follow user across devices.

### F4 (high). Shopping list is the best retention surface and is under-built
It is the one thing used in a store, weekly, with strong cue (going shopping). Gaps: no aisle/category grouping (increases scanning load, a known ADHD and time-pressure friction), no sharing with a partner (households share lists; this is the single most-requested feature in this category), "Clear checked / Uncheck all" are two prominent buttons while the primary purchase action is checkboxes (fine), no undo on remove (destructive single tap, "Remove" per line), no quantity totals feedback.

### F5 (high). Credits and seller economy are a distraction and a trust risk for a solo product
- D-003: no payments, a one-off starter balance, "earn more via seller income". With no way to buy credits, a new user who spends the starter balance is stuck; users who are not sellers can never get more. This is a closed economy that creates scarcity with no purchase path: frustration, plus it looks like a paywall teaser. Under Swedish/EU rules, a virtual currency that cannot be redeemed for money is lower risk, but showing a header credit balance on every page (CreditsDisplay) is a persistent loss-framing cue (endowment/loss aversion) with no payoff.
- Cold start: a marketplace needs sellers AND buyers. A solo operator cannot seed both. Every hour on it is not spent on the cooking loop.
- The credits explanation dialog is honest and clear (keep the honesty), but the concept should not be in the core path.
- Premium badges and locked recipes (RecipeLocked) put friction on discovery and make the free product look incomplete.

### F6 (medium). Social features (likes, favourites, follows, Chefs page) are low-value at current scale
Favourites are useful (personal bookmark). Likes and follows only pay off with a content stream and notifications; with neither they create empty states and public-profile exposure (privacy cost, moderation duty under DSA if user content is hosted). Follows without a feed are a dead end. Keep Favourites, defer Likes/Follows/Chefs.

### F7 (medium). Cook mode is a differentiator; finish it
Good: one step at a time, wake lock, timers, tick-boxes, finish step. Missing the reward: a calm finish ("Done. Rate how it went? Keep in rotation / never again") that feeds the planner. This closes the loop (cue: plan, routine: cook, reward: done + feel competent, investment: rating/notes). Also missing: large text option, hands-free (voice or big next button), "keep screen on" is automatic (good), timer alerts when tab is backgrounded (verify).

### F8 (medium). Onboarding and tone are creator-flavoured; no gentle defaults for overwhelm
No "simple mode". The nav lists creator things (Chefs, Recipe Books, Profile). Mobile bottom nav exists (good). For overwhelmed cooks the product needs fewer choices per screen, not more.

### F9 (medium). Trust: some good signals, some gaps
Good: account deletion with clear semantics (D-001), no payment lock-in, privacy policy names processors (Auth0, Supabase), email_verified required, share link revocation. Gaps: data export was in the T-002 title but D-001 says no export (GDPR portability Art. 20: recipes/lists/plan should be exportable); recipe import from third-party sites needs visible source credit (RecipeSource exists, keep prominent) and a takedown path; "premium" and "credits" wording must never imply real money.

### F10 (low, future). Ads
None today. Only the decision matters now: do not let an ad model drive the design (see section 5).

## 3. Habit loops for Nitoka

Weekly loop (the one to design for):
- Cue: Sunday evening or the shopping-day nudge (opt-in), or "it's 17:00 and nothing decided".
- Routine: open Plan, accept or tweak 3-5 suggested dinners (under 2 minutes), one tap to shopping list.
- Reward: shopping list is ready and tidy (immediate relief, the reward is cognitive offloading, not points).
- Investment: saved recipes, ratings, "usual shop" staples, household sharing. Each makes next week faster.

Daily micro-loop:
- Cue: "what's tonight?" Home screen shows tonight's meal (or "nothing planned: pick from your 5 quick favourites").
- Routine: Cook mode. Reward: finish screen, "cooked it" tick.

Use variable reward sparingly and honestly: a "surprise me with something from my saved recipes I have not cooked in 6 weeks" button is useful variability without manipulation.

## 4. Social and economy: want or distraction?

Wanted (by cooks): sharing a recipe link to a friend (exists), sharing a shopping list with a partner (missing), family/household plan. These are private, small-group social. Not wanted at this stage: public follower counts, creator leaderboards, influencer framing.
Recommendation: reframe credits as "tips/unlocks for a recipe author" later or cut the player-facing credit balance entirely until a payout path and seller supply exist. Keep the schema; hide the UI. Avoid claiming "earn from your culinary expertise" until a real, legal payout exists (consumer-protection: misleading earnings claims are an unfair commercial practice under the Swedish Marketing Act, marknadsföringslagen, and the UCPD).

## 5. Dark patterns, ads and trust

Avoid (EU DSA Art. 25 on online interface design, UCPD, Swedish Marketing Act, GDPR/ePrivacy for tracking):
- Streak guilt, "you'll lose your streak", loss-framed credit balance, countdowns, fake scarcity ("only 3 unlocks left").
- Confirmshaming, pre-ticked consent, cookie banners where Reject is harder than Accept, nagging push prompts at first visit.
- Subscription traps: if premium ever appears, one-click cancel, price and renewal shown before purchase, 14-day withdrawal right explained, no virtual-currency price obfuscation (show SEK).
- Sneaking: starter credits then a hard wall on content users already browsed.
- Notifications: opt-in only, one weekly max by default, no "we miss you".

Gamification pitfalls here: streaks (a missed night cooking is normal; shame kills the habit), points for cooking (overjustification: replaces intrinsic enjoyment), badges for volume of recipes (rewards hoarding). Safe alternative: a quiet weekly recap ("you cooked 3 dinners, saved ~X kr by planning" is a claim, only if computed honestly; otherwise "3 meals cooked, 2 recipes new to you"), no streak, no loss.

Ads (general consumer-tolerance findings, not Nitoka data): ads next to task content erode credibility most when they appear in the working surface. Tolerance is highest for a single, clearly labelled, non-animated unit in browse/discovery pages; lowest in cook mode, shopping list, planner. Adjacent food-ad or "sponsored" recipe formats raise trust questions (undisclosed sponsorship = unlawful in Sweden; label clearly). Third-party ad tags require consent (ePrivacy) and push you to a consent banner and a tracking story that contradicts a calm product. Recommendation: no display ads; if revenue is needed, in order of trust cost: (1) optional paid tier or one-off purchase for household sharing and sync, (2) affiliate grocery links, clearly labelled and opt-in, (3) at most one labelled unit on public browse pages, never in cook mode, list or planner, never personalised.

## 6. Neurodiversity-friendly design (ADHD cooks, overwhelm)

Needs: low working-memory load, few choices, forgiving timing, externalised state, sensory calm.
- Simple mode (default for new users): nav reduced to Plan, Shopping, My recipes, Cook. Everything creator/social behind "More".
- "Tonight" screen: one card, one button "Start cooking", one "Not this, show another".
- Cook mode: already one step at a time; add "ingredients for this step" inline (reduce scrolling back), large text toggle, timers that survive navigation and notify, "I lost my place" resume (persist step index), reduced-motion respect (AnimatedFoodsBackground exists: confirm prefers-reduced-motion disables it; make it off by default in simple mode).
- Planner: allow 1-3 meals, not a 7-day grid; "flexible dinners" (unassigned to a day) cuts the failure mode of missed days.
- No red overdue states, no guilt copy. "Move to tomorrow" is the default for an uncooked meal.
- Mise-en-place checklist before cooking (existing tick-boxes can serve) and "shop for this recipe only" button on a recipe.
- Respect timing: no auto-dismissing alerts for important info (alerts here use 5 s durations; fine for confirmations, bad for errors). Keep error alerts persistent.

## 7. Friction points (code-grounded)

1. Home CTA leads to create-recipe, not plan or import.
2. Planner select dropdown is a 50-item native select per day; no search; 50-recipe cap silently hides recipes.
3. Planner empty with zero recipes and no pointer to "import your first recipe".
4. Plan stored locally, list on server: inconsistent device behaviour.
5. Shopping list per-line single-tap Remove, no undo; no categories; no share.
6. Credits balance shown globally with no payment path.
7. No export of own data.
8. No finish/rate step feeding back into planning.

## 8. What to measure (privacy-friendly)

No third-party trackers, no fingerprinting; first-party, aggregate, cookie-less counters (server-side counts or a self-hosted cookieless tool such as Plausible/Umami/Matomo without cookies), which generally needs no consent banner if no personal data or cross-site tracking (confirm with the DPA guidance, IMY).
- Activation: % of new accounts that save/import a recipe within the first session; % that start cook mode within 7 days.
- Weekly retention (W1, W4): accounts with a plan or list touched in each week. Primary north-star: "weeks with a cooked meal from plan" per active account.
- Plan completion: planned meals started in cook mode / planned meals.
- Planner decision time: time from open to "add to list" (should fall).
- Shopping list: lists created, lists with >50% checked (used in store).
- Import success rate and top failure reasons (domain-level, no URLs of users).
- Cook mode: completion rate, step abandonment index (aggregated), timer use.
- Qualitative: a one-question in-app prompt after the 3rd cook ("Did this make dinner easier?"), optional, dismissible once.
- Do NOT measure: per-user session replay, cross-site identifiers, anything that needs a consent banner.

## 9. Cut / Keep / Add

Cut or hide (not delete data): public Likes, Follows, Chefs directory from main nav; credit balance in header; "Build your audience / earn" homepage copy; Premium badges on browse until payouts exist. Keep AI Chef removed (D-002 correct).
Keep: import from URL, cook mode, scaling, shopping list merge, favourites, share link/print/offline, account deletion, honest credits explanation text (if credits return).
Add: first-win onboarding, suggested week, flexible plan with carry-over, finish/rate step, household list sharing, simple mode, data export, cookie-less metrics.

## 10. Recommended tickets (ordered by value)

### R1. Reposition homepage and signup around "dinner decided, list done" (S)
Spec: Replace creator hero with cook-first copy; primary CTA "Import a recipe" and secondary "Plan my week"; move creator content to a lower "For creators" section. Post-signup lands on the import screen, not create-recipe.
Acceptance: Home headline and CTA match cook-first message; authenticated CTA routes to import; creator section still reachable; no earnings claims in hero; Home test updated.

### R2. First-win onboarding with starter recipes (M)
Spec: Empty state on Recipes and Planner offers "Paste a recipe link" and 6-10 bundled public-domain starter recipes (one tap to add). Track activation event (first saved recipe).
Acceptance: A new account can reach a recipe plus cook mode in under 90 seconds and 4 taps from landing; empty planner shows the same two options; starter recipes are licensed for redistribution and credited.

### R3. "Suggest my week" planner with flexible meals (L)
Spec: Button proposes N dinners (user chooses 1-7) from saved/favourite recipes, weighted toward not-recently-cooked; allow "unscheduled meals" this week plus per-day assignment; "Swap" per meal. Plan is keyed to a calendar week with automatic roll-over of uncooked meals (no stale plan).
Acceptance: Suggestion works with 0 recipes (offers starters), 1-3 recipes, and 50+; a new week starts clean with uncooked meals offered as carry-over; swap does not repeat a rejected recipe in the same session; tests cover roll-over.

### R4. Plan syncs across devices (M)
Spec: Persist the meal plan server-side like the shopping list (RLS, GoldenThread-equivalent audit rules of the project), migrate existing localStorage plan on first load.
Acceptance: Plan visible on a second device after sign-in; local plan migrated once without loss; offline edits sync when online.

### R5. Smarter plan-to-list: "I already have" step and categories (M)
Spec: Before adding a plan to the list, show merged ingredients with checkboxes (pantry staples such as salt/oil pre-unchecked, remembered per user); group the shopping list by simple categories (produce, dairy, dry goods, other).
Acceptance: Unchecked items are not added; staples choice is remembered; list groups render and are keyboard navigable; undo toast on remove; merge tests extended.

### R6. Cook mode finish: "Cooked it" and rate (S)
Spec: Finish step shows calm completion, optional 3-option rating (again soon / sometimes / never), marks the planned meal done, and logs "last cooked" to weight suggestions.
Acceptance: Marking done updates the plan and last-cooked; rating optional and dismissible; no streak or points; keyboard accessible; test for planner state update.

### R7. Share shopping list and plan with a household (L)
Spec: Invite one or more members by link; shared list with live check-off (polling or realtime) and shared weekly plan. Revocable, private, no public profile exposure.
Acceptance: Two accounts see the same list and check-off within a few seconds; owner can revoke; deleting an account removes membership; privacy policy updated.

### R8. Simple mode and overwhelm-safe cooking options (M)
Spec: Settings toggle (default on for new users): reduced nav (Plan, Shopping, Recipes, Cook), "Tonight" card on Home, background animation off, larger cook-mode text, resume at last step, step-level ingredients, persistent error alerts.
Acceptance: Toggle persists; honours prefers-reduced-motion; cook mode resumes the last step after reload; text-size option works at 200% zoom; axe checks pass on the touched screens.

### R9. Hide the credits and social surfaces until they have a purpose (S)
Spec: Feature-gate header CreditsDisplay, Likes, Follows, Chefs nav and Premium badges behind a single config (no data deletion). Do not advertise earnings.
Acceptance: Default build shows none of these in nav, header or cards; routes still resolve for existing share links; locked content behaves as before for purchased items; tests updated.

### R10. Data export and takedown path (S)
Spec: "Download my data" (JSON/CSV of recipes, lists, plans, favourites); "Report or request removal" link on imported recipes.
Acceptance: Export downloads within a few seconds for typical accounts; contains all user-owned data; privacy policy references it; report link reaches a monitored address.

### R11. Cookie-less, privacy-friendly metrics (M)
Spec: Add first-party aggregate event counters for activation, weekly active plan, plan completion, import success, cook completion; no personal identifiers, no third-party scripts; document in the privacy policy.
Acceptance: Dashboard shows the section 8 metrics; no consent banner required per documented reasoning; opt-out honoured; CSP unchanged for third parties.

### R12. Ad and notification policy (S, decision ticket)
Spec: Record a decision (decisions.md): no display ads in cook mode, planner, list; no personalised ads; sponsored content always labelled; notifications opt-in, max weekly, no guilt copy; no streaks.
Acceptance: Decision entry added; checklist added to the ticket template for new features (dark-pattern review: DSA Art. 25, UCPD).

## 11. Top priority order
R1, R2, R3, R6, R5, R8, R10, R9 (then R4, R7, R11, R12).
