# Club_Combo and Stab clips: expert review

Method: 8-frame contact sheets only (frame k = k/8 of clip). Timings are +/- 1/8 clip, so every split/strike point below needs a 30-second scrub in the Unity Animation window before it is locked. Durations at 30 fps (lastFrame): Club_Combo 218 (7.3 s), Stab_1 158 (5.3 s), Stab_2 141 (4.7 s), Stab_3 127 (4.2 s), Torch_AttackStab 145 (4.8 s). All have loopTime 0 and keepOriginalPositionXZ 1, so no XZ drift is baked in.

All clips are long Mixamo takes with a slow settle at the end. Trim the tail to the recover end given below; do not play full length in a hard stamina combat loop.

## Club_Combo (Mace)

Seen in the sheets (right arm, wide stance, shield hand stays up):
- Beat A: wind-up at 0.12 (arm sweeps back/low across the body), arm cocked overhead behind the head at 0.25, drives out and down to full extension at ~0.35-0.40 (horizontal follow-through to the character's right/forward). Reads as an overhead-into-side chop.
- Beat B: arm raised high vertical at 0.50 (second wind-up), diagonal downward chop across the body at ~0.60-0.65 (shield pulled up/in). Reads as a diagonal downward swing.
- Beat C: arm raised high again at ~0.72, final extended forward swing at ~0.75-0.85, back to guard by 0.95-1.0. Reads as a heavy finisher, overhead/forward.

Three beats are present, so it is a real 3-hit combo, not 2 or 4. Flag: with only 8 samples I cannot see exact strike frames, and the boundaries between beats have no clean neutral pose (the character goes wind-up to wind-up), so each split needs a hand-made short recover blend. Confidence about "3 parts": ~70%. Exact points: ~50% until scrubbed.

Recommended splits (fractions of clip length, strike inside each):
- Swing 1: 0.04 - 0.44 (strike ~0.30-0.38)
- Swing 2: 0.44 - 0.68 (strike ~0.58-0.64); start on the raised pose, add 3-4 frame blend-in from guard
- Swing 3: 0.68 - 0.97 (strike ~0.76-0.84, heaviest, longest recover)
Cut each split at the extension-to-wind-up transition, not mid-swing. Give each segment ~4 frames of blend-out to guard so chaining is clean.

## Stab_1 (Spear)

Right-handed. Deep lunge: knees bent, torso leaning, sword arm fully extended horizontally. Wind-up 0.00-0.20 (guard, small cock), first strike peak ~0.25-0.30, a draw-back/low sweep at 0.375-0.50, then a second full extension peak at ~0.60-0.65, recovery 0.70-1.0 (tail is very slow). So it is a two-step lunge (double thrust), or a thrust, reset, thrust. Long reach and body travel. Problem: the lean and lunge take the head/torso well forward and low, which is great for a spear and odd for a dagger. No visible clipping other than the shield swinging out on the extension (shield flares away from body at 0.25-0.65; cosmetic only).

Suits: Spear, confidence 75%. Use only the first thrust (0.00-0.45) as the single poke and the second (0.45-0.80) as a follow-up poke.

## Stab_2 (Dagger, mirrored)

This is the LEFT-HANDED clip (confidence 80%). The sword hand barely moves (blade stays vertical beside the head at 0.0-1.0 in both views); the motion is the left arm: it sweeps low at 0.125, rises to head height at 0.25, extends straight forward to a full jab at ~0.375 (the shield rides on it), pulls back at 0.50, and jabs again at ~0.625. So it is a quick two-jab with the off hand, little body travel, short lean. Wind-up ~0.15-0.30, recovery 0.45 on for the first jab, final settle by 0.75.

Mirror it (Mirror flag in the Animator state or Humanoid mirror in clip import) to get a right-hand clip. After mirroring the shield will be on the other side visually, but with no shield equipped that does not matter; check that the sword-hand is not left floating at the guard (since the mirrored sword hand then is the one that is still, not the striking one; with a dagger in the striking hand nothing else needs changing).

Suits: Dagger, confidence 70%. Short reach, fast, arm-only. Not a lunge.

## Stab_3 (Shortsword)

Right-handed. Overhead/high start: sword lifted at 0.125, thrust at head height extending to ~0.25 (arm out, small step), withdrawn up at 0.375, held, then a crouch/duck with shield over the head at ~0.50 (defensive hunch), and recovery to guard at 0.75-1.0. Single thrust with a counter-guard hunch. Wind-up ~0.10-0.20, strike ~0.25, recovery ~0.30-0.70. Medium reach, step but no deep lunge.

Suits: Shortsword, confidence 65%. Alternative: usable as a one-hand spear poke, but Stab_1 is better.

## Torch_AttackStab (comparison)

Right arm holds a torch: raised vertical at 0.25, horizontal extended thrust at ~0.125 and ~0.375/0.625, with a recoil high between. Two or three pokes, arm-only reach, body stays upright. Closest match for a "one-handed reach poke" and a safer spear reference than Stab_1 if the lunge feels too heavy; the sword clips carry more body lean.

## Weapon assignments

- Mace: Club_Combo, split 3 ways as above.
- Dagger: Stab_2 mirrored (primary); Stab_3 trimmed as the second step.
- Shortsword: Stab_3 (single thrust), Stab_1 first half as a lunge finisher.
- Spear: Stab_1 (poke, then poke), optionally Torch_AttackStab as the faster alternate.

Is a lunge-length stab OK for a short weapon? No for the dagger: the full-body lunge visually adds ~0.5 m of reach it does not have, and the hitbox reads as a mismatch. Fine for the shortsword as a finisher and expected for the spear.

## Combos

Dagger (3 steps, fast, low stamina): 1) Stab_2 mirrored first jab (0.15-0.45), 2) the same clip's second jab (0.50-0.75) or the same clip mirrored back (left-hand look), 3) Stab_3 thrust (0.05-0.40) as the heavier finisher. Alternating hands: only if the dagger is held in both hands; otherwise alternate the mirrored/unmirrored version, which flips which arm moves, so the weapon must be re-parented or the clip is hidden from view. Simplest: keep dagger in the right hand and use mirrored Stab_2 for both jabs.

Spear (2 steps, slow, reach): Stab_1 poke (0.00-0.45), Stab_1 poke 2 (0.45-0.80). Commit longer than the dagger and give more recovery.

## Problems

- Contact sheets cannot confirm strike frames; scrub before locking splits.
- Stab_2's stationary sword arm and Club_Combo's lack of neutral frames between beats may need a short manual blend.
- Stab_1 shield flares out; irrelevant for weapon-only rows.
- Long idle tails on every clip; trim in the clip import ranges.
