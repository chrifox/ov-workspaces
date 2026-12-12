T-759: Z01 intro fight feels staged and rigid; Tana deals no damage to the ghoul. Advise: (1) add more ghouls to the ambush: Tana fights off a couple, gets 
overwhelmed, player(s) help with only torch and/or fists; make it messy and chaotic with real danger, within the HP-floor-1 Draw ending; give counts, timings, 
spawn positions, Tana damage values. (2) Tana is a badass, not screaming: what vocal/animation replaces the scream. (3) After snuffing the torch in the opening 
scene, a tutorial to swap active item (mouse wheel / dpad left-right), unarmed selectable, 3 slots total: melee, ranged, torch. Give prompt wording, trigger, 
and gating. -> DECISION: Keep the Draw ending untouched (one ghoul kneels at HP 1). Make the ambush a 3-ghoul overlapping fight where Tana really trades 
damage, then pins the kneeler last. Replace the scream with grunts, flat swearing and short orders. Add one swap lesson right after the torch snuff. All of 
this is PROPOSAL except where it reuses existing code.  Code facts I checked: - Ch1OpeningFight has `MaxGhouls = 4`. `SpawnExtraGhouls()` only fires when 
`players > 1`. - `GhoulAmbushPlan` places extras 8-10 m behind the player, in a +/-70 deg fan. - `GhoulEntrance.Rise` plays the spawn. - 
`PlayerController.Actions.cs`: mouse wheel and `GamepadInput.WeaponSwapPressed` (dpad RIGHT) already raise `WeaponSwapPressed`. - **CONFLICT:** dpad LEFT is 
already `TorchPressed`. See section 3.   ## 1. Ambush: 3 ghouls, overlapping, Tana trades blows  Cast: G1 = the existing Z01 ghoul (the Draw target). G2 and G3 
are new. Use the existing `SpawnGhoulAt` + `GhoulEntrance.Rise` + `TargetLocked`. Drop the `players > 1` gate for G2/G3 so solo play gets them. In co-op, keep 
the current per-player extra, but set the total cap to 4 and never spawn more than 1 extra per player in the first 30 s.  Timeline (T = seconds after the 
run-in meet, when G1 reaches Tana):  | T | Event | |---|---| | 0 | G1 engages Tana at the cairn. Player is 6-9 m away with the torch lit. | | 0-8 | Tana fights 
G1 alone. She lands hits and takes hits. Her block lesson beat plays here. | | 9 | G2 rises 9 m from Tana on the side opposite the player, so it reads as a 
flank. It targets Tana. | | 9-16 | Tana has two on her. She kills G2 (see numbers) while G1 chips her. | | 17 | G3 rises 8 m behind the PLAYER (the existing 
`FindAmbushSpot` fan). It targets the player, so the player is hit first and has to deal with it. | | 17-30 | Player fights G3 with fists or torch. Tana is 
staggered and at 35% HP. G1 gets a free swing. | | 30-40 | Tana kills G3 or the player and Tana finish it together. G1 is now the only one standing. | | 40+ | 
Existing dodge lesson, then G1 drops to HP 1 and kneels. Draw as written. |  Rule: no ghoul waits its turn. G1 never stops attacking Tana during T 9-30. Add 
+/-0.4 s random jitter to each ghoul's attack cooldown so swings never sync.  Tana numbers (assuming ghoul 40 HP and 8 per-hit damage; the worker should check 
`EnemyTuning.cs` and scale): - Tana hit on a ghoul: 6 damage, one swing every 0.9 s, 15% chance of a 10 damage hit. - Tana HP: 100. Ghoul hit on Tana: 8 
damage, one swing every 1.4 s each. - Expected: G2 dies about 7 s after it rises. G1 must never drop below HP 12 from Tana's hits alone, because the Draw needs 
it alive at 1 HP. Clamp G1's HP to a floor of 12 while G2/G3 live, then let the existing floor-1 rule take over. - Tana's HP bottoms out at 30 at T about 20, 
with one stagger (0.8 s) when two ghouls hit within 0.3 s. She never goes to 0. Clamp at 25. - Player: G3 does 8 per hit on the player at one swing per 1.6 s. 
Do not clamp the player. Use the normal death path. The existing "death before grip clock retries the fight" already covers a failed player.  Interruptions to 
add: at T 22 one of the ghouls knocks Tana back 2 m (a 0.8 s stagger) and she drops the swing she was winding. At T 26 the torch light flickers (intensity x0.5 
for 0.4 s) when a ghoul passes between the player and Tana.  Testable states: `ghoulsAliveAtT9 == 2`, `ghoulsAliveAtT17 == 3`, `tanaHp >= 25 always`, `g1Hp >= 
12 until G2 and G3 are dead`, `g1Hp == 1 at kneel`.   ## 2. Tana without the scream  Remove the `TanaScream` cue from the fight. Use these instead (new cues in 
the existing Sfx table; keep the fragment player): - Effort grunt on every swing (short, low, 0.2-0.3 s, 3 variants, pitch +/-5%). - Hit-taken: a hard exhale 
through the teeth (0.3 s), never a cry. - Flat swearing, subtitle-only if no audio yet. Max one line per 6 s: "Bastard." / "Not now." / "Come on, then." - 
Orders to the player, one per beat, max 4 words: "Torch up!" (T 0), "Behind you!" (T 17), "Hold it there!" (T 30), "Keep him down." (kneel). - Animation: add a 
0.8 s guard-reset (drop to low stance, shoulder roll) after the stagger. Tana always faces the nearest ghoul. No flinch-away or hands-to-head.  Her cape and 
weapon are handled elsewhere. Do not touch them.   ## 3. Swap lesson  Slots (3): Melee, Ranged, Torch. Unarmed is selectable as an empty state, so a cycle is: 
Unarmed, Melee, Ranged, Torch, back to Unarmed.  **Input conflict (needs a worker decision, do not guess):** dpad LEFT is currently the torch toggle 
(`GamepadInput.TorchPressed`) and dpad RIGHT is swap. The ticket asks for dpad left/right to cycle. Recommend: dpad left = previous slot, dpad right = next 
slot, and move the torch snuff/relight to a held press of the Torch slot's own button (or whatever free pad button the worker finds in `GamepadInput.cs`). 
Whatever is chosen, the torch lesson prompt text (`{Torch}`) must show the new glyph. Keyboard: mouse wheel up/down = previous/next, `T` stays the torch 
toggle.  Trigger: - Add `OnboardingLesson.Swap` to the enum and to `Order`, immediately after `Relight`. - It starts 1.0 s after `Relight` completes, only when 
`NeedsCalm` is true (no ghoul within 15 m). - It runs before the fight is reachable in the pre-fight walk, so the player has a torch lit and a free hand.  
Gating (one input at a time, waits for the player): 1. Prompt, shown until done: `Scroll {Swap} to change what you hold.` Gamepad: `Press {SwapPrev} / 
{SwapNext} to change what you hold.` Both variants through `InputGlyphs`, per the existing `{Token}` pattern. 2. Done when the active slot changes once (from 
the `WeaponSwapPressed` event). No timeout skip. Re-show the prompt after 8 s of no input with a pulse, but never auto-complete. 3. Step 2 prompt: `Swap again 
to go back to your torch.` Done when Torch is active again. This is the gate for the Block lesson: do not start Attack/Block until the torch is in hand, since 
the opening fight starts with the torch. 4. Do not show the swap prompt while any ghoul is aggro'd. If the fight starts mid-lesson, pause it and resume after 
the Draw. 5. Persist done state with the existing `OnboardingLessons` `_done` set. Never replay once done.  Starter bag for the early game: only fists and the 
torch exist in slots (the sword stays on the ground per the existing `SwordFlag` / `FistsFlag`). Melee and Ranged slots show as empty until filled; the cycle 
skips empty slots except Unarmed.   ## Open questions for the worker, not for me 1. Real ghoul HP/damage values in `EnemyTuning.cs`: rescale the numbers above 
to those. 2. The torch/dpad-left resolution above.  Next step for the worker: implement section 1 behind the existing `MaxGhouls` and `SpawnExtraGhouls`, then 
run the opening fight once solo and once in co-op.
