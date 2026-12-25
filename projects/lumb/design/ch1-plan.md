# Ch1 plan

Status: current as of 2026-12-19. The Snett, Z00, Tana-escort and Tana-gear opening was dropped (D-165, D-182) and removed from this file.

> **AMENDMENT 2026-12-19 (D-182, author discrepancy review). Wins over every older line in this file on start kit.**
> - D-184, D-201, D-202: Chapter 1 gets more NPCs than the demo had: a new kneeling pilgrim (teaches the Draw; not a Draw target, and no first Draw is forced), a gravedigger tied to the spade, a waystation keeper, and a couple more spread along the road; the dying pilgrim and Orrin Pell are fleshed out, and the dying pilgrim stays a non-Draw deed. Placement for now (D-208): Z01 end a pilgrim passing the other way, Z02 the gravedigger at the spade grave, Z03 the waystation keeper at the S3 rest, Z04 before the ring the kneeling pilgrim who teaches the Draw, Z05 nobody; the author may change this when the map is reworked. Their lines are open; the six-word line rule stays and the fixed line cap is dropped (D-205); the no-names rule and the Orrin Pell stand-in are reviewed with it.
> - The player wakes gearless (D-165). A sword and a shield lean against cairn 1, set there as if left on purpose, not lying on the ground. Each player takes their own with Interact (loot glow rule applies).
> - They are the Road Sword and the Plank Shield. No other chest holds a plain sword or Plank Shield, so there are no duplicates; the small shield, heater shield, falchion, shortsword, dagger, axe, mace and bow chests stay as distinct finds.
> - The filleting knife by the fishing basket stays as the fallback weapon.
> - Tana's dropped gear, the torch-only solo kit and the co-op P2 sword and shield kit are dropped.

Rules, boss, Tana's voice, stones, keepsakes, co-op and the opening for Chapter 1. Zone geography and shots: `ch1-zones.md`. Beat sheet with exact lines, timings and 1P/2P columns, and the Draw mechanics: `coop-story-plan-final.md` (master record with D-139). This file does not repeat them.

## Rules (author decisions)

