# Ch1 completion audit (T-778)

Scope of this pass: code-level audit of the transitions plus the fixes below. Verdicts marked UNVERIFIED were not walked end to end in code in this ticket and still need follow-up tickets (see the end).

## Transitions

| Transition | Gate | Player sees | Verdict |
|---|---|---|---|
| Z00 > Z01 | Opening fight resolves (`Ch1OpeningFight.GiftReady`); Tana greeting waits on `Ch1StarterGift.Received` via `GuideFollower.SetWaitWhile` (`Ch1RoadTeaching.cs:79`) | W1 gift line, gift menu | UNVERIFIED: gift gate is optional-action dependent, see fallback ticket |
| Z01 > Z02 | Route stops released by player passing stop S or within `ShrineWaitRange` (`GuideFollower.cs:189`) | Tana walks on | PASS (no optional gate) |
| Z02 > Z03 | Same route logic; Sneak lesson is `Skip`ped 40 m past trigger (`Ch1RoadTeaching.cs:67`), Jump auto-skipped (`:165`) | Prompts only | PASS (lessons never gate progress); Sneak prompt overlap FIXED |
| Z03 > Z04 | Route stop release; ruin ghoul torch | Tana | UNVERIFIED: torch shot / kill-only ghoul |
| Z04 > Z05 | Near-silence halt then resume | Tana | UNVERIFIED |
| Z05 > exit | `GuideBoss.Resolve` records `guide-ending` deed (Restore, Kill, Skip all non-None) so `Ch1ExitTrigger.IsOpen` true (`Ch1ExitTrigger.cs:27`); Skip fires when >14 m away after grace (`GuideBoss.Ending.cs:113`) | Options at kneel | PASS; tests added |
| Z02 > Z06 > Z03 (optional) | optional link | n/a | UNVERIFIED |

## Fixed in this ticket

- Sneak prompt suppressed while the dying-pilgrim card, any `DialogueCard`, or a subtitle is visible; reappears when they end (`Ch1RoadTeaching.cs` `RoadPrompt`, `DyingPilgrimCard.Showing`).
- Z05 arena bound: `BossArenaBound` (radius 30 + 4 = 34), soft push at 12 m/s for living players and Tana during Transforming/Fighting/Kneeling, players outside at fight start pulled in with `PlayerTeleport.To` (logged), released when the fight resolves or wipes (`GuideBoss.cs` `ConfineToArena`, `PullPlayersInside`).
- Tana left behind: if the player is more than 60 m ahead along the route she is placed 5 m behind the player, capped at the next unreleased stop (`GuideFollower.CatchUpS`). Tana moves on the route and is snapped to ground, so she cannot be stuck on terrain.
- Forks: `GuideForks.Observe` releases a fork when the player passes it, `Resume` on E; test added.
- Wipe retry: `GuideBoss.ResetFight` resets HP, phase, controller and returns to Idle (existing, not changed).

## Tests added (`Tests/Ch1CompletionTests.cs`)

Bound inside/outside/edge/push, outcome > exit open for Restored/Killed/Skipped (and None closed), fork release, 60 m catch-up, prompt gate.

## Not done / follow-ups

- Exit with a downed player: `Ch1ExitTrigger` uses `AllLivingSatisfy` which skips dead players (`PlayerRegistry.cs:97`); no test, needs a PlayMode player rig.
- Shrine S1..S5 save and Continue restore, 3-retry Z01 duplication, W1 boar aggro hold, chapter-walk nav test, LookBack/EndCard, optional-action fallbacks: NOT done in T-778 (workers cannot run `ov new`); the Overseer must open follow-up tickets.
- Prompt-gate frame test for pilgrim vs boar is covered by the single gate predicate (`SneakPromptBlocked`), not a scene-level test.
