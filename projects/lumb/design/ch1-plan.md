# Ch1 plan (roundtable, 2026-12-06)

Status: PLANNING ONLY. All tickets are drafts and unassigned; nothing is started until the author says go. Copy is draft; the author edits it later (T-653). This file supersedes `zones.md` where they disagree (see the override block at the top of `zones.md`).

Sources: 10-reviewer review, 9-expert proposal review, then a writer, game designer and gamer roundtable. Scratchpad drafts may be gone; this file is the record.

## Rules (author decisions)

- Player STARTS with sword and shield. No cairn sword, no sword pull, no shield-gift line.
- Tana gives the BOW at waymark stone W1: "Take it. I can't draw it any more." Swap key exists (mouse wheel / d-pad right). Swap prompt shows once per player, never mid-dialogue or in a menu.
- Arrows unlimited. Friction: about 35% of a sword hit, about 0.8 s draw with movement slowed, small stamina cost per full draw, shielded enemies reject arrows, one gap-closer enemy forces a swap. Light affinity stays inert. Bow SFX come back from git history (before commit `01081190`).
- NO HOSTILE DOGS. Scruff is only ever friendly ("aw, a dog"). Hostile animal = WILD BOAR (one charge after a tell of at least 1.5 s: snort, ground scrape, head-low freeze).
- No random mobs: every enemy has a purpose, a place, a tell and a verb (`Docs/ch1-encounters.md`, T-638). 8 mandatory enemies (limit 10). At most one 3 to 5 group. Fixed spawns, reset by shrine rest. No keeping deed, no flasks, no loot treadmill, no essence in Ch1, choices never labelled in the UI.
- Tana: dry, plain, never thanks, begs or explains. Her lines shorten and sharpen by zone; her corruption advances with main-path progress only, never detour time. No timers. On a detour she says "Go on. I'll catch up." and never scolds.
- Landmark: a black SCAR down the cliff face to the boss arena, visible from Z03, thicker at each waymark. No Tana silhouette; she always walks beside you.
- Fair-play seeds that must not be spoiled: clean spring (Z02, no inspect text, no stone line), unaged hand (Z04, never inspected or touched), nothing eats the dead. "Fair-play seed" = an early clue that makes a later twist feel fair.
- "Keep to the road" is always plain in Ch1; its inversion is reserved for Ch7. No "why do you walk" line.

## Zones (main about 18.5 min, optional about 8 min)

| Zone | Main path | Enemy (purpose, tell, verb) | Optional | Teaches |
|---|---|---|---|---|
| Z00 (1) | Toll-house escape: smother the fire, optional second torch, Tana draws the ghoul away, scream | scripted ghoul shadow only | none | Hold interact, light draws the dark |
| Z01 (4.5) | Run with road glimpses; ghoul fight; rest; walk; W1 stone and bow gift; boar | Ghoul hunts Tana, lured by her torch; tell: wet rasp, hunched sway, 0.8 s crouch and crack; verb dodge, block. Lone boar roots by the blood trail; tell: snort, scrape, 1.5 s head-low freeze; verb lock-on, dodge, swap | Scruff's hollow (lean-to, different-make snuffed torch, letter, Bone Button keepsake; per-player caches); ghoul spare-or-kill deed; crouch arch cache | Dodge, block, swap, lock-on |
| Z02 (3) | Crouch arch; dying pilgrim deed; bloom gate; S2 rest; clean spring | NONE | Two sleeping boars (sneak, shoot or fight; more than 60 m before the spring, out of its sight) | Crouch, sneak, aimed shot |
| Z03 (4.5) | W2; patrol boar; yard sounder of 3 boars (the one group); S3 rest; reacting pilgrim; ruin ghoul | Patrol boar: stealth pass, gap-closer. Sounder: guards the yard, shield and lock-on cycling, co-op adds exactly one. Ruin ghoul: lured by a burning torch, shoot the torch to snuff it | Waystation interior (boots, ledger), hearth holdout (T-648) | Pick-off, swap under pressure |
| Z04 (2.5) | Near-silence ring; 3-body Remembrance deed; Tana halts; one lone edge ghoul | Edge ghoul breaks the silence; shield timing plus bow kiting (first cut if time runs short: count becomes 7) | none | Remembrance |
| Z05 (4) | S5 rest and one lit torch; boss; look-back | Tana | none | Exam |
| Z06 (+4) | Branch from Z02 | Dark stag elite, one telegraphed mutation | Lookout, deer deed, knoll chest | Mastery |

## Z01 order