- The player starts gearless (D-165). The Road Sword and Plank Shield lean against cairn 1, set there on purpose, and each player takes their own (D-182). The filleting knife by the fishing basket is the fallback.
- The BOW and its arrows are in the hidden chest in Scruff's hollow (`Ch1Chests` row `w1-bow`, 16 m east of marker `cue-z01-ledge`, about 4 m from the lean-to; D-175). The chest shows the standard loot glow; Interact opens the loot window and each player takes their own, which brings the quiver up to 12 arrows in total and adds none beyond that; no auto-pickup (T-847; `coop-story-plan-final.md` section 5 row 22). Swap key exists (mouse wheel / d-pad right). Swap prompt shows once per player, never mid-dialogue or in a menu.
- RULE: every lootable or collectible thing shows the loot glow (`CorpseGlow` smoke and light) while it can be taken: pickups (bow, arrow bundle, torch, letter, knife), chests, bodies, herbs, notes and sandbox table items. `LootGlowRuleTests` enforces it for interactables. Exception: fired arrows never glow, on the ground or in a body (T-1040); arrow bundles keep the glow. Second exception: the note inside the spade grave glows before the slab is pushed open, so the closed grave draws the eye; it can only be taken once the slab is open. The spade beside it has no glow and cannot be taken until then.
- Arrows are finite: the player carries 12 (`ArrowQuiver`, cap 30), each full draw spends one, and fired arrows never glow. An arrow that lands on an enemy stays in the struck body part; once the enemy is dead for good (not a downed ghoul), "Take arrows" (Interact) takes as many as the quiver holds and the body waits for the rest (T-1040). Shield-blocked arrows, hits on anything else and world hits stay in the world and are picked up by walking over them (no key press). Each player has their own quiver, saved by player id (`ArrowQuiverSection`, old saves load with 12). Resting at a cairn raises each quiver to at least 12, never lowers it. Four bundles of 6 (`Ch1ArrowBundles`: `arrows-z02` to `arrows-z05`, 3 to 6 m off the road in Z02 to Z05) are a per-player deed pickup. Any damage from the player, melee or arrow, provokes the target and its pack (`HealthComponent.LastSource`). Friction: about 35% of a sword hit, about 0.8 s draw with movement slowed, small stamina cost per full draw, shielded enemies reject arrows, one gap-closer enemy forces a swap. Light affinity stays inert.
- Gain notices (T-1049): every gain (gear, materials, herbs, keepsakes, arrows, journal entries, letters) shows "Gained: <name>" to the player who got it; party-wide journal unlocks (zone cards) show to both. Each player has up to 4 stacked, the rest queue, each stays at least 2.4 s, identical gains merge with a count, and they wait while a menu, dialogue, pause, loading, opening or cutscene is up. A bundle taken with a full quiver says "Quiver full". Loading a save, gear moved to the bag, cairn arrow refills and Labs setup are silent. Essence and zone banners are not part of the queue.
- NO HOSTILE DOGS. Scruff is only ever friendly ("aw, a dog"). Hostile animal = WILD BOAR (one charge after a tell of at least 1.5 s: snort, ground scrape, head-low freeze).
- No random mobs: every enemy has a purpose, a place, a tell and a verb (per-group lines in `ch1-zones.md`). Every fight is a scene marker (T-962; ramp in `ch1-zones.md`). The Z06 stag and the deer are cut (T-901). Fixed spawns, reset by shrine rest. No keeping deed, no flasks, no loot treadmill, essence in Ch1 comes only from Draws, first kills of mandatory enemies and a starter grant (D-159). Deed choices never carry a moral or attunement label in the UI: no good or bad, light or shade, no colour or tone that marks one option as stronger. Where a deed needs a choice, a prompt row names the plain action with a device glyph (pilgrim: Sit with him, Take the token, Walk on; ring remains: Take it, Lay it back, Leave), all in one colour (T-895). The Draw prompts are the other exception (`coop-story-plan-final.md` section 0 decision 2).
- Tana: dry, plain, never thanks, begs or explains. She is met only at the arena (D-165); no timers. Full voice rules: `coop-story-plan-final.md` section 4.
- Landmark: a black SCAR down the cliff face to the boss arena, visible from Z03, thicker at each waymark. No Tana silhouette.
- Fair-play seeds that must not be spoiled: clean spring (Z02, no inspect text, no stone line), unaged hand (Z04, never inspected or touched), nothing eats the dead. "Fair-play seed" = an early clue that makes a later twist feel fair.
- "Keep to the road" is always plain in Ch1; its inversion is reserved for Ch7. No "why do you walk" line.
- Keep Tana's snuffed torch out of the boss; do not reuse the cairn torch as a boss prop.
- Planning rule: a milestone contains only worker tickets, and worker tickets do not depend on human tickets unless the work really cannot start without them. Creating or assigning a ticket to an active milestone auto-readies drafts.

## Opening: wake and Scruff lead (D-165)

Beats, lines and timings: `coop-story-plan-final.md` section 5 rows 1-11. Zone and run geometry: `ch1-zones.md` Z01.

Rules kept: protagonist silent, no thoughts on screen. No lore. Tana dry, never thanks or explains, never dies for good. Scruff never hostile. No new enemy: the ghoul is the existing creature (player text says "ghoul", never "the Shade" alone). The player wakes gearless and takes the sword and shield from cairn 1 (D-182). No fail state, no stealth verb. No player torch.

Build notes:
- Scene data: `mkch1.mjs` generates `design/maps/ch1-low-road.scene.json` (never hand-edit); `Assets/Content/Ch1/ch1.scene.json` is a copy and `Ch1SceneLoader` reads markers generically by kind. `plan_svg.py` silently ignores unknown marker kinds until unity-tools T-010 lands, so new markers do not show on the plan map.

