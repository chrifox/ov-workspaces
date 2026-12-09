> SUPERSEDED 2026-12-09 by D-139 and design/coop-story-plan-final.md ("follow the light": Tana lights a decoy torch, no player torch, no "Light out.", sprint unlocks at the light-drop, solo gets one ghoul). Do not build from this file.

# Ch1 Z00 "Light Out" (FINAL CANDIDATE, 2026-12-08)

Status: FINAL CANDIDATE after a four-role review (writer, director, game designer, critic: all said revise; draft 2 applied their fixes) plus a perception audit. Builds on the shipped Ch1 expansion (M-021 to M-025). Author said go on 2026-12-08: plan work and start autopilot. No tickets. If approved, it supersedes `zones.md` Z01 beats 1 and 2 and the S1 lines in beat 5, and adjusts `ch1-plan.md`.

## Why

The current opening starts on a scream the player cannot place, then a ~19 s forced-sprint run of verb drills. Nothing is at risk until Tana is on screen, and the player is pushed by a trigger, not a choice. Z00 gives the run a cause: the player watches Tana take the dark's attention onto herself, makes one small unlabelled choice, then hears her scream.

## Rules kept

Protagonist silent, no thoughts on screen. No "why do you walk". No lore. Tana dry, never thanks or explains, never dies for good. Scruff never hostile. No new enemy: the ghoul is the existing creature (player text says "ghoul", never "the Shade" alone). Player already has sword and shield. Under about 75 s. One contextual prompt only (hold interact). No fail state, no stealth verb. The torch choice records no deed (no Ch2 carry).

## Setting

A roofless toll-house at the start of the Low Road, last dusk. One fire is the only warm thing for a mile. Tana, Scruff, the player. Plank walls with gaps, a front door onto the road (east), a gap in the back wall. Fixed low shoulder camera inside; cold dusk light through the planks so the room is never fully unreadable.

## Beats

1. Chapter card over black. No scream. Wind, a coal ticking, Scruff breathing. (about 6 s)
2. Fade in. Tana's back at the hearth, rewrapping her arm (never shown). Two torches on a rack. Scruff asleep by the fire. (about 4 s)
3. The wall ticks. Through a plank gap a hand is pressed flat on the outside; the coat sleeve has its lowest button missing. Scruff lifts his head and stares at the fire, not the door. Tana, not turning, lights one torch from the fire and says: "Light out." (about 8 s)
4. Player verb: hold interact to smother the fire (one prompt, shown late). The room goes to dusk-grey. The second torch stays on the rack, unlit. (about 5 s)
5. Tana steps out the front with her torch. Outside, the shape swings toward her light and away from the door. Tana: "Stay dark." Scruff goes after her.
6. THE CHOICE (no prompt, no label, no line): the unlit torch is on the rack. Hold interact takes it and lights it from the last ember. Leave it and it stays. Neither is scolded or recorded.
7. Walk: sprint locked, free movement to the back gap. Her torchlight throws the ghoul's shadow across the planks, sliding east, always away. Shadow only, no model, no fail state. After Tana exits, wind and a cold-light shaft pull toward the back gap. If the player idles 25 s after the fire is out, the scream plays and the gap brightens. (about 12 s)
8. Out the back. Beyond the trees her light shrinks, drops, goes out. Three seconds of silence, no music.
9. The scream, first and loudest, then a short snarl. Control is never taken: the player runs on a held sprint into the trimmed forest run. (Z00 is about 55 to 60 s from fade-in to scream.)

## What the torch changes

- Carried: the player has light for the rest of the run, and at the cairn the ghoul turns on the player first (light draws it, as in `creatures.md` and the Z03 torch lure). The player arrives carrying fire.
- Left: a darker run (cold dusk, fog), and Scruff and Tana take the ghoul's attention. The fight is not easier or harder in clear rate by more than about 15 points; it only reads differently.
- Either way: Tana does not comment. The torch is dropped or snuffed at the settle. Keep it out of the boss and do not reuse the cairn torch as a boss prop.

## Handoff to the forest run

Forest run drops from about 19 s to about 14 s: keep the first log (2b), the tree fall (2d, it now falls behind the player) and the blind crest (2f). Cut the weave drill (2c), the log-and-alders combo (2e) and the second scream. Z00 absorbs the forced sprint start. Tana's torch went east down the road, so the cairn is about 100 m on and the scream is distant.

At the cairn: a snuffed torch lies near Tana (the one the player watched go out). Scruff engages the moment the ghoul turns. Nothing about why is spoken.

## S1 copy edits (edit to an approved beat)

Replace "You came when I screamed. Nobody does that." with "I said stay dark." Drop "Took your time." Keep the rest of the four lines. Carried-torch players get no extra line.

## Pacing

