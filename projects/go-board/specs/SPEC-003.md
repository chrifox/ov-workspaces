+++
id     = "SPEC-003"
title  = "Web QA runner"
status = "accepted"
+++
Extend the QA step (SPEC for M-002) to web apps. The contract, storage, inbox, verdicts and carry-forward are stack-agnostic, so web QA is a new runner that writes findings.json. A project opts in with a web table under [qa] (ts stacks are not always web apps, so it is never auto-detected). ov embeds a small Playwright runner like the Unity package, installs its own dependencies into .cache, starts the app, crawls same-origin pages from the base URL up to a page limit, and reports console errors, uncaught exceptions, failed requests, broken internal links and axe accessibility violations with screenshots at desktop and phone widths. Finding keys are detector + route + normalised message so carried-forward verdicts survive reruns. Later: a seeded click/type monkey bot. Out of scope: visual diffing, performance scores. Open points: login and seed data (setup command, storage state file); Playwright browsers must be installed on the machine.

## Feedback
pass: thought this was done already
