# Stances, locomotion and Torch review (Elias, contact sheets)

Method: viewed both sheets per clip. Sheet frame k is at k/8 of the clip. Durations are lastFrame at 30 fps from each .fbx.meta.
Two caveats that apply to everything below:
- Many short clips (Walk, Walk2, Run, Run2, Strafe3, Strafe4, Turn, Jump, Crouch*) show 3-4 identical frames at the end of the sheet. Either the clip settles into a held pose or the renderer holds the last pose. Treat "loop-clean" calls below as "cyclic part is the first ~50-60 %; check first/last pose match in Unity before relying on Loop Time".
- Frame 0 of every Torch sheet is rendered dark with a cyan square. That is a preview artifact, not the animation. The torch figure also changes size between frames, so either the camera auto-fits or the root drifts; check Hips root drift in Unity for Torch idle.
- Left/right for Strafe and Turn is inferred from stills and marked as such. Confirm in Unity by plotting root X (strafe) or root yaw (turn).

## Torch clips (all left-handed; mirror for right-hand use)

| Clip | Frames / sec | What it is |
|---|---|---|
| Torch_Idle01 | 380 / 12.7 s | Slow breathing hold. Arm extended straight forward at shoulder height, torch shaft collinear with the arm, flame end angled ~35 deg below horizontal and ahead of the body. Calm, probing, tired-arm. Loop-clean (start and end match; only sway and sparks change). |
| Torch_AttackStab | 145 / 4.8 s | Jab, then torch swung overhead with a back-arch, then a deep forward lunge with the torch driven low and forward (torso pitched, lead knee bent), recoil with torch raised, second short thrust, return to idle. Main strike ~0.37 (frame ~54). Pre-strike jab at ~0.12, second poke at ~0.62. Reads as a plunging stab, not a pure thrust. |
| Torch_Attack02 | 140 / 4.7 s | Overhead chop. Cock-back with torch pointing up and forward (~0.12), full overhead with back lean (~0.25), downward strike as the body folds forward with torch to knee/ground level in front (~0.37, frame ~52), torch re-raised (~0.5), recover (0.62-1.0). One main hit at ~0.37, vertical plane. |
| Torch_Combo05 | 191 / 6.4 s | Three linked hits with a body turn (see split). Hit 1 vertical/downward bow, hit 2 horizontal sweep while pivoting away from the camera, hit 3 forward low thrust/swing. Character yaw changes mid-clip, so check root rotation. |
| Torch_InspectUp | 394 / 13.1 s | Raises the torch arm forward then straight up; torch ends nearly horizontal over the head with the flame close above and slightly ahead of the head, then lowers. Slow, held at the top. |
| Torch_InspectDown | 393 / 13.1 s | Torch drops to the ground in front, torso bends at the waist, torch tip planted / glowing on the floor (~0.55-0.75, with the shaft vertical like a cane at ~0.75), then straightens. |

Timing problem: every Torch attack is 4.7-6.4 s. Sword/shield attacks are 1-3.5 s. For hard fair stamina combat the usable hit window is only the middle ~40 % of each clip. Trim head and tail, or play at 2-3x speed, and set windup/active/recover from the fractions above.

### Torch_Combo05 split

Cut points are approximate (8 samples = 0.8 s spacing; refine by scrubbing):
- Hit 1: 0.00 to 0.33. Strike (low forward bow) ~0.22. Safe cut at ~0.33 where the torch returns to a pivot-ready guard.
- Hit 2: 0.33 to 0.64. Turning horizontal sweep, strike ~0.50. Character is facing away from the original heading at the end, so rotate the root or bake the yaw into the next hit.
- Hit 3: 0.64 to 1.00. Forward low swing/thrust, strike ~0.70, then recover to idle by 1.0.
Splittable into 3, but expect a yaw offset at each seam; use Bake Into Pose Rotation or blend 0.1 s at the seams. Hit 1 alone is the easiest to reuse (similar to Attack02).

