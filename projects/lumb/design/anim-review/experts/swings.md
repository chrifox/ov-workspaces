# Swing clips review: SwordShield Slash 1-5, Attack 1-4, Kick, PowerUp

Method: read Front and Side contact sheets (8 frames, frame k at k/8 of the clip). Durations = lastFrame/30 from the .fbx.meta. Strike times are read off 1/8 steps, so accuracy is about +-0.06 of clip length; anything marked "unsampled" happens between two sheet frames. Baseline swing for lumb is about 0.5 s, so every clip needs trimming (Unity clip start/end in the importer) or a speed scale.

## Per-clip

| Clip | Dur | What I see | Strike (fraction) | Wind-up / recovery | Arm check | Label | Best weapon | Conf |
|---|---|---|---|---|---|---|---|---|
| Slash | 1.50 s | Sword rises overhead (0.12), cocks behind head (0.25), big forward lunge with a downward diagonal chop landing low at the lead knee (0.375), low follow-through (0.5), flat sweep back left (0.62). Reads as overhead-diagonal chop plus a trailing low sweep. | 0.33-0.40 | wind-up 0-0.25, recovery 0.55-0.85 then idle guard | Blade stays in line with forearm, shield swings out wide behind, no clipping | diagonal overhead chop | axe (best chop clip), sword as heavy | medium-high |
| Slash2 | 3.53 s | Acrobatic multi-hit: sword cocked (0.12), running spin (0.25), wide horizontal sweep arm fully extended (0.375), airborne leap with a rear kick and sword over head (0.5), landing lunge with low point (0.62-0.75), stand-up. | three hits: ~0.37 horizontal, ~0.5 overhead, ~0.7 low stab | very long, 0.8+ of the clip is lead-in or recovery | Fine, but shield and free arm flail wide; looks like a flourish, not grim | multi-hit flourish | none; falchion finisher only if trimmed to 0.25-0.55 (the horizontal sweep) | low-medium |
| Slash3 | 1.67 s | Sword held high vertical (0.12-0.25), one cross-body horizontal cut with arm extended (0.375), sword thrown high again with arm out to the side (0.5), raised, then guard. Mostly raised-blade showboating, little contact motion. | ~0.375 (single weak cut) | wind-up 0.25, recovery 0.6-1.0 | Sword hand passes close to shield hand at 0.25-0.4 (shield swung across the body): possible blade-shield overlap | flourish / salute | none (drop) | medium |
| Slash4 | 2.43 s | Sword drawn back low (0.12), stride with sword extended wide and a leg lift (0.25), leap arched backwards with the sword held overhead (0.375), crash into a deep kneeling crouch, blade pointing at the ground (0.5-0.62), rise to run and guard. Leap-in overhead chop. | 0.45-0.55 (landing) | wind-up 0-0.4, recovery 0.65-1.0 | Weapon arm correct; shield arm flung out behind; large vertical root travel (jump) so needs grounded-motion check | leaping overhead chop | axe heavy; sword heavy as alternative | medium |
| Slash5 | 1.37 s | Starts and ends crouched, not in the upright guard. Crouch with sword low (0-0.12), rises with sword high diagonal (0.25), lean-lunge with sword out horizontal (0.375), low sweep at knee height (0.5), back to crouch (0.62+). Rising slash then low sweep. | 0.37 and 0.5 | wind-up 0.25, recovery 0.6-1.0 | Start and end pose do not match the idle (pop on blend); arm correct | low rising slash | falchion (medium-low), sword L3 with trimming | low-medium |
| Attack | 2.33 s | Run-up with sword high (0-0.12), sword and shield both lifted overhead (0.25, shield above head, hands near), jump (side view), sword vertical at apex (0.375), lands in a deep lunge with a long low forward thrust (0.5), kneeling thrust held (0.62), rise. Jump-in lunging thrust. | 0.48-0.62 | wind-up 0-0.4, recovery 0.7-1.0 | Sword hand ahead of body, blade extended in line, clean. At 0.25 the shield is raised over the head next to the blade (overlap risk). | thrust (lunge) | sword heavy (only real thrust in the set) | medium |
| Attack2 | 1.30 s | Sword behind low (0.12), arm sweeps across body (0.25), full-extension horizontal slash, torso rotated (0.375), follow-through held out wide (0.5), then sword hangs wide at guard while the pose settles. Clean horizontal slash. | 0.30-0.40 | wind-up 0.1-0.25 (short), recovery 0.5-1.0 (hangs) | Best-looking sword arm of the set; blade in line with forearm, shield tucked forward | horizontal slash | sword, falchion | high |
| Attack3 | 1.73 s | Sword brought across the body (0.12), big loaded wind-up behind head (0.25), wide horizontal cut with a lean and lift (0.375), low extended sweep (0.5-0.62), guard. A bigger, wider version of Attack2. | 0.35-0.5 | wind-up 0.25, recovery 0.65-1.0 | Correct; shield forward out of the arc | wide horizontal slash | falchion first, then sword | medium-high |
| Attack4 | 1.00 s | Guard, sword raised (0.12), cocked high (0.25), blade vertical overhead at apex (0.375), then the downswing falls between 0.375 and 0.5 (unsampled), settling to guard by 0.62. Shortest clip. | ~0.45 (unsampled) | wind-up 0-0.4, recovery 0.55-1.0 | Correct; shield stays forward | overhead chop | axe (light 1) | medium |
| Kick | 1.20 s | Sword and shield both held out for balance, knee up (0.25), straight front kick at hip height (0.375), retract (0.5), guard. No weapon attack. | 0.30-0.42 | wind-up 0-0.25, recovery 0.5-0.85 | Shield dangles in front of the thigh at the knee-up frame (0.25): minor clip. Sword points up and back, harmless | kick / shield-bash stand-in | none (weapon independent) | high |
| PowerUp | 2.37 s | Sword lifted overhead (0.12), head thrown back, shield tucked (0.25-0.5), sword held out wide to the side horizontally (side view 0.25-0.5), raised again, then guard. Roar / buff pose, no hit. | none | n/a | Fine, nothing to clip | buff / war cry | none | high |