- Opening sequence (author 2026-12-16; `Ch1Wake`, `Ch1WakeFade`, `ScruffLead`, `ScruffLeadState`): (1) Decision (T-983, 2026-12-24, replaces the top-down wake): after the intro cards a code-built Timeline (`WakeDirector`) plays Black 1.5 s, CloseUp 5.5 s (65 mm, 0.8 m from the face, shallow depth of field, heavy-lid beats 0, 35, 10, 75 percent open, a groan), Establishing 3 s (wide dusk shot, pilgrim alone), Rise 5 s (the existing get-up), LookAround 4 s (`Look Around` clip while the camera blends to the gameplay rig) and a 0.3 s settle, then one `OpeningFinished` signal returns input, HUD, lessons, music and heartbeat together; the player lies wounded (two wounds, torso and leg, of three); (2) holding Tab or East for 1 s skips from any phase to the same end state, Reduce Motion cuts instead of blending, Continue goes straight to control, co-op plays both viewports on one clock, and Labs has "Ch1 Replay wake"; 3 s after the signal Scruff growls; while they carry more than half their wound limit they walk with the Mesh2Motion `Walk_Injured` clip and cannot sprint, so the Sprint and Stamina lessons wait until a cairn rest heals them (health and stamina refill when the rest menu closes, so the recovery is seen on leaving it); and, from the first step they take, the tutorial prompt shows "You are injured. Find a place to rest." for 8 s ahead of every lesson prompt (`OnboardingLessons.OpeningPrompt`); (3) 4 s after the signal Scruff barks twice from behind a tree, unseen; (4) 2.5 s later he comes out and moves to lead; (5) he leads 5 m ahead on the 8 m leash, barks only when the player strays 9 m off his path (10 s cooldown, 3 barks per stray) and then stands 3.5 m from the player on the path side. The timed lead bark and the fork bark are removed. A continued save skips steps 1 and 2. No new audio: the existing `scruff_bark` cue.
- Tutorial prompts (author 2026-12-17; `OnboardingLessons`, `KeyPrompts`, `RoadLessons`): every prompt names the real binding for the active device. Inventory is `I` or View. Crouch is a press on `Ctrl` or the chord LB + D-pad down, not a hold. Weapon swap is the mouse wheel or D-pad left and right. Jump uses `{Jump}`. The Inventory lesson (author 2026-12-18) shows while gear sits in the bag, says only to open the inventory, and closes when the inventory opens; a restored save closes it only when the bow was already gifted. Picking up any ranged weapon shows "You found a ranged weapon.", which clears when the inventory opens or after 6 seconds. With the bow in hand the draw lesson says only to hold the attack button to draw and release to fire. Once the ranged slot is filled and a mainhand weapon is equipped, the weapon sets lesson says melee and ranged are separate sets and names the swap input; a swap closes it. It replaces the torch swap, swap back and hand swap lessons. Opening skip holds `E` or X; the guide intro skip is `Tab` or B and shows the active device. The cairn rest opens the Journal and has no prompt of its own.
- Zone look fixes (2026-12-16, third QA round): a zone that sets no sky, ambient or fog tint now keeps the base colour (`Ch1ZoneLook.Tint`; the waystation had none and went black); Z03 has sky tint (0.9, 0.95, 1.1), ambient +0.1 and rim 0.4, Z04 sky tint (0.85, 0.95, 0.9), Z05 sky tint (0.8, 0.9, 1.2). `Ch1Look` sets reflection intensity 1, since the Aquifer sandbox built at launch left it at 0 and plain lit stone (arch slabs, obelisk) went black in the real game. On steep rock the terrain shader spares 80% of the dark-area decay black, 70% of the ground darkening and keeps 40% of the gloss, so cliffs read as moonlit rock without white glints. Exposure deltas and the clamp are unchanged.
- Cairn 1 is an ordinary cairn (T-846, author 2026-12-16): it lights on approach and offers only Rest. The place Draw from D-165 point 5 is removed with its black film, Restore, Absorb and Leave prompt, hidden ledger shift, downstream growth and Scruff eye dimming (`Ch1FirstDraw`, `DrawLedger`, `Ch1CairnFilm` deleted). The first kneel shows a neutral control prompt, with no consequence hint (D-185).
- Scruff is the Ch1 guide (D-165, T-807): he leads to cairn 1 (`ScruffLead`) and then guides along the road (`GuideFollower` route carrier `ScruffRoute`), following the nearest player; Tana does not escort. After Restore a player can take him; after Absorb he stays by her coat; after Leave he stays with her (`creatures.md` section 3). As a companion he never goes more than 16 m from the nearest living player (`DogTuning.Leash`): a lead point further off makes him wait at the leash, and left behind he runs back to 10 m, faster than a sprint. His states are Follow, Lead, Wait (held at the leash), Return, Vigil, Flee and Swim. Returning and stuck for 2 s he replans his route, and after further 2 s stalls he walks back along that player's recent trail points. Last resort: beyond the leash with no progress for 10 s, he is set down on grounded, dry, clear ground with a path to the player, only while no player camera sees either spot. This amends the T-916 rule (no code sets his position): the last resort and the on-load placement beside the player are the only two exceptions. No leash before the opening reveal, during the boss, choice, left or dead states, or with no living player (T-1046).
- Dark area tendrils (`Ch1Vines`, `Ch1VinePlan`, 2026-12-16): each tendril roots 1 to 2.4 m out from its tree, deadwood or rock in the lowest surface under the start, rises out of the ground from 0.45 m below (`TendrilCrawl.Emerge`), crawls back to the anchor and climbs it (climb bias 0.9). Every point is a surface hit, so none float; a tendril that finds nothing to climb trails along the ground.

