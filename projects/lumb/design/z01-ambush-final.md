# Z01 ambush, Tana voice, swap lesson (final, 2026-12-12)

Sources: design/z01-ambush-director-plan.md (director), game-design review in experts/game-design/working.md (T-761). Game-design numbers win. All PROPOSAL; Draw ending, HP floor 1 and kneel stay as decided.

## Real tuning
Ghoul 110 HP, 15 dmg, cycle 2.15 s. Player 100 HP, 100 stamina, light hit 10. Co-op HealthScale 1.6. Eased after 2 failures: ghoul HP x0.75, dmg x0.7 (applies to extras). Fist damage not found: assume 10, 0.75 s per swing; confirm.

## Solo: 3 ghouls (G1 110 Draw ghoul, G2 66, G3 66)
- T0 G1 engages Tana. Tana hits 10 per 1.0 s (15% crit 16); ghoul hit on her 9, she parries about half.
- T4 G2 rises 9 m on the flank, targets Tana (dies about T11).
- T8 G3 rises 8 m behind the player, first swing no earlier than T9.5, Tana says "Behind you!".
- T9-10 G2 lands a hit, Tana staggers 0.8 s, G1 knocks her down: she is PINNED (G1 hits her 9 per 2.15 s, max 4 hits, her HP clamp 25, about 40 at release).
- Release: any player hit or torch strike on G1 staggers it 1.0 s with 2 m knockback; Tana is up in 1.5 s. Failsafe: she throws it off at pin+10 s. Player chooses: peel G1 now or kill G3 first.
- Expected player HP lost 35-50, worst 75. Player never clamped; existing death/retry path.
- Attack cooldown jitter +/-0.4 s so swings never sync. Torch hit: lit torch = 1.0 s stagger plus small damage; unlit torch = small damage, no stagger (D-161).
- Solo Draw by about T30.

## Co-op: 4 ghouls (G1 176, G2/G3/G4 86 each)
- G3 targets the player farthest from Tana; G4 rises T12 targeting the nearer player. One ghoul per player, no focus fire. Cap 4, max one extra per player in first 30 s.
- Pin at T12, failsafe pin+8 s. Tana damage unchanged. Expected HP lost 20-30 per player.
- Downed player: existing revive; ghouls drop a downed target. Retry only when both are down. Pin release works from either player.

## Draw and economy
1. G1 HP floor 40 while any of G2/G3/G4 lives (`HealthModel.MinHealth`, set each tick; no heal-after-hit), none once they are dead. Release by "none alive", not time. Entrance: ghouls are intangible only while buried (first half of the rise clip); a feeding ghoul is hittable and any damage interrupts the feed. Tana trades with the nearest living ghoul and her state is restaged on every retry.
2. Extras and anything Tana kills: 0 essence, not in the 8 mandatory, not the first-kill-3 grant.
3. Retry on death destroys and respawns all ambush ghouls, resets pin and clamps.
4. Verify GripSeconds 30 starts at kneel/Draw, not T0.
Testable: ghoulsAliveAtT10 == 2 solo, tanaPinned by T10, tanaHp >= 25, g1Hp >= 40 until others die, g1Hp == 1 at kneel.

## Tana voice
Remove the TanaScream cue from the fight. Effort grunt per swing (0.2-0.3 s, 3 variants, pitch +/-5%); hit-taken hard exhale (0.3 s), never a cry; flat swearing max one line per 6 s ("Bastard." / "Not now." / "Come on, then."), subtitle-only if no audio; orders max 4 words: "Torch up!" T0, "Behind you!" T8, "Hold it there!", "Keep him down." at kneel. 0.8 s guard-reset animation after stagger; always faces nearest ghoul; no flinch-away or hands-to-head. Cape and weapon untouched.

## Inputs
Dpad left/right = previous/next slot; dpad down = mainhand action (light/snuff when torch held). Keyboard: mouse wheel = previous/next, T stays torch toggle. Torch strike uses the existing attack button; dpad down is toggle-only. Update the torch lesson `{Torch}` glyph.
Swap costs a 0.4 s swap lock.

## Slots and swap lesson
Slots: Melee, Ranged, Torch, plus Unarmed (selectable empty state). Cycle: Unarmed, Melee, Ranged, Torch. Empty slots skipped except Unarmed. Early bag: fists and torch only.
Lesson: add OnboardingLesson.Swap after Relight; starts 1.0 s after Relight, only when NeedsCalm (no ghoul within 15 m).
1. Prompt until done: "Scroll {Swap} to change what you hold." / gamepad "Press {SwapPrev} / {SwapNext} to change what you hold." via InputGlyphs.
2. Done when the active slot changes once (WeaponSwapPressed). No timeout skip; re-show with pulse after 8 s idle.
3. Second prompt "Swap again to go back to your torch." Gate for Attack/Block lessons: torch must be in hand.
4. Paused while any ghoul is aggro'd; resume after the Draw.
5. Persist in OnboardingLessons _done; never replay.
Update design docs in the same change.
