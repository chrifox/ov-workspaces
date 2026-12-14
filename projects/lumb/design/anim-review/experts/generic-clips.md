# Generic (non-attack) clip review

Source: Front contact sheets, 8 frames per clip. Many sheets show motion in the first 4-5 frames then a held pose (clip ends in a hold or settles), so "loop-clean" below means: cycle visible and start/end poses match, or not. Root motion is judged from foot travel in the sheet only; verify in Unity.

Key fact: every SwordShield_* clip bakes in the sword in the right hand AND the shield on the left forearm. Only the Torch_* clips (right arm extended, left arm free, no shield) and Longbow_* clips (both hands on the bow) leave the character free of sword and shield. For an unarmed or torch character, none of the SwordShield clips is clean; reuse by (a) hiding the sword/shield mesh and accepting that the arms keep the guard pose, or (b) an upper-body avatar mask that overrides the arms with the Torch_Idle01 / empty pose.

## Per-clip notes

Idles (all start from the same guard pose in frame 0)
- SwordShield_Idle: guard stance, weight on back leg, shield high across chest, sword down-left. Frame 4 turns the torso away a little, frames 5-6 shield swings wide then back. Slow breathing/shift. Loop-clean-ish. Shield baked. In-place.
- SwordShield_Idle2: sword arm extends, sword raised and lowered, shield drops to hip, the body twists back and forth; frame 5 shows the sword pointed down at the ground, frame 6 sword horizontal. A "fidget": checks/flourishes the blade. Shield + sword baked. Not a calm idle.
- SwordShield_Idle3: starts guard, sword hand sweeps out sideways, then the head tucks behind the shield (frames 6-7 shield raised over head). A "wary, flinching/watching above" fidget. Shield baked.
- SwordShield_Idle4: eight near-identical frames, a very subtle breathing hold. The calmest and cleanest loop. Shield and sword baked. Best base idle.

Locomotion
- SwordShield_Walk / Walk2: straight-ahead walk, shield held across chest, sword arm low and near the hip. Frames 1-4 show steps, 5-8 settle to a standing pose (sheet ends on a hold, so the loop is probably a short cycle then stops). Walk2 has a slightly wider stride and the sword tip points up more. Shield arm baked; the right arm is relaxed enough that the upper body could be masked out. In-place (no obvious travel).
- SwordShield_Run: character holds the sword horizontally at the chest in a two-hand-ish diagonal across the body, shield swung out behind to the left. A proper sprint with high knee drive. Sword and shield baked. Aggressive/hurried.
- SwordShield_Run2: more upright jog, shield forward over chest, sword up-left. Controlled, "tactical run". Shield baked.
- SwordShield_Strafe, Strafe2: sideways shuffle to the character's right (we see the character from the side, so these are lateral moves). Low wide stance, bent knees, shield forward, sword back. The best "combat creep". Strafe2 is a deeper crouch than Strafe.
- SwordShield_Strafe3 / Strafe4: sideways run (Strafe3 slower jog, Strafe4 faster run with a long flight phase). Shield on the near side. Sheet shows ends in a settle, so likely a single cycle + stop. In-place.
- Longbow_AimWalkForward / Back / Left / Right: walking aimed with the bow held out, arms spread, bow string visible; smooth stepping loop. Bow baked into the pose (both arms on bow). Only for archer mode.

Turns
- SwordShield_Turn / Turn2: 90 degree pivot. Turn pivots to the character's right shoulder with the shield swinging out to the side; Turn2 has a wide, planted stance and the sword brought across the front, ending in a "ready" pose rather than idle. They finish in a different guard from where they started (not a loop; turn-in-place transition clip). Shield and sword baked. Root rotation likely in clip.
- SwordShield_180Turn / 180Turn2: full 180 pivot, the character is seen from front, then side, then from behind. 180Turn is a pivot with a small hop at the middle; 180Turn2 passes through a one-leg-raised step. Both end facing away with the shield out to the side. Baked shield; useful as "turn-around" when the camera or target reverses.

