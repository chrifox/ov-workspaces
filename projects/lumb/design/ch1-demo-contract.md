# Ch1 demo contract: what "done" means

Draft 2026-12-10, reviewed 2026-12-10. Story code freeze 2026-12-14, submission 2026-12-17. Done is defined by what the player sees and feels. The technical layers only support it. A ticket is done when the gate items it names are green in a gate report for its commit, not when its prose reads well.

> **2026-12-18.** Co-op is switched off for the demo (author 2026-12-18): single player only, no join prompt, no Add player 2, no second pad join. The switch is `CoopTuning.EnabledByDefault` in `Assets/Game/Player/CoopTuning.cs`; set it to `true` to bring co-op back. The co-op code and its tests stay in the repo. The co-op run in Playable item 2 and the two-player injected input item are not part of the demo.

## Player experience (primary)

1. Look: no pink or default materials, missing textures, floating or sunk props, popping, or blown-out or crushed exposure, in dark, balanced and light. (SETTLED 2026-12-10) Automated defect checks only. Whether a zone matches its intended look is the author's manual judgement, ad hoc, with no ticket and not a gate condition: concept art is not a reference because the ideas have moved on and regenerating it costs money. Revisit when there is a better reference.
2. Feel: hit weight, parry timing, dodge, stamina and camera behave consistently; no input drops or sticky states. (SETTLED 2026-12-10) Proof: one tuning table of target values (parry window, dodge i-frames, windup and recovery times, stamina costs, hit-stop and shake per weapon); the runner measures the live game against it and fails on drift. It also fails if any hit, block, parry or dodge lacks its sound, spark, hit-stop and animation response, or if input is dropped or a state sticks.
3. Gear and animation: weapons and armour sit at the right angle and position in every pose, no clipping; every clip blends cleanly, no foot sliding. (SETTLED 2026-12-10) Scope: every weapon and armour piece obtainable in Ch1, in idle, walk, run, each attack, block, parry, dodge, hit and death. Asserts cover every piece in every clip. Frames: one contact sheet per clip (8 frames across the clip, front and left, PNG) on the balanced body, walk and run for both rigs (Elias, Alma). A GIF per clip is still written for the author but is not scored: a Reviewer can read a PNG, not an animation.
4. Exploration and lore: every discoverable, cache, stone line, deed and Scruff or Tana moment can be found, triggers once and has a payoff. (SETTLED 2026-12-10) Proof uses the Labs (design/qa-plan.md section 8): the bot enters each zone through its Labs tile with the cumulative story state, then walks to every registry item in that zone and checks trigger, payoff, once-only and on-foot reachability. Reachability from the road start is covered by the five full runs. Labs gaps (D-138: guide and Tana state, keepsakes, hollow, dog and Together flags, W5, S4, S5, cache pickups, co-op second player flags; herbs only if not cut) must be closed so zone state matches a real arrival. "Payoff" means at least one of lore text shown, item or keepsake granted, deed recorded or line played, plus a saved flag.
5. Clarity: the player always knows what to do next and why they died; no softlocks, dead ends or unreadable tells. (SETTLED 2026-12-10) Proof: the bot may act only on what the HUD, prompts and objective text show; it fails on a stall past a time limit with no objective progress (softlock or confusion), on a death with no readable cause, and on any enemy attack that lands without a windup, ground marker and sound cue first. In practice: the bot moves only toward the target of the objective or prompt currently shown, and in combat reacts only to the tell events the player also gets. A run that needs the bot's damage-taken assist is reported, not failed.
6. No quirks (added in review; the areas above did not cover them): invariants checked every frame of every run, and every screen reachable and usable on keyboard and gamepad. See INV and C-UI below.

Proof method (SETTLED 2026-12-10): geometry asserts plus captured frames judged against a rubric. Code asserts the measurable things (grip and sheath offsets within tolerance, no mesh clipping, no foot slide, no stuck states). The runner captures frames at fixed angles for every pose and clip, and a Reviewer scores them 1 to 5. No work for the author.

