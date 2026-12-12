# Changelog

## v0.4.0: Work at scale (2026-12-12)
Journal, work index, work-to-output links and the Atlas work lens (SPEC-005)

- T-192 Journal every ticket mutation at the Project.edit choke point
- T-193 Work index with snapshot and reconcile; move readers onto it
- T-194 Work-to-output links: node and parent fields, commit scan, placement
- T-195 Atlas work lens: roll-ups, budgeted groups, history drill, focus edges, /work API
- T-196 Human checks M-007
- T-197 SPEC-005 review fixes: journal seq, done_at, rings, edges, bypassed writes, perf, leftovers
- T-198 SPEC-005 follow-up: outcome for closed, cold build budget, leftovers, stale docs, test gaps

## v0.3.0: Guarded runs and Atlas/Experts UI (2026-12-11)
Runs are safe and visible, Atlas is configurable, experts and ticket actions are usable from the web UI

- T-170 Atlas settings page that edits atlas.toml
- T-178 Azure DevOps card in project settings with Sync now
- T-180 Grouped project nav with a Tickets entry
- T-188 Atlas proofs: separate atlas visuals from QA scenarios
- T-164 Run view on the ticket page: live log at top, run header, failure banner with retry and note
- T-166 Harden worker isolation: API token agents never see, env allowlist, deny git push and similar
- T-167 Land tickets despite a dirty checkout: name blockers, checks outside the lock, cap conflicts
- T-176 Global experts with per-project memory
- T-177 Experts UI: manage experts, show and answer expert questions
- T-186 New tickets must not auto-join the active milestone or get readied by accident
- T-187 workerHeadroom fails closed on a runs-list read error

## v0.2.3: UX P3: friction and consistency (2026-11-30)
Actions, copy and save behaviour are consistent and low-friction.

- T-154 Live-updates Retry, table scope and numerics, LogTail Jump to latest, input spellcheck off
- T-128 Shared ConfirmDialog replacing window.confirm and prompt, plus danger button variant
- T-130 Unify save behaviour, streamline project settings and warn on unsaved edits
- T-133 Board: simplify actions, search, sticky bulk bar, column semantics and scannable waiting list
- T-136 Projects page: Add project before Add group and fix default branch hint
- T-138 Neutral Autopilot OFF style and explain Toaster, Monkey, Overseer and Worker
- T-140 Page-level h1, heading order, sentence case labels and tab names

## v0.2.2: UX P2: accessibility and interaction gaps (2026-11-30)
Keyboard, screen reader, voice-control and touch users can operate every control.

- T-114 Add focus trap, focus restore and scroll lock to ImageViewer
- T-115 Fix MultiSelect label-in-name, AutopilotStart table and keyboard listbox support
- T-117 Manage focus when an action removes or moves its row
- T-118 CSS accessibility polish: tap targets, small links, pending contrast, rem font size, scroll padding
- T-120 Field hints via aria-describedby, required marks and inline validation
- T-122 Stop duplicate toast announcements and pause timers on hover and focus
- T-123 Make Treemap, Churn bubbles and DailyChart usable on phones and without hover
- T-126 Render relative times as time elements with absolute titles

## v0.2.1: UX P1: state visibility and broken flows (2026-11-30)
Users can see state, trust disabled and busy controls, and use the board on phones and in dark mode.

- T-108 Explain why submit and action buttons are disabled
- T-112 Rework Health drawers: closed by default, no overlap, shared Escape
- T-147 ov pulse shows run uptime as -9223372036s when a run's Started is unset
- T-148 Give buttons a selected aria-pressed look, :active style and not-allowed disabled cursor
- T-149 Add a bad tone to Tag and use it for failed runs, failed QA steps and critical findings
- T-150 Show loading and error states on the Churn and Group pages
- T-151 Let the QA run control wrap on phones and keep Run QA disabled until its lists load
- T-152 Judge the QA run control on a 360px phone in light and dark themes