Jumps
- SwordShield_Jump: frame 2 the character hops up with the sword outstretched sideways and tucked knees, lands frame 5-6. A big flashy tuck jump (arms wide). A bit much but still a plain jump.
- SwordShield_Jump2: smaller, shield dips down, sword out to the side, knees tuck; lands and recovers to the guard pose. Calmer than Jump. Both usable for a gap-hop or vault. Baked shield.

Combat-adjacent but generic
- SwordShield_Kick: raised knee kick; one leg up, arms spread. Counts as an attack/shove. Not a generic pick; could serve as a "shove/push-away" only.
- SwordShield_Block / Block2 / BlockIdle and CrouchBlock / CrouchBlock2 / CrouchBlockIdle: shield raised to guard. Shield-only, not generic. Not reviewed beyond the shield pose.
- SwordShield_PowerUp: sword raised overhead, shield thrust out to the left, body leans, then drops into a kneeling lunge with the sword pointed down, and recovers. A fist-pump/rally gesture ending in a kneel-lunge. Flashy-ish but not a spin. Baked sword + shield. Could be a "victory/rally" or "ability buff" cast.
- SwordShield_Casting: sword arm extended forward with the sword pointing out then pulled back; frames 5-8 hold the sword down across the body (sword behind shield). A "point/command" gesture with the sword. Baked.
- SwordShield_Casting2: sword drawn up overhead, head thrown back (looks up), then the sword lowered back to guard. A "ritual/invocation to the sky" gesture; the head-back/shield-near-face pose reads as prayer or mourning. Nice for shrine or checkpoint-light moments. Sword raised, shield baked.

Hit reactions
- SwordShield_Impact: shield thrown up to the chest/neck, sword pushed forward at hip height, a quick pushed-back body wobble; frames 5-8 hold in a hunched guard (not back to idle). A "blocked hit" absorb. Shield baked. In-place, small recoil.
- SwordShield_Impact2: torso twists away, sword and shield pushed to the right side, a stagger, then recovery to idle (frames 5-8 idle). A cleaner "hit react, recover to idle" pair. Baked.
- SwordShield_Impact3: bigger reaction: shield flies up, head turns, body twists, bends (frame 4 the head is exposed, character leaning back). Recovers fully to idle. The strongest stagger of the three. Baked.

Deaths
- SwordShield_Death: strikes a "hit" pose (sword flung up, head back), staggers, drops to one knee, collapses face-up on the ground. Dramatic, sword hand raised in the air as it falls. Ends lying on the left side.
- SwordShield_Death2: sags, sword drops low, falls to both knees then collapses forward onto the front (face down), sword arm extended. More grim, less theatrical; a "mortal wound" death. Better tone for grimdark. Baked sword and shield, but those are on the ground at the end, which is natural for a dead player.

Sheathe/draw
- SwordShield_SheathSword1: the sword is swung across the chest behind the shield, ending with the sword hidden behind the shield and the character standing relaxed with arms folded at the chest. Plain draw/sheathe, shield remains on the arm.
- SwordShield_SheathSword2: sword extended forward, moves out then lowered to the hip; ends in a relaxed standing pose with the sword held down at the side. Here the sword is still visible in the hand at the end. Shield on the arm hangs low. Both: sword is in the hand at start, the target pose ends at a calm relaxed stance that works as an "armed but relaxed" idle. Frames 5-8 of Sheath2 (hold) are the single best "relaxed/lowered" pose in the set.

Crouch / stealth (all shield + sword baked)
- SwordShield_Crouch: transition guard stance to crouch (frames 1-3), then a low crouch hold with the shield over the chest and sword poking out forward-left. One-way transition.
- SwordShield_CrouchIdle: low hold with the sword pointing forward-left down and the shield across; effectively a static pose. Idle loop for stealth. Baked.
- SwordShield_Crouching: crouched, sword forward then a rise (frames 3-5) to a half-crouch and a stand-ish pose with the sword tucked out, hold at end. A crouch-to-stand transition.
- SwordShield_Crouching2: crouched, the sword is laid across the shield/chest and the character sits in a squat. Hold pose with sword horizontal over the shield. "Hidden" crouch.
- SwordShield_Crouching3: crouch with shield swinging to the side then settling back; crouched peek/sway loop. Closest to a crouch-walk idle sway; there is no true crouch-walk (translation) clip in the set.
- No crouch-walk locomotion clip exists. Fake it: blend Strafe2 (the deepest wide-stance sideways creep, a low walk) plus Walk2 at low speed, or use Crouching3 sway with the root moved by the controller (foot sliding risk; keep speed very low and blend with Strafe2).