Rubric reference (was "a named reference", none existed): the written anchors here, plus the framing column and opening checks in design/qa-plan.md section 3 for beats. 5 = nothing to fix. 4 = a flaw a player would not notice in play. 3 = noticed in play. 2 or less = broken. A score under 4 must name the frame file and what is wrong; that sentence is the fix request.

## Supporting technical layers

1. Complete (SETTLED): source is design/ch1-plan.md plus archive/design/ch1-world-rework-plan.md (D-148). Items cut in either are excluded; one gate item per remaining beat, zone, deed and ending.
2. Playable (SETTLED): five runs from the river bank to the end card: solo restore, solo kill, solo skip, one co-op, one save/load. Each starts at the main menu and ends back at it; at least one is driven through a gamepad device.
3. Stable (SETTLED): 60 fps average with the 1% low at 45 or higher in every zone; zero exceptions in the log. Measured as main-thread frame time (median 16.6 ms or less, 99th percentile 22.2 ms or less, best of 3 samples of 10 s) because batchmode fps on a machine shared with other runs is noisy. `Debug.LogError` counts as an exception.
4. Clean (SETTLED): the only accepted placeholder is a missing model as a tinted primitive that reads as what it represents (D-148). Default materials, player-rig NPCs, missing sounds and placeholder UI fail. "Missing sound" means the event plays no clip; an existing clip reused as a stand-in passes (see Waivers).
5. Polished (SETTLED): each pillar (look, feel, sound, readability, beat) scores 4 of 5 or higher. Look is judged by the author, not the gate. Sound is proven by asserts only (every feedback event plays a clip on the right mixer group, not silent, not clipping): an agent cannot listen, so how it sounds is the author's ad hoc judgement like look. The gate scores feel, readability and beat from frames.

## Gate items

A = assert, R = rubric frames scored by the Reviewer. Workers expand each row into numbered IDs in the runner's item list (`ID | check | pass condition`); every ID appears in every report. Numbers marked (d) are starting defaults: change them here, never only in the runner. States = dark, balanced, light.