## v0.2.0: QA reports and playtests (2026-11-23)
ov runs a health report for every project and a playtest report with screenshots for Unity projects at the end of each milestone, and a human can review the findings and turn them into tickets.

- T-062 Add optional per-project qa settings: command, timeout and checkout directory
- T-063 Add a QA report type and per-milestone storage under .cache/qa
- T-064 Add a health step to the QA report with a delta against the previous milestone's report
- T-065 Add ov qa to run a project's QA steps and store the report
- T-066 Create and maintain a persistent QA checkout rebased onto main
- T-067 Add a QA command step that runs the configured command and reads its contract output
- T-068 Run the QA report automatically when a milestone is shipped
- T-069 Serve QA reports, findings and screenshots through the server API
- T-070 Add a findings review inbox to the web UI with screenshot thumbnails
- T-071 Let a human mark findings real, duplicate or noise and persist the verdict
- T-072 Turn a finding marked real into a draft ticket with its screenshots
- T-073 Warn in ov check and suggest a qa table on project add when a unity stack has no qa command
- T-074 Add a QA section to ov brief for projects with a qa command
- T-075 Add ov qa schema to print the QA findings contract
- T-076 Define the versioned QA findings contract and validate it when reading run output
- T-077 Embed a Unity QA package in ov and copy it into the QA checkout for each run
- T-078 Unity QA package: findings.json writer and screenshot capture helper
- T-079 Unity QA package: monkey bot with seeded input and bug detectors
- T-080 Unity QA package: write a standalone report.html from the run's findings
- T-081 Set up lumb Blender helpers in ov-workspace tools/lumb-art and a build_art command in project.toml
- T-082 Add the qa table to lumb project.toml and confirm a playtest run with a real GPU
- T-083 Confirm the embedded Unity QA package compiles and its EditMode tests pass in a Unity project
- T-084 Carry finding verdicts forward by key so known noise and duplicates are not re-reviewed
- T-085 Add an opt-in setting to run the QA report after each ticket lands
- T-086 Add optional qa web settings: start command, base URL, start timeout, page limit and setup command
- T-087 Embed a Playwright QA runner in ov and run it as the default qa command for web projects
- T-088 Web QA runner: start the app, crawl same-origin pages and write findings.json with screenshots
- T-089 Web QA runner: report console errors, uncaught exceptions and failed requests
- T-090 Web QA runner: report broken internal links and axe accessibility violations
- T-091 Web QA runner: write a standalone report.html from the run's findings
- T-092 Add a seeded click and type monkey bot to the web QA runner
- T-093 Warn in ov check and add a brief line when qa.web is set but the runner prerequisites are missing
- T-094 Confirm the web QA runner on a real web project with Playwright browsers installed
- T-095 Unity QA: region-cropped screenshots of visual problems only, plus visual detectors
- T-096 QA UI: image carousel viewer and a report list with a page per report
- T-097 QA scenarios: a [qa] scenarios folder setting, a Unity scenario framework and web scenario modules
- T-098 QA page: Run QA now button, live running status and run endpoints
- T-099 QA run history: keep every run as its own report and show new and fixed findings

## v0.1.0: v1: unattended day (2026-11-20)
Autopilot runs all day on go-board with no human action except monkey tickets, hold verdicts and resuming after a usage limit

- T-029 Set up Linear: API key, team and workflow states
- T-030 Make Linear the home of every ticket: export existing ov tickets and link them
- T-031 Reflect ticket progress on the Linear issue
- T-049 Requeue active tickets whose worker run is dead on autopilot tick and serve start
- T-050 Requeue on timeout/API error up to max_attempts instead of parking for a human
- T-051 Detect Claude usage-limit hit: autopilot off, active tickets requeued free, reason shown
- T-053 Verify Linear import, export and state sync against a real workspace using docs/linear-verify.md
- T-054 Resume worker session on requeue; bounce fixable holds
- T-055 Project groups: let projects be organised into named groups
- T-056 Project group reporting: generate health and churn report across all projects in a group