Torch (mirrored, torch in the right hand, left arm free, no shield)
- Torch_Idle01: static pose, right arm extended forward at shoulder height holding the torch, left arm at the side, upright and relaxed, slight head/finger sway, flame embers. A plain "holding a torch out" stance. Loop-clean. Fully weapon-free on the left arm, usable as the base mood idle for dark areas. Frames show a tiny camera/body shift, essentially a hold.
- Torch_InspectUp: torch swings up and over the head, body leans back as if examining something high (ceiling/overhead), hold, then returns to forward-held. Loop start and end pose identical (Idle01 pose). Great for looking at tall things, signs, hanging objects.
- Torch_InspectDown: torch lowers, body bends at waist, torch down near the knee, head down, hold, then returns to forward-held. Great for inspecting the floor, corpses, loot, tracks. Left hand free (could reach down). Both inspects start/end on Torch_Idle01, so they chain cleanly.
- Torch_AttackStab / Attack02 / Combo05: attacks, out of scope here.

Longbow (non-attack)
- Longbow_Idle01: bow held low across the body horizontally in both hands, upright relaxed breathing. Very static. Calm bow-ready idle. Bow baked.
- Longbow_DrawArrow / AimOverdraw / AimRecoil / ShootArrow: ranged action; not generic.

## Unreviewed (no sheets; likely use from the name only)
- Digging.fbx: dig; use for dig spots, buried caches, graves. Interaction.
- KneelingDown.fbx: kneel down; use for shrines, prayer, checkpoint rest, loot a body, being executed. Interaction.
- SittingIdle.fbx: seated idle; benches, campfire rest, rest/save point.
- Standing.fbx: a generic standing pose, probably a plain unarmed idle; the most likely candidate for an unarmed/relaxed base idle. Check it first.
- StaffStrike.fbx, RunAndSwing.fbx, RunningSlide.fbx: attack/combat motion (staff attack, run+swing, slide); outside generic scope. RunningSlide could be a dodge/slide traversal if it is non-attacking.
- StandingBlock.fbx: generic block pose (probably no shield); a non-shield guard.
- Mesh2MotionAnimations: unknown pack; may well contain generic idle/walk/run/jump for an unarmed body. Check its clip list first, it is the likeliest source of unarmed locomotion.
- Weapon packs (GoldSword, Falchion, Axe, Mace, Dagger, Shortsword, Spear, Bow2): attacks only here, out of scope. Stab_1/2/3, Club_Combo: attacks.

## Proposals

### 1. Idle set (fidgets and moods)
- Base calm armed idle: SwordShield_Idle4 (cleanest loop, subtle breathing).
- Standard variation: SwordShield_Idle (a bit of torso turn and shield sway).
- Fidget pool, play every 8-15 s while still, one at a time, then return to base: SwordShield_Idle2 (blade check/flourish), SwordShield_Idle3 (shield up, glance upward).
- Relaxed / out of combat: hold at end of SwordShield_SheathSword2 (arms low, sword down), or hold at end of SwordShield_SheathSword1 (arms crossed, sword away).
- Tense / alert: SwordShield_Crouch end pose or CrouchIdle for a low wary state; Idle3 as the "something's above" flinch.
- Weary / exhausted (no true slouch clip exists): use the SheathSword2 end hold (sword drooping at hip, shoulders low) plus a code-side lowered-chest/IK head droop and slower playback (0.7x) of Idle4. Alternative: SwordShield_Impact end hold (hunched guard) at low stamina.
- Wounded: Impact end hold (hunched) layered with Impact2 recovery; no dedicated wounded loop exists.
- Torch / dark area: Torch_Idle01 as base, with Torch_InspectUp / Torch_InspectDown as fidgets and for lore props.
- Bow stance: Longbow_Idle01.
- Unarmed base: try Standing.fbx (unreviewed).

