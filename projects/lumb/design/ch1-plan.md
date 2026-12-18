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
- The BOW and its arrows are in the hidden chest in Scruff's hollow (`Ch1Chests` row `w1-bow`, 16 m east of marker `cue-z01-ledge`, about 4 m from the lean-to; D-175). The chest shows the standard loot glow; Interact opens the loot window and each player takes their own, which brings the quiver up to 12 arrows in total and adds none beyond that; no auto-pickup (T-847; Tana line in `coop-story-plan-final.md` section 5 row 22). She cannot draw because of the arm injury from the Z01 ghoul, not age; do not treat it as an aging seed (D-120). Swap key exists (mouse wheel / d-pad right). Swap prompt shows once per player, never mid-dialogue or in a menu.
- RULE: every lootable or collectible thing shows the loot glow (`CorpseGlow` smoke and light) while it can be taken: pickups (bow, arrow bundle, torch, letter, knife), chests, bodies, herbs, notes, sandbox table items and arrows lodged in the ground that can be retrieved. `LootGlowRuleTests` enforces it for interactables. Exception: the note inside the spade grave glows before the slab is pushed open, so the closed grave draws the eye; it can only be taken once the slab is open. The spade beside it has no glow and cannot be taken until then.
- Arrows are finite: the player carries 12 (`ArrowQuiver`, cap 30), each full draw spends one, and every arrow, whether it hits the world, hits an enemy (it falls to the ground at the hit point, the enemy is untouched and is never looted for arrows) or misses, lies on the ground with the loot glow and is picked up by walking over it (no key press). Each player has their own quiver, saved by player id (`ArrowQuiverSection`, old saves load with 12). Resting at a cairn raises each quiver to at least 12, never lowers it. Four bundles of 6 (`Ch1ArrowBundles`: `arrows-z02` to `arrows-z05`, 3 to 6 m off the road in Z02 to Z05) are a per-player deed pickup. Any damage from the player, melee or arrow, provokes the target and its pack (`HealthComponent.LastSource`). Friction: about 35% of a sword hit, about 0.8 s draw with movement slowed, small stamina cost per full draw, shielded enemies reject arrows, one gap-closer enemy forces a swap. Light affinity stays inert.
- NO HOSTILE DOGS. Scruff is only ever friendly ("aw, a dog"). Hostile animal = WILD BOAR (one charge after a tell of at least 1.5 s: snort, ground scrape, head-low freeze).
- No random mobs: every enemy has a purpose, a place, a tell and a verb (per-group lines in `ch1-zones.md`). 23 enemy bodies in 17 fixed groups (11 scene markers and 6 table groups in `Ch1ExtraEncounters`, 8 bodies of spiders and ghouls); only the Z03 well is a group of 3. The Z06 stag and the deer are cut (T-901). Fixed spawns, reset by shrine rest. No keeping deed, no flasks, no loot treadmill, essence in Ch1 comes only from Draws, first kills of mandatory enemies and a starter grant (D-159). Deed choices never carry a moral or attunement label in the UI: no good or bad, light or shade, no colour or tone that marks one option as stronger. Where a deed needs a choice, a prompt row names the plain action with a device glyph (pilgrim: Sit with him, Take the token, Walk on; ring remains: Take it, Lay it back, Leave), all in one colour (T-895). The Draw prompts are the other exception (`coop-story-plan-final.md` section 0 decision 2).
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
- Opening sequence (author 2026-12-16; `Ch1Wake`, `Ch1WakeFade`, `ScruffLead`, `ScruffLeadState`): (1) after the intro cards the screen holds black 1.5 s and fades in over 2 s on the player lying wounded (two wounds, torso and leg, of three; knockdown pose held 10 s with Scruff's growl at 7 s, once the fade-in is done and the player has lain visible for a few seconds, then a slow 2.5 s get-up at 0.4 playback); (2) the camera starts top-down (pitch 80) on the head side of the lying player looking toward the feet, and holds top-down while the player lies, then pans one eased sweep over the get-up only (yaw 180 degrees round, pitch down to rest) so it reaches the normal third person view exactly when control returns (`ThirdPersonCamera.UpdateWakeAngles`); the player gets up slowly; while they carry more than half their wound limit they walk with the Mesh2Motion `Walk_Injured` clip and cannot sprint, so the Sprint and Stamina lessons wait until a cairn rest heals them (health and stamina refill when the rest menu closes, so the recovery is seen on leaving it); and, from the first step they take, the tutorial prompt shows "You are injured. Find a place to rest." for 8 s ahead of every lesson prompt (`OnboardingLessons.OpeningPrompt`); (3) 4 s after the player is up Scruff barks twice from behind a tree, unseen; (4) 2.5 s later he comes out and moves to lead; (5) he leads 5 m ahead on the 8 m leash, barks only when the player strays 9 m off his path (10 s cooldown, 3 barks per stray) and then stands 3.5 m from the player on the path side. The timed lead bark and the fork bark are removed. A continued save skips steps 1 and 2. No new audio: the existing `scruff_bark` cue.
- Tutorial prompts (author 2026-12-17; `OnboardingLessons`, `KeyPrompts`, `RoadLessons`): every prompt names the real binding for the active device. Inventory is `I` or View. Crouch is a press on `Ctrl` or the chord LB + D-pad down, not a hold. Weapon swap is the mouse wheel or D-pad left and right. Jump uses `{Jump}`. The Inventory lesson (author 2026-12-18) shows while gear sits in the bag, says only to open the inventory, and closes when the inventory opens; a restored save closes it only when the bow was already gifted. Picking up any ranged weapon shows "You found a ranged weapon.", which clears when the inventory opens or after 6 seconds. With the bow in hand the draw lesson says only to hold the attack button to draw and release to fire. Once the ranged slot is filled and a mainhand weapon is equipped, the weapon sets lesson says melee and ranged are separate sets and names the swap input; a swap closes it. It replaces the torch swap, swap back and hand swap lessons. Opening skip holds `E` or X; the guide intro skip is `Tab` or B and shows the active device. The cairn rest opens the Journal and has no prompt of its own.
- Zone look fixes (2026-12-16, third QA round): a zone that sets no sky, ambient or fog tint now keeps the base colour (`Ch1ZoneLook.Tint`; the waystation had none and went black); Z03 has sky tint (0.9, 0.95, 1.1), ambient +0.1 and rim 0.4, Z04 sky tint (0.85, 0.95, 0.9), Z05 sky tint (0.8, 0.9, 1.2). `Ch1Look` sets reflection intensity 1, since the Aquifer sandbox built at launch left it at 0 and plain lit stone (arch slabs, obelisk) went black in the real game. On steep rock the terrain shader spares 80% of the dark-area decay black, 70% of the ground darkening and keeps 40% of the gloss, so cliffs read as moonlit rock without white glints. Exposure deltas and the clamp are unchanged.
- Cairn 1 is an ordinary cairn (T-846, author 2026-12-16): it lights on approach and offers only Rest. The place Draw from D-165 point 5 is removed with its black film, Restore, Absorb and Leave prompt, hidden ledger shift, downstream growth and Scruff eye dimming (`Ch1FirstDraw`, `DrawLedger`, `Ch1CairnFilm` deleted); the boss kneel always shows its first-use hint.
- Scruff is the Ch1 guide (D-165, T-807): he leads to cairn 1 (`ScruffLead`) and then guides along the road (`GuideFollower` route carrier `ScruffRoute`), following the nearest player; Tana does not escort. After Restore a player can take him; after Absorb he stays by her coat; after Leave he stays with her (`creatures.md` section 3).
- Dark area tendrils (`Ch1Vines`, `Ch1VinePlan`, 2026-12-16): each tendril roots 1 to 2.4 m out from its tree, deadwood or rock in the lowest surface under the start, rises out of the ground from 0.45 m below (`TendrilCrawl.Emerge`), crawls back to the anchor and climbs it (climb bias 0.9). Every point is a surface hit, so none float; a tendril that finds nothing to climb trails along the ground.
- Nobody is stranded or punished: a player still inside when the light drops gets the same sprint unlock. Any death restarts Z00 for both. Drop-in (`AddNew`, `Rejoin`) works mid-Z00 and spawns at P1.
- Tests: Z00 state machine with 1 and 2 players: kit pickup independent, sprint unlock at the light-drop, no stranded player, P2 joins mid-Z00.
- Risks for the worker: viewport claim and release on all paths; `Z00Director` must not assume one actor set (`FindAnyObjectByType` for Tana and Scruff, static `Hold` flag, `Put` only moves NPCs) and interactions take per-player input; spawn geometry for both players.

## After the opening: Tana goes ahead (T-786, author sign-off 2026-12-14)

- Once the player has sat and Tana has snapped her branch (`TanaBranch`), she says "My leg. Go on. Low Road's end." and walks the road alone. The guide no longer leads: `GuideFollower` is `Away`/`Apart`, with no stops, forks or catch-up.
- A glow mark (`GoalCue` on a `MeetingMark` at `GuideFollower.MeetingPoint`, the route end by the Z05 arena) point at the meeting place. There is no map screen in Ch1; the mark is the map mark. The edge arrow no longer points at goals: it is `ThreatCompass`, threats only (D-166 pending: red solid pulsing arrow for an enemy attacking, orange hollow arrow for an active enemy waiting to attack, off-screen only, 4 at most; a demo experiment, delete `ThreatCompass` if players dislike it). Just before the injury line "My leg. Go on. Low Road's end." Tana hands each player a drawn map (keepsake `tana-map`, "Tana's Map", granted once per player by `TanaBranch.GiveMaps`, saved with keepsakes). It is not equippable; it shows under Misc in the inventory, and selecting it shows a placeholder sketch of the road with the Low Road end marked (`TanaMapSketch`, monkey art to replace, see `ch1-placeholders.md`). The compass cue is unchanged.
- When no living player is within 30 m she is placed at the meeting point. Zone barks, beats and the dying pilgrim warning stay silent while she is apart (`Ch1Cast.GuideSilent`).
- All zones are reachable in any order the geometry allows. Reaching within 12 m of her plays the existing line "Join me when you're ready." and ends the mark; the boss fight then runs as before. No corruption reveal is added.
- Bench line: Z03 beat "Not that bench." is now "Don't sit. The cold's wrong." (no bench prop exists).

## Boss: Tana (cliff foot, about 26 m arena, about 3 min)

- Player fragility (T-806): 60 HP, no regeneration (cairn rest only), hits of 25 to 40 including Tana's, no health bar, wounds shown by screen-edge darkening and a slowed run.
- Code values: 840 HP (x PartyScaling), phases at 66% and 33%, 4 s transform, 1.6 s stagger per phase, `MinHealth` 1 so she cannot die in the fight. Windups 0.9 to 1.4 s (longer than the 0.8 s standard; kept, it is fairer).
- Attacks: Sweep and Overhead (parry; Overhead is the slow tell), Lunge (dodge, gap-closer), Tendrils (ground line, dodge), Pulse (ground ring, leave it). Pool: P1 Sweep/Overhead; P2 adds Lunge and Tendrils; P3 adds Pulse and trims to 4 attacks.
- Per-attack table (T-899; clip = `PlayerAnimator.AttackClipNames`, strike fractions are estimates until scrubbed; cue and tell in `BossTells`, `BossTellShapes`, `BossTuningData`):

| Attack | Clip | Parry | Ground tell (lives windup + active, along the aim latched at windup start) | Windup cue |
|---|---|---|---|---|
| Sweep | Axe_Combo_1 | yes | half-disc, radius = reach x scale x margin | BossSweep |
| Overhead | Club_Combo_1 | yes | forward strip, same length, half-width half the reach | BossOverhead |
| Lunge | Stab_2 | no | lane: reach plus lunge speed x active, unparryable tint | BossLunge |
| Tendrils | Stab_3 | no | existing line, 14 m | BossTendrils |
| Pulse | Sword_Block | no | existing ring, 5.5 m | BossPulse |

- Clip time follows `EnemyAttackTiming.ClipTime` so the strike frame lands at windup end (incl. phase and wipe bonus). Aim latches at windup start and survives retarget; a phase change mid-windup cancels the strike and tells. Weapons: sword and shield carry the damage and parry Sweep and Overhead. Bow punishes the Tendrils and Pulse recovery; it cannot finish her.
- Kneel at 1 HP, hitbox off. Outcomes are Restore (Y), Absorb (X) or Leave (walk 14 m away), on separate dedicated inputs, prompt only in proximity to the decision source (D-118, D-139); rules and co-op resolution in `coop-story-plan-final.md` section 6, outcome scenes in section 4.- Co-op: her attacks hit every living player, she targets the nearest, wipe resets only when all are down. Retry from S5 (about 30 m); after 2 wipes windups lengthen 0.2 s silently.
- Words: phase barks, kneel line and outcome lines are in `coop-story-plan-final.md` section 5 row 28 and section 4 (Boss). Tana's staff: on restore and leave she keeps it; on absorb it stays on the ground by her body, no keepsake (D-125, D-109). TruthLine cut from Ch1.
- Ch2 ability by outcome (D-063): restore = sense truth, absorb = sense life, leave = none. The Ch2 switchback shows a kneeling figure on leave.

## Stones

Carved name, arrows and metres, plain "Keep to the road.", then a scratched line: W1 "Someone was here." / W2 "It keeps." / W3 "Rested. Left at first light." / W4 "It listens." / W5 "Count who it kept." No W6 line, no deed-varied lines. Unconfirmed and NOT written in: the writer's Ch7 payoff "Make the road keep to you".

## Keepsake lines (final, D-124, D-126)

Bone tally "Bone tally. Not yours." / Z04 trio "A bootlace, a whistle, a wooden horse."

## Audio rules (T-887)

- Re-requesting a cue that is still fading out resumes it on its own source from its current position and volume; it never restarts.
- A gap dips music and the tension layer to 0.35 (`AudioLevels.GapMusicFloor`); the ambience bed keeps its 0.05 floor. Only player death, the boss entry and the ending take music to 0.
- A kill gap (2 s) comes only from an enemy death or a ghoul going down, never from a despawn, streaming unload, flee or rest reset. Sustained gaps exist only at the dying pilgrim, the remains ring and the kneeling choice.
- Music, tension and bed AudioSources use priority 0 so they are never culled.
- Z04 keeps its music; the near-silence comes from the remains-ring dip and the bed. The bed is `amb_silence_bed` when present, otherwise AmbTone at 30% until the author supplies one room-tone clip.
- The heartbeat and the low-health thinning fade out over 0.3 s while pause, character menu, loot window, dialogue card, journal or death overlay is open, and settle to 35% after 4 s out of combat.

## Co-op rules

Co-op is switched off for the demo (author 2026-12-18): single player only, no join prompt, no Add player 2, no second pad join. The switch is `CoopTuning.EnabledByDefault` in `Assets/Game/Player/CoopTuning.cs`; set it to `true` to bring co-op back. The co-op code and its tests stay in the repo.

Shared props are first-actor-wins with per-player records; in play the camera frames both players; prompts belong to one player; no crows. Co-op ledge cache and holdout rules are in their tickets (T-651, T-648).

## Open items for the author

1. Terms for Tripo, CGTrader, Mesh2Motion and nano banana are still unsaved (T-631, ticket file no longer present, status unverified); do not generate new assets before saving them.
2. T-634 (pending, human): decide whether the dying pilgrim, dog and guide prompts stay labelled, against the never-labelled rule above.

## Darkness extras (T-853, author decisions 2026-12-16)

- Built: player fill light when the torch is out (`TorchOutFill`, cool point light, 4 m, fades in and out), cairn ember beacon on every tall cairn (`Ch1LandmarkStone.TallCairn`), brightness calibration squares under the Brightness slider in Settings (`BrightnessMarks`, no first-run gate), threat arrow (`ThreatCompass`, see above). Enemy eye glints already exist (`CreatureEyes`).
- Not built: enemy rim light (needs a shader pass checked in the editor), path and verge markers and landmarks (dropped: markers conflict with minimal hand-holding).
- Night look retune (2026-12-16, after the QA shots read as a flat grey veil): the Brightness setting adds no black lift at its default (`Brightness.DefaultLift` 0, `MaxLift` 0.02), since a lift of 0.01 turned pure black into grey 28 of 255. The light it hid is restored instead: `Ch1_Dusk` exposure 0.9, moon intensity 1.2, ambient sky 0.42/0.48/0.58 over equator 0.33/0.38/0.46, contrast 12, saturation -10, a cool colour filter and the moon at 45 degrees; zone exposure deltas are Z01 0, Z02 0, Z03 -0.05, Z04 -0.1, Z05 -0.1 and the Hollow and Cliff foot ambient drops are only -0.1 and -0.05, since the second QA round still showed the waystation as a black slab and the cliff as black rock with glints (`Ch1ZoneLook`, clamp up to `MaxExposure` 1); moon clouds cover at least 0.3 and dim the moon to no less than 0.55 with shadow strength 0.6 (`Ch1MoonClouds`). Target: dark, eerie and corrupted, with the road, silhouettes and landmarks still readable.