0:00 card, 0:06 fade in, ~0:25 fire out, ~0:45 Tana gone, ~0:58 scream, ~1:12 crest, ~1:15 first fight (was about 0:35 into a no-stakes run). Settle and S1 end near 2:20 to 3:00.

## Fair-play seeds

- Wrapped arm: never shown in Z00, seen at the cairn.
- Torch: lit by Tana, carried out, seen going out. "Who lit it" is now answered (Tana did). Keep the "why" open. The line "who lit the torch stays unanswered" in `zones.md` Z01 beat 5 (line 40) and the Open note (line 55) is cut. The S1 lines live in `Assets/Game/Regions/LowRoad/GuideLines.cs:73-76`.
- The ghoul is a person the dark has finished: only a shadow and the hand and sleeve in the plank gap; the missing lowest button pays off the Bone Button keepsake ("Off a coat. Not yours.") with no line. No boots, no inspection text.
- The hand on the plank is NOT warm and is never an echo of the Z04 unaged hand; do not touch or inspect it.

## Open (decide before approval)

- DECIDED: the player starts inside the toll-house at about x=26, the house spans x 14 to 38 on the run path, the first log (`run-jump-1`) shifts east. Geometry: player faces the front door (east); Tana exits east; the back gap is on the north or south wall and leads round to the road east of the house. Ticket 1 owns the spawn: `OpeningObstacles.RunStartMap` and `RunHeadingMap` must read the marker (today hard-coded (14,226) and `Ch1Launch.FaceOpening` teleports to it). `SkipForcedSprint` on: Z00 plays, the scream hand-off uses a normal sprint, not a held one.
- Death or reload during Z00 restores to the toll-house start (`Ch1Level` spawn and respawn, `Ch1OpeningFight` snapshot pattern).
- Z00 copy (two Tana lines) goes through the T-653 copy pass.

## Parked

- Perception already exists (`EnemyBrain.CanNotice`: sense circle plus vision cone by stealth stance). It may need upgrading (for example a visible head-turn tell), not yet scoped. Not in Z00; the ghoul is drawn by light and sound, not sight. Revisit for Z02 sleepers and Z03 boars.
- Relight-the-hearth choice (critic) and the arm-grip hold (rejected: spoils the unseen-arm seed).

## Build reuse and size (M)

Reuse: `PlayerForcedSprint.Begin` (held-sprint handoff), `DeathOverlay`, `Ch1OffRoadFog`, `GuideFollower`, `OpeningTreeFall`, `Ch1Level` spawn. New: a small `Z00Director` (scripted Tana/Scruff/shadow, torch pickup, scream trigger; estimate 300 to 500 lines), a toll-house set, a camera override, a smother-fire interaction, a pickup-and-light torch interaction, marker kinds in `mkch1.mjs` (`z00-hearth`, `z00-exit`). No new enemy AI. Art: interior set, torch prop on rack, a sleeve in a gap, shadow quad.

## Perception audit (2026-12-08, read-only)

Exists: `EnemyBrain.CanNotice` (sense circle by stance 5/10/15 m plus 110 degree vision cone), Suspicious 0.8 s, Investigate to noise, `ListenPause`, `SenseTell`, boar `Charger` freeze, `Ch1TorchLure` for the Z03 ruin ghoul, `PerceptionDebug` rings. Gaps, ranked: (1) no line of sight, walls never block noticing (`Combat/LineOfSight.IsClear` exists but enemies do not use it); (2) sleepers are only a 0.5 sense scale, no Asleep state, pose or wake tell, and they keep a vision cone; (3) no alert tell on Suspicious (snort, scrape, 1.5 s head-low freeze; `ChargeFreeze` is 0.5 s and the per-boar override is lone-boar only); (4) no light and heat stimulus; (5) investigate goes to the noise, not the last seen position. Tests at risk: `ListenSenseTests` (positional `CanNotice` and `Noticed`), `EnemyAlertTests` (loops every `EnemyState`), `EnemyBrainTests`. New parameters go last with defaults; a new state must update the `IsUnaware` test.

## Work plan (one milestone, M-026)

Merge-friendly: few wide tickets, per the no-splitting rule. Order by dependency.