## Threat arrow

- The edge arrow is `ThreatCompass`, threats only: red solid pulsing arrow for an enemy attacking, orange hollow arrow for an active enemy waiting to attack, off-screen only, 4 at most. A demo experiment; delete `ThreatCompass` if players dislike it. There is no map screen or goal marker in Ch1.
- All zones are reachable in any order the geometry allows.

## Boss: Tana (cliff foot, about 26 m arena, about 3 min)

- Player fragility (T-806): wounds, not a health pool (D-172: limit 3), no regeneration (cairn rest only), no health bar, wounds shown by screen-edge darkening and a slowed run.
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

Each player may carry one owned keepsake in the keepsake slot beside the two ring slots (T-1054, `ch1-finds.md`). No stats, no combat effect, no hint that it matters.

## Audio rules (T-887)

Voice and vocals: `voice-plan.md`.

- Re-requesting a cue that is still fading out resumes it on its own source from its current position and volume; it never restarts.
- A gap dips music and the tension layer to 0.35 (`AudioLevels.GapMusicFloor`); the ambience bed keeps its 0.05 floor. Only player death, the boss entry and the ending take music to 0.
- A kill gap (2 s) comes only from an enemy death or a ghoul going down, never from a despawn, streaming unload, flee or rest reset. Sustained gaps exist only at the dying pilgrim, the remains ring and the kneeling choice.
- Music, tension and bed AudioSources use priority 0 so they are never culled.
- Z04 keeps its music; the near-silence comes from the remains-ring dip and the bed. The bed is `amb_silence_bed` when present, otherwise AmbTone at 30% until the author supplies one room-tone clip.
- The heartbeat and the low-health thinning fade out over 0.3 s while pause, character menu, loot window, dialogue card, journal or death overlay is open, and settle to 35% after 4 s out of combat.

## Opening audio (T-928)