### 2. Locomotion variants
- Walk: SwordShield_Walk (default), SwordShield_Walk2 (alternate, e.g. wary/ready or wounded at a slower play speed).
- Run: SwordShield_Run2 (controlled jog, default sprint), SwordShield_Run (hard sprint when the stamina drain is high; sword across the chest, reads as desperate).
- Strafe (lock-on): SwordShield_Strafe (slow creep), SwordShield_Strafe3 (jog), SwordShield_Strafe4 (fast). Strafe2 as the stealth/crouch-lateral.
- Stealth / crouch: SwordShield_Crouch (enter) -> SwordShield_CrouchIdle (hold) / SwordShield_Crouching3 (sway); movement by Strafe2 blended with Walk2 at low speed. No dedicated crouch-walk.
- Injured walk: Walk2 at 0.7x speed with extra upper-body lean from code. No limp clip exists; do not claim one.
- Turns: SwordShield_Turn (90) and SwordShield_180Turn (turn-around). Turn2 / 180Turn2 as alternates.
- Jump: SwordShield_Jump2 (small hop, default); SwordShield_Jump for a bigger gap.
- Bow aim movement: Longbow_AimWalkForward / Back / Left / Right.

### 3. Reactions
- Light hit: SwordShield_Impact2 (recovers cleanly to idle).
- Heavy hit / stagger: SwordShield_Impact3 (head back, bent, recovers).
- Blocked hit absorb: SwordShield_Impact (shield-centred recoil).
- Death: SwordShield_Death2 (grim, collapses to knees then falls forward). SwordShield_Death as an alternate for a launch/knockback kill.
- Stagger on stamina break: Impact3 plus an extended hold.
- No separate knockdown or get-up clip.

### 4. Interaction / utility
- Inspect high: Torch_InspectUp.
- Inspect low (floor, body, loot, plaque): Torch_InspectDown.
- Kneel (shrine, bonfire, prayer): KneelingDown.fbx (unreviewed); fallback is SwordShield_PowerUp frames 5-7 (sword-down kneel-lunge) but it is not calm.
- Sit (rest): SittingIdle.fbx (unreviewed).
- Dig: Digging.fbx (unreviewed).
- Invocation / shrine gesture: SwordShield_Casting2 (head back, sword up).
- Command / point: SwordShield_Casting.
- Rally / buff: SwordShield_PowerUp.
- Sheathe: SwordShield_SheathSword1 (blade tucked behind shield) and SwordShield_SheathSword2; the draw is the same clip played in reverse.
- Torch light / hold: Torch_Idle01.

### 5. Ignore
- SwordShield_Kick (attack-like), SwordShield_Slash 1-5, Attack 1-4, and all weapon pack clips (attacks).
- Block family (Block, Block2, BlockIdle, CrouchBlock, CrouchBlock2, CrouchBlockIdle): combat only, shield-specific.
- SwordShield_Jump (larger of the two, arms wide, a bit flashy) unless a big gap is needed.
- RunAndSwing, RunningSlide, StaffStrike (combat), unless RunningSlide is repurposed as a traversal slide.
- Longbow_ShootArrow / DrawArrow / AimOverdraw / AimRecoil (ranged action only).
- Spinning pivots: none obvious; 180Turn clips are acceptable, not big spins.

## Gaps (honest)
- No crouch-walk, limp, exhausted idle, wounded idle, knockdown/get-up, land, pick-up, push/pull, or open-door clips. Moods here are faked with holds, slow playback and code (IK, lean).
- Everything in SwordShield_* shows sword and shield, so an unarmed character needs Standing.fbx / Mesh2MotionAnimations (check first) or Torch_* as the weapon-free upper-body source.