### Torch problems
- Hand angle: the shaft runs collinear with the extended forearm, grip at the butt end. It reads as a spear or pointer, not a carried torch. In idle the arm is locked straight at shoulder height, which looks stiff and fatiguing for a 12 s hold.
- Flame pose: the flame end is below the hand in idle (~35 deg down) and fully inverted in InspectDown and mid Attack02/Combo05. Any flame VFX parented to the torch bone will point down. Make the flame particle system World simulation space with upward velocity, and keep only the emitter position on the bone. Lit torch glow on the floor in InspectDown is a good light-cast moment.
- Mirroring: clips are left-handed. Use the Animator Mirror flag for right-hand use. Mirror flips the flame mesh normals if the torch prefab has negative scale, so mirror the animation, not the prefab.
- Idle01 has no off-hand pose that reads (the right hand hangs); a free hand holding a weapon in the other slot (sword or dagger) will clip with the torch arm only if the weapon is two-handed.

### Inspect Up / Down in gameplay
- Inspect Up: look at a ceiling, high sconce, ledge, rope, trapdoor, chandelier; light a high brazier or hanging lantern; peer up a shaft. Best as an interaction or contextual action with a hold at ~0.4-0.6.
- Inspect Down: examine the floor for tracks, traps, blood, loot; light a floor brazier or fire pit or oil trail; check a pit. The ground-contact moment (~0.55-0.75) is the interaction/light event.
- Neither is a reading pose (no book/paper pose). Both are 13 s; trim to ~3-4 s with a hold and add a short exit.

## SwordShield locomotion and idle

### Idles
| Clip | Frames / sec | Stance and mood | Loop | Best fit |
|---|---|---|---|---|
| Idle | 110 / 3.7 s | Guarded and calm. Sword up-left beside the shield, shield forward, narrow-medium stance, small weight shift mid-clip. | Clean | Sword and shield base idle |
| Idle2 | 226 / 7.5 s | Loose, confident fidget. Sword drops, lifts, point out horizontal, shield dips. Less defensive, more showy. | Clean (start and end match) | Axe or dagger idle, or idle break |
| Idle3 | 260 / 8.7 s | Big flourishes: sword high, shield lifted overhead, wide gestures. Taunt/ceremonial. | Clean | Idle break, victory, challenge. Not a combat idle |
| Idle4 | 76 / 2.5 s | Near frozen. Planted, tight guard, wide-ish legs, almost no motion. Tense, locked-on. | Clean (very still) | Target-locked / engaged idle, or mace (heavy, planted) |

### Walk and run
| Clip | Frames / sec | Look | Loop | Best fit |
|---|---|---|---|---|
| Walk | 33 / 1.1 s | Upright, arms close, sword vertical, shield forward. Cautious guarded march. | Cyclic first ~60 %, tail holds a still pose | Sword and shield walk |
| Walk2 | 38 / 1.3 s | Almost identical to Walk, a little higher knee and a longer stride. Slightly heavier/more deliberate. | As Walk | Heavy weapons (mace, axe) or wounded variant at 0.85x |
| Run | 21 / 0.7 s | Aggressive charge. Torso pitched forward, sword high across the body diagonally, shield swung wide out to the side/back. | Cyclic first ~50 % | Axe/mace/dagger aggressive sprint |
| Run2 | 16 / 0.5 s | Shield-forward run. Sword low out to the side, shield square in front, compact rolling gait. Defensive advance. | Cyclic first ~50 % | Sword and shield run |

### Strafe
| Clip | Frames / sec | Look | Side |
|---|---|---|---|
| Strafe | 34 / 1.1 s | Wide low crab shuffle, knees bent, body square, shield forward, sword high. Guarded. | Unconfirmed from stills (probably left) |
| Strafe2 | 39 / 1.3 s | Near duplicate of Strafe, different step phase and slower. Probably the opposite side. | Unconfirmed (probably right) |
| Strafe3 | 20 / 0.7 s | Upright jog sideways, sword low and forward, right hand relaxed/on hip when seen from behind. Looser, faster, fewer defensive cues. | Unconfirmed |
| Strafe4 | 21 / 0.7 s | Near duplicate of Strafe3 with a slightly different arm carry. Probably opposite side. | Unconfirmed |
Strafe3/4 end in a held pose like the short runs; use the first ~55 % for looping.

### Turns (in place)
| Clip | Frames / sec | Look |
|---|---|---|
| Turn | 28 / 0.9 s | ~90 deg turn, probably to the right (rotates away from the starting heading), finishes in a high-sword guard. |
| Turn2 | 28 / 0.9 s | Turn to the opposite side, probably left and a little less than 90 deg, finishes with sword high-left and shield forward in guard. |
| 180Turn | 24 / 0.8 s | Full pivot about the back foot, sword raised, shield tucked. Probably clockwise (via the back). Ends in a held high guard. |
| 180Turn2 | 25 / 0.8 s | Running about-face. Starts in a run, leans into the turn, exits running away. Use for turning at speed. |