- Main menu: `music_menu` fades in over 3.5 s (`MainMenu.MusicFadeIn`) over the `amb_murmur` wind bed at 0.35. The bed survives the menu to picker hop and both fade out over 1.2 s (`MainMenu.LaunchFadeSeconds`) when the game actually starts, so the crossfade never lands mid-load. The crow caws (`crow_caw`, 3D at the crow) each time `MenuCrow` starts a hop.
- Intro cards no longer take the paused-mixer snapshot (`TimePause.Acquire(false)`), so music and ambience do not step by 8 dB at open and close. A `card_sting` plays as the chapter card opens.
- `music_ch1_ambient` enters only once the HUD hold releases (loading, cards and the wake lie-down all hold it), so it waits until the player stands.
- Wake (T-983): `player_breath` in the black, `groan_elias` or `groan_alma` 1.5 s into the close-up (volume 0.4, under the growl and bark), `get_up_cloth` as the get-up starts and `player_effort` 1 s later. A cue with no clip shows its `wake.subtitle.*` caption instead; while the opening holds the HUD, captions draw on their own full-screen layer above the black (`CaptionView.OpeningSortingOrder`, T-1034), once for both players. The growl is a 3D cue 14 m behind the player (`Ch1Wake.Growl`, 0.55) 3 s after `OpeningFinished`.
- Heartbeat: routed through the Sfx bus; while lying it plays at full, once standing out of combat it and the low-health thinning settle to 40% over 3 s (`LowHealthHeartbeat.StandFraction`), so music and ambience recover after the wake, not only after the first rest.
- Hooks that stay silent until their clip is imported (briefs in `audio/board.json`): `crow_caw`, `player_breath`, `get_up_cloth`, `player_effort` and `card_sting`. `menu_focus` (focus move between menu buttons) and `ui_open` are imported; `ui_open` still falls back to `menu_confirm` if its clip goes missing.
- Menu hero frame: Scruff lies 2.6 m behind and right of the pilgrim (`MenuScruff`, the `sleep` clip ping-ponged over its last 40%, an ear twitch every 4 to 7 s, frozen under Reduce Motion). No growl, bark or torch in the menu.

## Co-op rules

Co-op was switched off for the shipped demo (`CoopTuning.EnabledByDefault = false` in `Assets/Game/Player/CoopTuning.cs`) and is a core pillar of game 1 (D-176). T-936 re-enables it.

Shared props are first-actor-wins with per-player records; in play the camera frames both players; prompts belong to one player; no crows. Co-op ledge cache and holdout rules are in their tickets (T-651, T-648).

## Open items for the author

1. Terms for Tripo, CGTrader, Mesh2Motion and nano banana are still unsaved (T-631, ticket file no longer present, status unverified); do not generate new assets before saving them.
2. T-634 (pending, human): decide whether the dying pilgrim, dog and guide prompts stay labelled, against the never-labelled rule above.

## Darkness extras (T-853, author decisions 2026-12-16)

- Built: player fill light when the torch is out (`TorchOutFill`, cool point light, 4 m, fades in and out), cairn ember beacon on every tall cairn (`Ch1LandmarkStone.TallCairn`), brightness calibration squares under the Brightness slider in Settings (`BrightnessMarks`, no first-run gate), threat arrow (`ThreatCompass`, see above). Enemy eye glints already exist (`CreatureEyes`).
- Not built: enemy rim light (needs a shader pass checked in the editor), path and verge markers and landmarks (dropped: markers conflict with minimal hand-holding).
- Night look retune (2026-12-16, after the QA shots read as a flat grey veil): the Brightness setting adds no black lift at its default (`Brightness.DefaultLift` 0, `MaxLift` 0.02), since a lift of 0.01 turned pure black into grey 28 of 255. The light it hid is restored instead: `Ch1_Dusk` exposure 0.9, moon intensity 1.2, ambient sky 0.42/0.48/0.58 over equator 0.33/0.38/0.46, contrast 12, saturation -10, a cool colour filter and the moon at 45 degrees; zone exposure deltas are Z01 0, Z02 0, Z03 -0.05, Z04 -0.1, Z05 -0.1 and the Hollow and Cliff foot ambient drops are only -0.1 and -0.05, since the second QA round still showed the waystation as a black slab and the cliff as black rock with glints (`Ch1ZoneLook`, clamp up to `MaxExposure` 1); moon clouds cover at least 0.3 and dim the moon to no less than 0.55 with shadow strength 0.6 (`Ch1MoonClouds`). Target: dark, eerie and corrupted, with the road, silhouettes and landmarks still readable.