1. Z00 map and set: markers in `mkch1.mjs` (`z00-hearth`, `z00-exit`, `z00-spawn`), toll-house built from primitives and existing CC0 props (wall torch, campfire, torch), possible spawn shift east, regenerate scene, copy to `Assets/Resources/Ch1/ch1.scene.json`, validate. Decide spawn: terrain west of x=14 or move spawn to about x=40 and shift the first log.
2. Z00 director: depends on 1. `Z00Director` (scripted Tana, Scruff and ghoul shadow), smother-fire and take-torch interactions, the unlabelled torch choice with carried/left effect on the cairn ghoul, held-sprint handoff, trimmed forest run (drop 2c, 2e, second scream), chapter card without scream, scream after silence, S1 copy edits ("I said stay dark."), death and reload restore, `SkipForcedSprint` honoured, idle-in-room fallback. Update `Ch1Level` spawn. Tests.
3. Perception A: line of sight (vision cone requires a clear linecast, sense circle ignores it), last-known-position search, `PerceptionDebug` shows state and LOS. Fix tests. Independent of 1 and 2.
4. Perception B: depends on 3 (same files). Asleep state for sleepers (sense only, no vision, lying pose, wake tell) and a per-species alert tell on Suspicious (boar: snort, scrape, 1.5 s head-low freeze, configurable). Update `EnemyAlertTests`.
5. Docs: `zones.md` Z01 beats 1 and 2, S1 lines, `ch1-plan.md` Z00 row. Done by the author's assistant in this session, not a ticket.

No playtest tickets (author playtests ad hoc). No human tickets. Autopilot on after tickets exist.

## Co-op, launch and QA rules (director review)

- P1 gets the smother prompt and torch choice; P2 spawns beside P1 (`SecondPlayerOffset`) and may hold interact too. Smother completes when either finishes. Torch carried or left is a per-player flag (the cairn ghoul targets a carrier). The scream fires when the first player passes `z00-exit`.
- Hook Z00 into `Ch1Launch.Start` after `IntroCards` and before `FaceOpening`; skip it when a Continue save exists (as the opening already does).
- Removing 2c and 2e deletes `OpeningWeave` use and the combo obstacle and their `OpeningRunMathTests`. Keep `OpeningTreeFall`. Update `PlayerForcedSprintTests`, `Ch1LaunchTests` and `Ch1SceneTests` if they break.
- Ticket 1 owns `mkch1.mjs` and `ch1.scene.json`; ticket 2 must not touch either. After ticket 1 add one `world` QA row for Ch1 Z00 and check the Z01 Road Start shot still frames. Do not touch other rows.
- Ticket 2 uses new files per concern (`Z00Director.cs`, `Z00Torch.cs`, `Z00Interactions.cs`) and only small hook edits in `Ch1Launch` and `Ch1OpeningFight*` (already 785 lines across 7 partials).

## Co-op design for Z00 (reviewed 2026-12-08; author: co-op must feel as considered as solo)

Principle: nothing in Z00 is gated on a second player and nothing is solo-only. Two players are two people Tana turns to.

- Presence: both players are placed by `Ch1Level.Start` at spawn plus 1.5 m right, before the intro cards end, so P2 exists from frame one (no race). The `z00-spawn` marker needs 1.5 m clear to its right inside the house, away from the hearth and rack. When Z00 is skipped (Continue, no director) `FaceOpening` must teleport both players consistently.
- Camera: the game is split screen with one camera per player (`PlayerViewports`); there is no shared camera. Z00 claims one shared full-screen viewport with `PlayerViewports.Claim` (as `OpeningDirector` does) for the fixed shot, and releases it at the run handoff on every exit path (restart, finish). Do not rely on `CoopFraming`. Check P2's HUD and prompt while the claim is active.
- Smother: progress is shared and per hold. Either or both may hold interact; one player takes about 4 s, both about 2.5 s. Letting go or dropping out only pauses it. If nobody holds within 20 s of "Light out.", Tana smothers it herself. No fail state.
- Torch (the co-op beat): the rack holds three torches in co-op, Tana's plus one per present player; solo holds two. Each player takes and lights only their own (per-player flag keyed by player index, never first-actor-wins). A late joiner finds their torch still on the rack until Tana exits. At the cairn: both carry, the ghoul turns on the nearer carrier; only one carries, that player is the target and the other flanks; neither carries, Scruff engages first.
- Tana's lines play once for the pair. She looks at the first player to move; Scruff follows Tana, never a player. "Together." is not used here.
- Exit and scream: either player passing `z00-exit` triggers the scream; a player still inside gets the same sprint, held (or normal with `SkipForcedSprint`). Nobody is stranded or punished.
- Failure: any death restarts Z00 for both. Carrier flags survive drop and rejoin. Drop-in (`AddNew`, `Rejoin`) works mid-Z00 and spawns at P1.
- Tests: Z00 state machine with 1 and 2 players: smother time, per-player torch flag, scream on first exit, no stranded player, P2 joins mid-Z00, P2 drops while carrying, nobody smothers.
- Risks for the worker: viewport claim and release on all paths; `Z00Director` must not assume one actor set (`FindAnyObjectByType` for Tana and Scruff, static `Hold` flag, `Put` only moves NPCs) and interactions take per-player input; spawn geometry for both players. `Z00Director.cs` and `Z00Torch.cs` already exist on the ticket branch: extend, do not restart.