## Recommendations

Rule: keep the sword and axe visibly different by shape. Sword family (sword, golden sword, falchion) = horizontal cuts and a thrust. Axe = overhead and diagonal downward chops.

### Sword (and golden sword)
- Light combo: 1 Attack2, 2 Attack3, 3 Slash5 (trimmed). If Slash5 pops on blend, repeat Attack2 mirrored in time (reuse) rather than using Slash3.
- Heavy: Attack (lunge thrust). Trim start 0.20 end 0.70 (1.17 s, wind-up about 0.2-0.4 s inside it, strike at 0.48-0.62). Slows to roughly 2x baseline, fits a committed heavy.
- Trims (start-end as fractions of clip length):
  - Attack2: 0.08-0.55 (0.61 s, strike lands at 0.30-0.40, so about 0.2 s of wind-up). Speed 1.2x.
  - Attack3: 0.17-0.67 (0.87 s). Speed about 1.5x to hit 0.55 s.
  - Slash5: 0.20-0.62 (0.58 s), avoids the crouch start; blend out over 0.15 s.
  - Attack: 0.20-0.70.

### Falchion (curved, slashing)
- Light combo: 1 Attack2, 2 Attack3, 3 Slash2 trimmed 0.25-0.55 (the horizontal sweep, 1.06 s; also speed 1.5x). Mirror Attack2 for step 2 if a back-and-forth cut is wanted.
- Heavy: Attack3 at slow speed (0.9x), untrimmed 0.10-0.70.
- Same arc family as the sword, so use speed (faster wind-up, longer cut arcs) to separate it.

### Axe (small one-hand axe, chop feel)
- Light combo: 1 Attack4, 2 Slash, 3 Attack4 again at 0.85x speed (heavier finisher). Do not reuse Slash2/Slash3.
- Heavy: Slash4 trimmed 0.20-0.72 (1.26 s): leap and crash chop, strike at 0.45-0.55. Use Slash untrimmed 0.00-0.60 (0.9 s) as an alternative if the vertical jump travel is a problem.
- Trims:
  - Attack4: 0.10-0.65 (0.55 s, already about baseline; apex at 0.375, strike about 0.45; keep 0.40 s of wind-up for the heavy chop feel). Unsampled strike, so scrub in the editor to confirm before locking.
  - Slash: 0.10-0.55 (0.68 s); strike 0.33-0.40, follow-through at 0.5.
  - Slash4: 0.20-0.72 as above.

### Clips to drop or reserve
- Slash3 (flourish, blade-shield overlap), PowerUp (buff only): drop for melee.
- Kick: keep as the shield-bash / push, trim 0.10-0.60 (0.6 s).
- Slash2: only as a falchion finisher, otherwise unused.

## Problems and cautions
- Shield arm is baked in: it flings wide in Slash, Slash2, Slash4, Attack, Kick. Fine for sword and axe (shield stays held, no overlap) but expect wild shield motion during leaps (Slash4, Attack). The Attack clip at 0.25 puts the shield over the head near the blade hand; the Kick puts the shield in front of the raised knee (minor).
- Slash5 starts and ends crouched; every other attack clip starts in the upright guard. Trim the crouch or blend 0.15 s.
- Slash4 and Attack include jump or lunge displacement; check root motion or grounded gravity before using them.
- Axe geometry: these swings are timed to a long arming sword. A short axe with the head on the end of a short handle reaches shorter than the blade tip does, so the hit frame and reach should be tuned to the hand position, not the blade tip. Edge orientation on overhead chops cannot be confirmed from the sheets; the grip roll may need an axe-specific offset.
- Attack4 and the downswing of Slash4 happen between sampled frames; verify exact hit frame (add an animation event) before tuning damage windows.
- Strike fractions are +-0.06; set hit windows by event after a frame scrub rather than from this table.
