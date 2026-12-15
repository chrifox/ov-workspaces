# Ch1 plan

Status: current as of 2026-12-09

> **AMENDMENT 2026-12-12 (D-161, author answers after the opening review). Wins over D-155 and every older line where they conflict.**
> - Walk from the Snett to the fight: no protagonist inner text. Only inspectable item text (bread bundle, child's cup at the cart, boot) plus the five `OpeningWalkBeats`.
> - Draw ending is restored: the cairn lights after the first Draw and Tana says one dry line in her own voice (six words or fewer, no explaining). The line is "That's a new one." (D-163). The first time she sees another cairn light she asks once, "It's you lighting them?", the only question she asks.
> - Solo opening has three ghouls (G1 plus two extras), messy and gritty on purpose; Tana must read as capable and overpowered, not weak. `z01-ambush-final.md` is the tuning source.
> - Kit: solo player holds a torch only. Co-op P2 has sword and shield equipped and a torch in the bag. After Tana is knocked down the player picks up her gear and fights with it.
> - Torch hit: lit torch staggers and does small damage; unlit torch does small damage and never staggers.
> - Dodge is taught by a prompt on the first ghoul lunge. No forced fail state.
> - Staff: Tana starts without one. After the fight the player helps her to the cairn; once she has recovered she stands and snaps a branch off a nearby tree, and that is her staff. No staff lies at the crest.

> **AMENDMENT 2026-12-10 (D-155, after the author's solo playtest). Where this conflicts with the text below, the amendment wins.**
> - Kit: Tana starts with a lit torch, a shield and a sheathed sword and no staff. The solo player starts with a lit torch only (no sword, no shield). Co-op P1 matches solo; co-op P2 starts with sword and shield and a torch in their inventory (not held). A player holding a torch drops it, lit if it was lit, only when they take Tana's sword, and can pick it up again from the ground.
> - Z00: Tana leaves for a staged reason (not a vanish) and the player follows the scream. No forced sprint; the Hold Shift prompt only shows when sprint works.
> - Z01 fight: until the player arrives Tana trades blows with the ghoul in view (it bites and she reels, she swings her sword and it flinches); then the ghoul tears off Tana's shield, she draws her sword, it knocks her down, she has already dropped her torch on the road to draw her sword, the ghoul then turns on the player, and her sword flies to the player, who takes her gear and wins. The Draw ending is unchanged. Solo has one ghoul and no second shade. A targeting tutorial teaches lock-on.
> - Cairn: Tana tells the player to keep her sword and shield, then snaps a branch from a nearby tree as her staff for the rest of the chapter. Her dropped torch stays on the road and is removed once she rests; no torch relights at the cairn.
> - Ghoul jump slam: 1 in 5 and only as a gap closer after a long run; never in melee or as the first attack.
> - Light: only torches and cairns emit light. The Cave PlayerGlow never applies in Ch1 (TorchFire, T-729).
> - Menus: pilgrim cards show the names Elias and Alma. Captions default off.

Rules, boss, Tana's voice, stones, keepsakes, co-op and the Z00 opening for Chapter 1. Zone geography and shots: `ch1-zones.md`. Beat sheet with exact lines, timings and 1P/2P columns, and the Draw mechanics: `coop-story-plan-final.md` (master record with D-139). This file does not repeat them.

## Rules (author decisions)

- Solo player STARTS with a torch only (D-164); the sword and shield come from Tana's dropped gear in the Z01 fight. No cairn sword, no sword pull, no shield-gift line.
- Tana gives the BOW at waymark stone W1 (line in `coop-story-plan-final.md` section 5 row 22). She cannot draw because of the arm injury from the Z01 ghoul, not age; do not treat it as an aging seed (D-120). Swap key exists (mouse wheel / d-pad right). Swap prompt shows once per player, never mid-dialogue or in a menu.
- Arrows unlimited. Friction: about 35% of a sword hit, about 0.8 s draw with movement slowed, small stamina cost per full draw, shielded enemies reject arrows, one gap-closer enemy forces a swap. Light affinity stays inert.
- NO HOSTILE DOGS. Scruff is only ever friendly ("aw, a dog"). Hostile animal = WILD BOAR (one charge after a tell of at least 1.5 s: snort, ground scrape, head-low freeze).
- No random mobs: every enemy has a purpose, a place, a tell and a verb (`Docs/ch1-encounters.md`). 8 mandatory enemies (limit 10). At most one 3 to 5 group. Fixed spawns, reset by shrine rest. No keeping deed, no flasks, no loot treadmill, essence in Ch1 comes only from Draws, first kills of mandatory enemies and a starter grant (D-159). Deed choices are never labelled in the UI; the Draw prompts are the exception (`coop-story-plan-final.md` section 0 decision 2).
- Tana: dry, plain, never thanks, begs or explains. Her lines shorten and sharpen by zone; her corruption advances with main-path progress only, never detour time. No timers. On a detour she says "Go on. I'll catch up." and never scolds. Full voice rules: `coop-story-plan-final.md` section 4.
- Landmark: a black SCAR down the cliff face to the boss arena, visible from Z03, thicker at each waymark. No Tana silhouette; she always walks beside you.
- Fair-play seeds that must not be spoiled: clean spring (Z02, no inspect text, no stone line), unaged hand (Z04, never inspected or touched), nothing eats the dead. "Fair-play seed" = an early clue that makes a later twist feel fair.
- "Keep to the road" is always plain in Ch1; its inversion is reserved for Ch7. No "why do you walk" line.
- Z00 prompts: after the light-drop, Hold Shift once; the Shift prompt never shows while sprint is locked (D-139).
- Keep Tana's snuffed torch out of the boss; do not reuse the cairn torch as a boss prop.
- Planning rule: a milestone contains only worker tickets, and worker tickets do not depend on human tickets unless the work really cannot start without them. Creating or assigning a ticket to an active milestone auto-readies drafts.

## Z00 opening ("follow the light", D-139)

Beats, lines and timings: `coop-story-plan-final.md` section 5 rows 1-11. Zone and run geometry: `ch1-zones.md` Z01.

Rules kept: protagonist silent, no thoughts on screen. No lore. Tana dry, never thanks or explains, never dies for good. Scruff never hostile. No new enemy: the ghoul is the existing creature (player text says "ghoul", never "the Shade" alone). Player already has sword and shield. No fail state, no stealth verb. No player torch; Tana is the only light owner.

Setting: the Snett, plank walls with gaps, a front door onto the road (east). Fixed low shoulder camera inside; cold moon light through the planks so the room is never fully unreadable.

Fair-play seeds: the ghoul is a person the dark has finished: only a shadow and the hand and sleeve in the plank gap (the missing lowest button pays off the Bone Button, chain in `coop-story-plan-final.md` section 3). No boots, no inspection text. The hand on the plank is NOT warm and is never an echo of the Z04 unaged hand; do not touch or inspect it.

Build notes:
- Z00 hooks into `Ch1Launch.Start` after `IntroCards` and before `FaceOpening`; skipped when a Continue save exists (as the opening already does).
- Player starts inside at about x=26 (marker `z00-spawn`); markers `z00-hearth`, `z00-exit`, `z00-spawn`. `OpeningObstacles.RunStartMap` and `RunHeadingMap` read the marker. The first log (`run-jump-1`) sits east of the house.
- Death or reload during Z00 restores to the Snett start (`Ch1Level` spawn and respawn, `Ch1OpeningFight` snapshot pattern).
- The trimmed run removes `OpeningWeave` use, the combo obstacle and their `OpeningRunMathTests`; keep `OpeningTreeFall`. Update `PlayerForcedSprintTests`, `Ch1LaunchTests` and `Ch1SceneTests` if they break.
- Reuse: `DeathOverlay`, `Ch1OffRoadFog`, `GuideFollower`, `OpeningTreeFall`, `Ch1Level` spawn. `Z00Director.cs` exists and is edited, not rewritten.
- Scene data: `mkch1.mjs` generates `design/maps/ch1-low-road.scene.json` (never hand-edit); `Assets/Resources/Ch1/ch1.scene.json` is a copy and `Ch1SceneLoader` reads markers generically by kind. `plan_svg.py` silently ignores unknown marker kinds until unity-tools T-010 lands, so new markers do not show on the plan map.

Co-op for Z00 (principle: nothing in Z00 is gated on a second player and nothing is solo-only; two players are two people Tana turns to):
- Presence: both players are placed by `Ch1Level.Start` at spawn plus 1.5 m right (`SecondPlayerOffset`), before the intro cards end, so P2 exists from frame one (no race). The `z00-spawn` marker needs 1.5 m clear to its right inside the house, away from the hearth. When Z00 is skipped (Continue, no director) `FaceOpening` must teleport both players consistently.
- Camera: the game is split screen with one camera per player (`PlayerViewports`); there is no shared camera. Z00 may claim one shared full-screen viewport with `PlayerViewports.Claim` (as `OpeningDirector` does) for the fixed shot, and releases it at the run handoff on every exit path (restart, finish). Do not rely on `CoopFraming`. Check P2's HUD and prompt while the claim is active.
- Scruff is the Ch1 guide (D-165, T-807): he leads to cairn 1 (`ScruffLead`) and then guides along the road (`GuideFollower` route carrier `ScruffRoute`), following the nearest player; Tana does not escort. After Restore a player can take him; after Absorb he stays by her coat; after Leave he stays with her (`creatures.md` section 3).
- Nobody is stranded or punished: a player still inside when the light drops gets the same sprint unlock. Any death restarts Z00 for both. Drop-in (`AddNew`, `Rejoin`) works mid-Z00 and spawns at P1.
- Tests: Z00 state machine with 1 and 2 players: kit pickup independent, sprint unlock at the light-drop, no stranded player, P2 joins mid-Z00.
- Risks for the worker: viewport claim and release on all paths; `Z00Director` must not assume one actor set (`FindAnyObjectByType` for Tana and Scruff, static `Hold` flag, `Put` only moves NPCs) and interactions take per-player input; spawn geometry for both players.

## After the opening: Tana goes ahead (T-786, author sign-off 2026-12-14)

- Once the player has sat and Tana has snapped her branch (`TanaBranch`), she says "My leg. Go on. Low Road's end." and walks the road alone. The guide no longer leads: `GuideFollower` is `Away`/`Apart`, with no stops, forks or catch-up.
- A glow mark and an always-visible compass arrow (`GoalCue` on a `MeetingMark` at `GuideFollower.MeetingPoint`, the route end by the Z05 arena) point at the meeting place. There is no map screen in Ch1; the mark and compass are the map mark. Just before the injury line "My leg. Go on. Low Road's end." Tana hands each player a drawn map (keepsake `tana-map`, "Tana's Map", granted once per player by `TanaBranch.GiveMaps`, saved with keepsakes). It is not equippable; it shows under Misc in the inventory, and selecting it shows a placeholder sketch of the road with the Low Road end marked (`TanaMapSketch`, monkey art to replace, see `ch1-placeholders.md`). The compass cue is unchanged.
- When no living player is within 30 m she is placed at the meeting point. Zone barks, beats and the dying pilgrim warning stay silent while she is apart (`Ch1Cast.GuideSilent`).
- All zones are reachable in any order the geometry allows. Reaching within 12 m of her plays the existing line "Join me when you're ready." and ends the mark; the boss fight then runs as before. No corruption reveal is added.
- Bench line: Z03 beat "Not that bench." is now "Don't sit. The cold's wrong." (no bench prop exists).

## Boss: Tana (cliff foot, about 26 m arena, about 3 min)

- Player fragility (T-806): 60 HP, no regeneration (cairn rest only), hits of 25 to 40 including Tana's, no health bar, wounds shown by screen-edge darkening and a slowed run.
- Code values stay: 360 HP (x PartyScaling), phases at 66% and 33%, 4 s transform, 1.6 s stagger per phase, `MinHealth` 1 so she cannot die in the fight. Windups 0.9 to 1.4 s (longer than the 0.8 s standard; kept, it is fairer).
- Attacks: Sweep and Overhead (parry; Overhead is the slow tell), Lunge (dodge, gap-closer), Tendrils (ground line, dodge), Pulse (ground ring, leave it). Pool: P1 Sweep/Overhead; P2 adds Lunge and Tendrils; P3 adds Pulse and trims to 4 attacks.
- Weapons: sword and shield carry the damage and parry Sweep and Overhead. Bow punishes the Tendrils and Pulse recovery; it cannot finish her.
- Kneel at 1 HP, hitbox off. Outcomes are Restore (Y), Absorb (X) or Leave (walk 14 m away), on separate dedicated inputs, prompt only in proximity to the decision source (D-118, D-139); rules and co-op resolution in `coop-story-plan-final.md` section 6, outcome scenes in section 4. Boss code (`GuideBoss`, `Ch1Outcomes`, the 11 `GuideBossTests`) stays untouched.
- Co-op: her attacks hit every living player, she targets the nearest, wipe resets only when all are down. Retry from S5 (about 30 m); after 2 wipes windups lengthen 0.2 s silently.
- Words: phase barks, kneel line and outcome lines are in `coop-story-plan-final.md` section 5 row 28 and section 4 (Boss). Tana's staff: on restore and leave she keeps it; on absorb it stays on the ground by her body, no keepsake (D-125, D-109). TruthLine cut from Ch1.
- Ch2 ability by outcome (D-063): restore = sense truth, absorb = sense life, leave = none. The Ch2 switchback shows a kneeling figure on leave.

## Tana's urgency curve

Z01 W1 "Take it. Can't draw it." / Z02 silent on entry; "Leave him." only within 14 m of the dying pilgrim while he is alive and a player is undecided; "There is another cairn ahead. I will rest when we reach it.", then at the next cairn she reaches with the player (S2, else S3) she sits by it, waits, says "Sit. Breathe. Then we go." and stands / Z03 no entry line / Z04 "Walk.", then "Stopping is how they died.", then at her halt "I brought them this far." and she walks on / Z05 "Eyes front." / boss "Back."

## Stones

Carved name, arrows and metres, plain "Keep to the road.", then a scratched line: W1 "Someone was here." / W2 "It keeps." / W3 "Rested. Left at first light." / W4 "It listens." / W5 "Count who it kept." No W6 line, no deed-varied lines. Unconfirmed and NOT written in: the writer's Ch7 payoff "Make the road keep to you".

## Keepsake lines (final, D-124, D-126)

Bone Button "Off a coat. Not yours." (one source: the restored ghoul, `coop-story-plan-final.md` section 3) / Bone tally "Bone tally. Not yours." / Z04 trio "A bootlace, a whistle, a wooden horse."

## Co-op rules

Shared props are first-actor-wins with per-player records; in play the camera frames both players (Z00 may claim one shared viewport, see above); prompts belong to one player; no crows. When the pair splits, Tana says "Stay close." once (`coop-story-plan-final.md` section 7). Co-op ledge cache and holdout rules are in their tickets (T-651, T-648).

## Open items for the author

1. Terms for Tripo, CGTrader, Mesh2Motion and nano banana are still unsaved (T-631, ticket file no longer present, status unverified); do not generate new assets before saving them.
2. T-634 (pending, human): decide whether the dying pilgrim, dog and guide prompts stay labelled, against the never-labelled rule above.