| ID pattern | One item per | Check | Pass |
|---|---|---|---|
| L-MAT | zone x state | A: no null, error-shader or default material; no empty texture slot the shader declares | 0 hits |
| L-GND | zone | A: ground-resting props: gap under the bounds 5 cm or less, buried 25% of height or less (d) | 0 hits |
| L-POP | zone | A: run the road; nothing (renderer, LOD, chunk) appears inside the view nearer than the zone's fog limit | 0 events |
| L-EXP | vista x state | A: capture luminance: clipped white 1% or less; pure black 40% or less, 60% in dark (d) | in band |
| F-TUNE | tuning table row | A: measured value vs table | timings within 1 frame at 60 Hz, costs exact |
| F-RESP | hit, block, parry, dodge x weapon and enemy archetype | A: sound, contact effect (hit on flesh: blood, or dust where nothing bleeds, never a spark; block and parry: spark), hit-stop and animation all start within 2 frames (d). Hit-stop tiers in frames at 60 fps: normal, block and parry 2; last wound 3 to 4; kill 4 to 5; a rising ghoul's downing 2; shorter on a player, except their parry | all four |
| F-INPUT | action | A: 200 injected inputs across states; none dropped; no state held 0.5 s past its table duration | 0 drops, 0 stuck |
| G-SOCK | gear piece x clip | A: grip, sheath or armour anchor vs target, every 5th frame | 2 cm and 5 degrees or less (d) |
| G-CLIP | gear piece x clip | A: mesh penetration into body or other gear | 1.5 cm or less (d); waivable |
| G-SLIDE | idle, walk, run x rig | A: planted foot drift per step | 2 cm or less (d) |
| G-BLEND | animator transition in use | A: no bind-pose frame, no joint jump over 30 degrees in one frame (d) | 0 hits |
| G-SHEET | clip (walk, run x rig) | R: contact sheet | 4 or higher; waivable |
| X-item | registry row | A: from the Labs spawn on foot: reachable, triggers, payoff, no re-trigger on revisit, survives save and load | all five |
| X-LABS | zone | A: Labs state vs the state logged on entering that zone in run PL-1 | no flag differs (Z05 variant aside) |
| C-GUIDE | run | A: an objective or prompt is shown whenever progress is possible; no stall over 90 s (d) | 0 stalls |
| C-TELL | enemy attack | A: windup of table length, ground marker and sound cue all start before the damage frame | all three |
| C-DEATH | player death in any run | A: the killing attack's tell fired and its source was on screen or indicated | every death |
| C-UI | screen (qa-plan.md section 6) | A: opens, navigable and closable on keyboard and gamepad, no missing glyph, no clipped text | all |
| CP-item | beat, zone, deed, ending in the plans | A: its event is logged in at least one PL run | logged |
| PL-1..5 | run | A: menu to end card to menu with no bot stall or teleport | completes |
| ST-FPS | zone, plus the boss fight | A: frame time as in Stable; budgets live in `Lumb.Hud.FrameBudget`, which the on-screen PerformanceOverlay (Settings, Display, "Performance graphs", off by default, top-left frame time and memory graphs) draws as its target and limit lines | in budget |
| ST-LOG | run | A: exceptions and errors in the log | 0 |
| CL-PH | scene | A: every primitive stand-in carries a marker naming what it is and is tinted; no NPC on the player mesh; no default UI sprite or font, no TODO or lorem text | 0 hits |
| CL-SND | audio event | A: plays a clip, right mixer group, peak below 0 dBFS, not silent | all |
| CL-OPEN | opening check (qa-plan.md section 3, D-139) | A | all |
| PO-feel, PO-read, PO-beat | impact frame per weapon; tell frame per enemy attack in dark; beat B06..B16 in the build | R | 4 or higher; PO-beat waivable |
| INV | run | A, every frame: player inside world bounds and above ground, no NaN transform, no bind pose, camera not inside geometry, no enemy without path progress for 10 s (d), time scale restored, no duplicate prompt | 0 hits |
| BLD | once | A: batchmode player build | 0 errors |

The registry (X) and plan list (CP) are data rows in the runner, written once from the two plans; the Reviewer of that ticket checks them against the plans. Rows for things cut or not in the build do not exist.

## Gate mechanics