### Jump
| Clip | Frames / sec | Look |
|---|---|---|
| Jump | 25 / 0.8 s | Running jump. Knees tucked, sword swung out horizontal across the body, shield thrown wide, lands back into a run. Single clip, no air loop. |
| Jump2 | 29 / 1.0 s | Standing jump. Shield rises over the head, sword trails behind, tuck at apex, lands into the guard stance. Single clip, no air loop. |
Both are whole-jump clips (takeoff, air, land). Split into takeoff / air loop / land (~0.25 and ~0.6) if the controller needs variable air time.

### Crouch
| Clip | Frames / sec | Look |
|---|---|---|
| Crouch | 17 / 0.6 s | Stand to deep crouch, sword lowered out in front, shield forward, holds crouched. Entry. |
| CrouchIdle | 73 / 2.4 s | Deep crouched hold. Almost no motion visible. Hunting/stalking mood. Loops, but very static. |
| Crouching | 15 / 0.5 s | Crouch to stand (exit), shield forward, sword hidden behind it. Short. |
| Crouching2 | 18 / 0.6 s | Shifts within the crouch to a sword-forward, shield-across-chest hold. Transition to a guarded crouch. |
| Crouching3 | 19 / 0.6 s | Swings the shield out wide in front inside the crouch and holds. Crouch-block ready. |
Crouching/2/3 are short transitions that settle into holds, not locomotion loops. For crouch walking there is no cyclic clip in this set; use CrouchIdle with Strafe at reduced speed or add a Mixamo crouch-walk.

## Per-weapon stance assignment (using this set only)

Only four distinct idles exist, so axe and dagger share Idle2 and are separated by locomotion and speed.

| Weapon | Idle | Walk | Run | Strafe | Feel |
|---|---|---|---|---|---|
| Sword and shield | Idle (engaged: Idle4) | Walk | Run2 | Strafe / Strafe2 | Guarded, shield-wall, disciplined |
| Axe | Idle2 | Walk2 | Run | Strafe3 / Strafe4 | Loose, aggressive, forward-leaning |
| Mace | Idle4 | Walk2 at 0.85x | Run2 at 0.9x | Strafe / Strafe2 at 0.85x | Heavy, planted, weary |
| Dagger | Idle2 (or CrouchIdle for sneak) | Walk | Run | Strafe3 / Strafe4 | Low, quick, evasive. Needs a shield-free upper body |
| Spear | Not covered here; Idle4 as a stand-in | Walk2 | Run2 | Strafe / Strafe2 | Needs its own two-handed locomotion set |
| Torch | Torch_Idle01 (hand tilted up) | none yet | none yet | none yet | Cautious, probing. Needs Walk and Run; blend upper body from Idle01 over sword/shield legs as a stopgap |
| Longbow | Longbow_Idle01 | Longbow_AimWalk* | n/a | AimWalkLeft / Right | Reviewed elsewhere |

Idle breaks for all melee: play Idle3 or Idle2 after ~8 s of standing; never during combat.
Use `Turn` and `Turn2` as the exit turns for guarded weapons, `180Turn2` for running turns.

Note on shield-attached clips: all these clips have the left fist closed around a shield grip. For axe, mace and dagger the left hand will show a gripping pose with nothing in it, and the left arm is held forward as if blocking. Real differentiation for non-shield weapons needs new clips or an upper-body override layer.

## Redundant or near-redundant
- Walk2 is Walk with a higher knee and slower stride. Keep Walk2 only as the heavy variant.
- Strafe2 is Strafe with a different phase (probably opposite side). Keep both only if they are the left/right pair.
- Strafe4 is Strafe3 with a different arm carry. Same caveat.
- Idle3 duplicates Idle2 in mood; keep it only as an idle break.
- Crouching, Crouching2, Crouching3 are three short transitions between the same crouch poses. Keep Crouching (exit) and Crouching3 (block ready); drop Crouching2 unless the crouch-guard variant is wanted.
- Jump and Jump2 are not redundant (running vs standing).
- Torch_AttackStab and Torch_Attack02 share a similar overhead raise; they differ in strike (lunging stab vs chop). Keep both.
