# QA web audit: make it work for any project and OS

Status: draft plan, 2026-12-07. Nothing built yet except the null skip-labels fix. Sources: three expert reviews (browser and auth, UX, Go architecture), kept in the scratchpad as qa-browser.md, qa-ux.md, qa-architecture.md.

## Why
Auditing Nitoka on Windows failed four ways: the runner's bundled Chromium download hung and left a broken install; login capture drove an automated browser that Google rejected and that flashed tabs; the settings page crashed on a null; and failures surfaced as raw Node stack traces with no preflight.

## Principles
1. Every capability has a UI and a CLI over the same core function, so the wording matches.
2. No request blocks on a human. Login and install are server-side jobs the UI polls.
3. Failures are plain sentences with one next action. Raw output only under Details.
4. A logged-out audit is never stored or shown as a pass.
5. Go standard library only. Small files, a test per behaviour change, no real browsers or dev servers in tests.

## Decisions (resolved from the reviews)
- Browser order: `[qa.web] browser_path`, then bundled Playwright Chromium only if already installed, then Edge, then Chrome, then a guided install. Edge and Chrome are found through the registry App Paths key and common paths, because Playwright's `channel` misses non-C: drives. The audit report records browser name and version so a change is visible in before/after diffs. Login always prefers Edge or Chrome.
- Switch the runner to `playwright-core` (no browser download on npm install), commit a lockfile, move off the 1.49.1 pin that disagrees with the installed 1.65.2.
- Login: Go starts a normal Edge or Chrome with a temp profile, `--remote-debugging-port=0`, no automation flags. A Node helper connects over CDP and writes the Playwright storage state when the user presses Done. Fallback if CDP fails twice: Playwright persistent context. Also document a QA account on a non-Google Auth0 connection.
- Bare `ov qa` no longer starts a run: it prints usage and status. Any run flag (`--audit`, `--scenario`, `--milestone`, `--animated`) still runs. This is a behaviour change: author to confirm.
- App under test must cache tokens in localStorage with refresh tokens in dev. Memory cache captures nothing. Nitoka already does this.

## UI
- One "Web audit readiness" card on the QA page, embedded in the QA settings. Rows: Browser, App URL, Login, API. Each has a state word (not colour alone), one sentence and one action. Dependent rows show "Waiting on: X". Details collapsed.
- Login panel states: none, waiting (Done focused), saved (shows when saved and any expiry), expired. Re-login and clear, with confirmation. The storage-state path moves under Advanced.
- Install progress shows the last progress line and elapsed time, a 10 minute timeout and Cancel.
- Blocked-audit banner on the run control with codes no_url, no_browser, app_down, login_expired, runner_failed, each with one action. Start returns the reason before running.
- First run is a numbered 3-step checklist (extend QASetupGuide), not a modal.
- Accessibility: aria-live milestones, focus moves to Done, keyboard operable. Poll once a second only while a job runs.

## CLI parity
`ov qa doctor [--json]`, `ov qa login [--clear]`, `ov qa browser install`, plus the bare-`ov qa` change. All call the same core functions as the HTTP routes.

## HTTP
`GET /qa/doctor`; `POST` and `GET /qa/login`, `/qa/login/done`, `/qa/login/cancel`; browser install start and status. The old blocking `capture-login` route is removed in the same commit that swaps the UI. Status payloads are non-null by construction, with a test on an empty payload.

## Build order (small commits, each green)
1. `qa_cmd.go` subcommand dispatch and the bare-`ov qa` guard.
2. `qa_web_browser.go`: discovery, pure, injectable lookups.
3. `qa_web_state.go`: inspect a storage-state file (exists, cookies, localStorage, age).
4. Doctor: `qa_web_doctor*.go`, `ov qa doctor`, `GET /qa/doctor`, readiness card.
5. Runner: `lib/browser.mjs`, env from Go, error codes instead of stacks, `qa_web_failure.go` plain-language mapping, preflight step, `QAStep.Code`, playwright-core.
6. `proc.KillByMarker` with Windows and unix tests.
7. Login session in Go plus `login.mjs`, `ov qa login`; delete `capture-login.mjs` and the old capture code.
8. Server login routes and the login panel UI; remove the old route.
9. Expired-login detection in the runner and a "Sign in again" action.
10. New config keys `browser_path`, `health_url`, `login_url_pattern` in the form, schema text and docs.
11. Optional: SSE instead of polling.
Doctor first because it is read-only and immediately useful; the risky process work comes last.

## Risks to watch
- Windows process leaks: job object assignment race, Chrome relaunch hand-off. Mitigate with a marker-based kill sweep and a startup reaper. Never kill by image name.
- Chrome 136+ ignores the debug port on the default profile, so the temp profile is mandatory. Enterprise policy can still block it.
- sessionStorage is not captured by storage state. The doctor warns when the file has no cookies.
- Refresh-token rotation can revoke a stale file: write state back after each good run.
- Treat the state file as a password: restrict permissions, warn if inside a git tree, never include it in exports.
- Concurrent CLI and server: a `login.json` pid lock with `O_EXCL`; login and audit are mutually exclusive per project.
- Files stay small: shrink `qa_web_runner.go` and `qa_run.go`, do not grow them.