Run (glimpses: cart, boot "One boot. The lace is still tied.", banner) -> ghoul fight and optional spare-or-kill deed (restore: Tana "Huh."; kill: "Done.") -> settle -> shrine S1 (four lines) -> walk (equip is a single toast; journal cards wait for S2) -> W1 stone, bow gift, swap prompt -> boar (last beat). Hollow is optional off the road after the first rest (Scruff stops at the treeline, looks back, whines; gives up after 8 s; no glow, no marker).

## Boss: Tana (cliff foot, about 26 m arena, about 3 min)

- Code values stay: 360 HP (x PartyScaling), phases at 66% and 33%, 4 s transform, 1.6 s stagger per phase, `MinHealth` 1 so she cannot die in the fight. Windups 0.9 to 1.4 s (longer than the 0.8 s standard; kept, it is fairer).
- Attacks: Sweep and Overhead (parry; Overhead is the slow tell), Lunge (dodge, gap-closer), Tendrils (ground line, dodge), Pulse (ground ring, leave it). Pool: P1 Sweep/Overhead; P2 adds Lunge and Tendrils; P3 adds Pulse and trims to 4 attacks (T-654).
- Weapons: sword and shield carry the damage and parry Sweep and Overhead. Bow punishes the Tendrils and Pulse recovery; it cannot finish her.
- Kneel at 1 HP, hitbox off. Nothing labelled: Restore = hold interact 3 s, exposed, cancelled by any hit; Kill = hold 1 s; Skip = walk 14 m away. First player to finish decides.
- Co-op: her attacks hit every living player, she targets the nearest, wipe resets only when all are down. Retry from S5 (about 30 m); after 2 wipes windups lengthen 0.2 s silently.
- Words: P1 "Back."; P2 "Not you. Not— go."; kneel "Now."; kill "Quiet." (staff stays on the ground, no keepsake); skip "Scruff. Here."; restore: 4 s silence, then "Scruff." TruthLine cut from Ch1.
- Ch2 carry: restore = sense truth, kill = sense life, skip = none; Ch2 switchback shows a kneeling figure on skip.

## Tana's urgency curve (draft)

Z01 "Take it. I can't draw it any more." / Z02 (silent, D-121) / Z03 "Boots first." / Z04 "Walk." / Z05 "Eyes front." / boss "Back."

## Stones (draft; author edits in T-653)

Carved name, arrows and metres, plain "Keep to the road.", then a scratched line: W1 "Someone was here." / W2 "It keeps." / W3 "Rested. Left at first light." / W4 "It listens." / W4b "Ansel" then "I did. I'm still on it." / W5 "Count who it kept." No W6 line, no deed-varied lines. Unconfirmed and NOT written in: the writer's Ch7 payoff "Make the road keep to you".

## Keepsake lines (final, D-124)

Bone Button "Off a coat. Not yours." / Pilgrim's Token "A pilgrim's token. Worn smooth." / Z04 trio "A bootlace, a whistle, a wooden horse."

## Co-op rules (T-657)

Shared props are first-actor-wins with per-player records; camera frames both players; Tana says "Together." once on a split; prompts belong to one player; no crows. Co-op ledge cache (T-651) and holdout (T-648) rules in their tickets.

## Ticket map (all draft)

| Group | Tickets |
|---|---|
| Phase 0 (already on board) | T-622 T-623 T-628 done; T-624 credits; T-627 teaching (journal cards now at S2); T-629 SFX re-check; T-630 SFX picks, T-631 provider terms, T-632 playtest, T-633 fellowship, T-634 labelled prompts (human) |
| Foundations | T-635 caches; T-636 boar + CoOpScale (depends on T-658); T-637 dev tools; T-638 encounter doc; T-640 start armed, bow, friction; T-657 co-op rules |
| Road and Z01 | T-639 stones and glimpses; T-641 hollow; T-642 Z01 boar; T-643 corruption and scar; T-655 Tana lines |
| Z02 to Z04 | T-644 Z02 trough; T-646 Z03 fights; T-647 Remembrance; T-656 Z04 edge ghoul and arena torch |
| Set pieces | T-648 hearth holdout; T-650 Z06; T-651 ledge cache; T-654 boss tuning |
| Stretch | T-652 herbs |
| Human | T-653 copy; T-658 boar model; T-659 new SFX picks; T-660 concept briefs and art |
| Cut | T-645 crow dive, T-649 shortcut (deleted) |

Proposed milestones (NOT assigned; creating or assigning to an active milestone auto-readies drafts): M-021 foundations (T-635..T-638, T-640, T-657, T-654, T-655), M-022 road and Z01 (T-639, T-641..T-643), M-023 Z02 to Z04 (T-644, T-646, T-647, T-656), M-024 set pieces (T-648, T-650, T-651), M-025 herbs (T-652).