- Runner: Unity PlayMode tests in their own assembly, run in batchmode with a graphics device (no `-nographics`, no `-quit`): `Unity.exe -batchmode -projectPath . -runTests -testPlatform PlayMode -testCategory Gate -gateOut <dir> [-gateItems <ID prefixes>] -logFile <dir>/unity.log`. It is not QA: it never touches `Assets/Game/QaScenarios` or `ov qa`, and qa-plan.md section 7 still governs QA. It may reuse the shared capture and Labs code. Feel is measured at time scale 1.
- Committed checkout only: the runner writes the HEAD hash and marks the whole report red if the tree is dirty.
- Report: `projects/lumb/reports/gate/<short hash>/gate.md` (first line `GATE <hash> green|red: <pass>/<total>, <n> waived`, then `ID | status | measured | limit | evidence file` with red rows first), `gate.json` with the same rows, and the frames (frames are gitignored). Writing a report deletes every older report folder, so the repo holds only the latest. Status is `pass`, `fail`, `waived` or `not-run`; `not-run` counts as fail.
- Every build ticket lists the gate IDs it must turn green in its criteria. Its Worker runs only those IDs (`-gateItems`) on its committed branch and puts the report's first line in `ov done -m`. The Reviewer cannot run Unity: it opens the report for the branch head, checks the hash, scores the R items, and fails the ticket on any named ID that is not `pass` or `waived`.
- Gate ticket: one toaster ticket in the milestone with `--deps` on every other ticket in it and on no monkey ticket. Its Worker does the full run, fixes what is red in the same ticket, reruns only the red IDs, then does one last full run and calls `ov done` only when the first line says green. Autopilot releases a milestone only when all its tickets are finished, so the milestone cannot ship before the Gate ticket passes.
- Round limits are ov's own: a turn cap requeues the Worker with its State of play (3 times, no attempt spent); the Reviewer may send the ticket back until `max_attempts` (3); after either limit ov parks the ticket as waiting. The latest report is then the list of what is left. Nothing else blocks and no guard is added.
- Red items the Gate Worker cannot fix inside its ticket: `ov ask <gate ticket> -m "gate red: <IDs and one-line causes>"`, so the Overseer can open fix tickets from the list on its next pass.
- Waivers (SETTLED 2026-12-10: waived items count as green), so the gate can go green without human art or audio: only items marked waivable, plus a missing model (D-148 primitive) and a sound's character (stand-in clip). The Worker must first try the code fix (offsets, hiding, retiming, reusing an existing clip or asset), then record one line with `ov monkey add "<ID>: <what art or audio is needed>"` and list the ID as `waived` with that line. The Reviewer rejects a waiver with no attempted fix or on a functional item. Waivers never gate anything; the author reads them when they choose.
- Author-verified (SETTLED 2026-12-10): a bot cannot walk Ch1 with no pathfinding, so these families report `waived` ("author playthrough") unless the check really passes: PL-1..5, C-GUIDE, C-DEATH, CP, X-item, X-LABS, PO-feel, PO-read, CL-OPEN, F-TUNE, F-INPUT, G-SOCK, G-BLEND, L-POP, and INV and ST-LOG on the PL runs. The author plays the five runs by hand (about 2 hours) and states the result in `ov done`. A real pass stays `pass`; a real measured failure is kept in the waived row's text.
- INV and ST-LOG count only frames with a player present (300 or more), so a run that never left the menu cannot pass them.
- If time runs short, turn layers green in this order: PL, ST-LOG, INV, CL, CP, C, F, G, X, L, ST-FPS, PO, BLD. At the freeze a red report is the honest status; nothing is marked done to hide it.

## Assumptions not verified

1. A Reviewer can read files under `projects/lumb/reports/` and view PNGs (its documented tools are Read, Grep, Glob, `ov` and read-only git).
2. The Overseer opens fix tickets from an `ov ask` on the Gate ticket and adds them to its deps. If not, the parked Gate ticket with its report is the fallback.
3. A wide Gate-ticket diff passes the budget and file-size guards on `ov done`; scenes, prefabs and assets are already ignored by them.
4. PlayMode tests in batchmode render the game camera and play audio events on this machine; if frame time is not representative, ST-FPS falls back to draw-call, triangle and GC budgets per zone.
5. The Worker tool allowlist (`Bash(*Unity.exe*)`) cannot launch a built player, so BLD proves the build only; launching it is the author's ad hoc check.
6. Injected input (Input System test devices) can drive two local players for the co-op run.

## What the demo proves

One beat per pillar, and the check that covers it. A check proves the rules work. The author judges feel and look in game.

### Combat
- Beat: the lone boar at Z01 (snort, scrape, 1.5 s head-low freeze; lock-on, dodge, swap).
- Check: `Ch1BoarEncounterTests` (EditMode).

### Co-op
- Beat: two pilgrims wake on the river bank; the co-op boost ledge above the Z01 hollow.
- Check: `CoopFollowUpTests` (EditMode).

### Deeds on the body
- Beat: a wound leaves a scar at the site it was taken.
- Check: `PlayerScarsTests` (EditMode).

### Agency
- Beat: the Tana ending at Z05, with unlabelled choices and lasting outcomes.
- Check: `GuideEndingOutcomeTests` (EditMode).

### Feel
- Beat: the near-silent Z04 ring.
- Check: `Ch1ZoneLookTests` (EditMode).

### Length
Main path about 18.5 min, optional about 9 to 11 min (D-212). This is the design figure: no timed playthrough is on record.

### Review items closed without work
- M-18 (jump and crouch unused on the route): deferred to the map rework (D-208).
- M-24 (revisit and backtrack design): deferred to the map rework (D-208).
- M-42 (timing assists): dropped. No timing assists.
