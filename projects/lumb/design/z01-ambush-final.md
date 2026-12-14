# Z01 ambush, Tana voice, hand slots (T-762, T-763)

## Ambush
- G1 arrives and Tana trades blows with it from T0: she swings every 1.0 s for 10 damage (15% crit, 16), G1 bites back 0.2 s after each swing. Tana is knocked down at T9.5 solo, T12 co-op by G2 (the flank ghoul; the first living ghoul if G2 is dead), whether or not the player has already killed G1. G1 keeps pinning until released by any player hit on a ghoul, or by failsafe at 10 s solo, 8 s co-op. Release: 1.0 s stagger, 2 m knockback, retarget nearest player.
- Solo: G2 flank at T4, G3 behind the player at T8 ("Behind you!"). Co-op: G2 T4, G3 at the player farthest from Tana T8, G4 at the player nearer Tana T12. Cap 4, each time jittered +-0.4 s.
- Extra ghouls: HP 66 solo, 86 co-op, times the eased health scale.
- Tana HP never drops below 25 while extras are pending or alive or while pinned. G1 has no HP floor and the player can kill it at any time. Tana's blows stop at 1 HP.
- Essence: only G1 awards (first kill). Extras give 0 and no first-kill grant. Retry destroys every ghoul, clears pin and floors, and respawns.
- Easing (silent, no text): after 1 failure ghoul damage x0.7 and HP x0.75 and the pin failsafe lasts 4 s longer; after 3 failures damage x0.5 and HP x0.6. The sword and shield pile takes a 0.4 s hold and works without aiming the centre ring.

## Co-op robustness (T-773)
- The fight, road teaching, audio, cast and level no longer read PlayerState.PrimaryController: they use PlayerRegistry.Anchor (nearest living player, else nearest). If P1 leaves or dies P2 carries on; a P2-only party still triggers the fight.
- Ghoul targets are rebalanced every 0.5 s by OpeningTargets.Assign: one ghoul per living player (fewest assigned first, then nearest), downed players are never targets. Cap stays 4.
- Retry fires only when every player is down. A single downed player is revivable.
- If the ambush routine exits early the extras flag clears and the win check still runs.

## Torch hits (T-773)
- A lit torch hit deals TorchDamage (2.5) and staggers the target 1.0 s with 2 m knockback (WeaponLoadout.TorchStaggerSeconds, TorchKnockback). Per ghoul the stagger cannot chain faster than every 1.5 s (TorchStaggerCooldown).
- An unlit torch hit deals the same damage and never staggers. It still releases the pin. Ember, flash and flare FX play only on a lit hit.

## Dodge lesson (T-773)
- OnboardingLesson.Dodge, "Press {Dodge} to roll out of the way.". Shows once when a ghoul within 6 m and facing the player begins its windup. Stays until the player dodges, the strike lands or the ghoul dies. Never blocks input, hidden while subtitle, dialogue, kneel or Draw busy, one prompt at a time, persisted in the done set.
- With no torch in hand or bag (TorchAvailable false) the SwapBack gate does not hold Attack and Block.

## Target lesson
- OnboardingLesson.Target shows during the opening fight (its own busy check ignores the fight, still hidden by subtitle, dialogue, kneel, Draw and menus). It ranks Dodge, Torch, Equip, Target, then Block and Parry. A held torch counts as armed.

## Tana voice
- TanaScream is not played in the fight (Z00Director no longer starts it). Cue.TanaGrunt plays per Tana swing, Cue.TanaExhale when she is hit, with caption fallback. After a hit Tana cannot swing for 0.8 s (guard reset). Orders ("Torch up!", "Behind you!", "Hold it there!") are subtitles. Swears are throttled to one per 6 s.

## Hand slots
- Order: Unarmed, Melee, Ranged, Torch. Empty slots are skipped. Unarmed is always available.
- Pad: D-pad left previous, D-pad right next, D-pad down mainhand action (torch snuff and relight). Mouse wheel cycles. Keyboard T stays the torch toggle.
- All swap sources share a 0.4 s lock.
- Crouch and Crawl on pad move to the LB chord: LB + D-pad down, LB + D-pad left. Known collision: LB alone is Ability 1, so the chord also fires Ability 1 (no effect yet); fix when abilities ship.

## Swap lesson
- Follows Relight. Opens once Relight is done, 1.0 s has passed, no ghoul is within 15 m and none is aggro. Persists in the done set.
- Prompt: keyboard "Use {Swap} to change what you hold."; pad "Press {SwapPrev} or {Swap} to change what you hold." with D-pad glyphs from InputGlyphs.
- Second step SwapBack: "Swap again to go back to your torch." Shows once the player has swapped away; done when the torch is in hand again.
- While the torch is in hand and Swap is not done, or Swap is done but SwapBack is not and the torch is away, Attack and Block prompts wait.
- If Swap or SwapBack is on screen for 8 s without progress, the prompt pulses.
- Open: grunt clips are missing (subtitle only); fist damage uses the existing Fists profile.