## Open items for the author

1. Cur removed everywhere; boar model is yours (T-658). Terms for Tripo, CGTrader, Mesh2Motion, nano banana still unsaved (T-631); do not generate new assets before saving them.
2. Staff on a kill: plan says it stays on the ground. Say if you want the keepsake instead.
3. Cur-in-Z01 is now a boar in Z01 (kept as the last beat).
4. Four T-622 Tana lines are off-voice (T-655 rewrites them).
5. All copy is draft.

## Map changes (T-662 lumb, unity-tools T-010)

Yes, the Ch1 map changes. `mkch1.mjs` generates `ch1-low-road.scene.json` (never hand-edit). Remove: `cairn-sword`, the S3 to S2 shortcut path, `E-Z02` at (390,215). Move: `guide-gift` to W1; `E-Z02-sneak` to x about 262 or less (the old spot is about 55 m from the spring, the plan needs more than 60 m and out of sight). Change: `E-Z03-well` to a 3-boar sounder, `E-Z03-patrol` to a boar route, `E-Z03-ruin` to one ghoul plus a shootable torch. Add: Z01 boar, Z04 edge ghoul, hollow, ledge, arch cache, bloom gate, three torches, road glimpses, three Z04 bodies, hearth, deer, knoll chest, cliff scar. unity-tools: validation does not whitelist marker kinds so nothing breaks, but `plan_svg.py` silently ignores unknown kinds, so the new markers will not show on the plan map until unity-tools T-010 lands. Do T-662 BEFORE T-638, T-642, T-644, T-646, T-656 (they all touch the scene data); deps not yet wired, so keep them in order when assigning milestones (put T-662 in M-021).

## Settled so work can start (2026-12-06 night)

- Staff stays on the ground on a kill (no keepsake). Change it only if the author says so.
- Game scene `Assets/Resources/Ch1/ch1.scene.json` is a copy of `design/maps/ch1-low-road.scene.json`; `Ch1SceneLoader` reads markers generically by kind. The generator `mkch1.mjs` is one value behind the game copy (obelisk height 25 vs 30), so T-662 fixes that first.
- Dependencies are wired: T-662 gates T-636, T-638, T-641, T-642, T-644, T-646, T-647, T-648, T-650, T-656; T-638 (encounter doc) lands last, after T-636, T-642, T-644, T-646, T-656; T-636 also waits for the boar model T-658; T-661 waits for T-659 and T-640.
- All tickets T-635..T-662 are drafts (the board shows them as draft even where the ticket file says M-021). Check `ov board -p lumb` before starting: start by moving T-662 to ready, then T-635, T-640, T-654, T-655, T-657 (no dependencies) in M-021.
- Human tickets to do in parallel: T-658 boar model, T-659 SFX picks, T-660 concept images, T-653 copy, T-631 provider terms.

## Ticket merges by the Overseer (2026-12-07, autopilot on)

The autopilot's Overseer merged tickets, so the ticket map above is out of date. Current: T-638 into T-636 (boar + CoOpScale + encounter list); T-642, T-644, T-648, T-656 into T-646 (Z01 boar, Z02 trough, Z03 fights, Z04 edge ghoul, hearth holdout); T-641, T-647, T-651, T-652 into T-657 (per-player props, co-op camera, Z04 silence and Remembrance, Scruff hollow, co-op ledge, herbs); T-664 (deer) into T-650. Open: T-652 herbs was a stretch goal and now sits inside T-657, so it must be built last or split back out if time is short.

## Stall fix 2026-12-07 (flow keeper)

Milestone gating plus the Overseer's chaining created deadlocks: T-636 (M-021) waited on T-639 (M-022), which waited for M-021 to finish; human tickets T-653, T-658, T-659, T-660, T-665 sat in M-021 so every later milestone waited for you; T-661 (M-021) depended on M-022 to M-024 tickets. Fixed by: T-636 depends on T-662 only; T-639 and T-663 no longer depend on the human tasks T-653 and T-658; the five human tickets have no milestone; T-661 moved to M-025 and no longer depends on T-630 or T-659 (it wires cues with silent fallbacks, clips arrive later). Rule going forward: a milestone must contain only worker tickets, and worker tickets must not depend on human tickets unless the work really cannot start without them.

## Z00 Light Out (2026-12-08)

See `ch1-z00-light-out.md`. Milestone M-026, tickets T-684 (map and set), T-685 (director, after T-684), T-686 and T-687 (perception A then B, independent of Z00).
