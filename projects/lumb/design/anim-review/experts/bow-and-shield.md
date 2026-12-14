# Bow and shield clip review (from contact sheets)

Date: 2026-12-14. Method: 8-frame contact sheets, front and side, for every clip below (frame k = k/8 of the clip, so the last sample is 0.875 and loop seams are not visible). Durations = lastFrame / 30 from the .fbx.meta. Corrects `shield-uses.md` and `longbow-issues.md`, which were written from stills. Confidence: H high, M medium, L low. Anything marked "verify" needs a scrub in Unity.

## Durations

| Clip | s | Loop | Clip | s | Loop |
|---|---|---|---|---|---|
| Longbow_Idle01 | 5.1 | yes | SwordShield_Impact | 0.77 | no |
| Longbow_ShootArrow | 10.0 | no | Impact2 | 0.97 | no |
| Longbow_DrawArrow | 1.03 | no | Impact3 | 0.70 | no |
| Longbow_AimOverdraw | 3.77 | no | Death | 2.30 | no |
| Longbow_AimRecoil | 0.70 | no | Death2 | 3.90 | no |
| Longbow_AimWalkForward / Back | 1.20 / 1.47 | yes | SheathSword1 / 2 | 1.27 / 0.83 | no |
| Longbow_AimWalkLeft / Right | 1.20 / 1.30 | yes | Casting / Casting2 | 2.97 / 1.03 | no |
| SwordShield_Block / Block2 | 0.57 / 0.67 | no | CrouchBlock / CrouchBlock2 | 0.50 / 0.80 | no |
| BlockIdle | 1.40 | yes | CrouchBlockIdle | 0.50 | yes |
| (ref) Kick / PowerUp | 1.20 / 2.37 | no | | | |

## Key corrections to the old notes

- Pose families differ. **Longbow_DrawArrow and ShootArrow end in a vertical bow with the string hand at the ear. AimOverdraw, AimRecoil and all four AimWalk clips hold the bow canted roughly horizontal (about 60-90 degrees of roll off vertical) with both arms straight out and no anchor.** One bow grip cannot be right for both families. The old "bow looks short/angled 30-40 deg" reading was this roll.
- AimOverdraw is not a pull: all 8 samples are the same static pose for 3.8 s. It is a hold, but in the wrong pose family (see below), so DrawArrow -> AimOverdraw would visibly snap.
- The bow string is a rigid chord on the mesh in every clip. It never forms a V to the string hand, so a drawn bow shows no draw. Needs a string line to the right-hand socket (or a string bone) while drawing.
- Longbow_Idle01 is a correct relaxed carry (bow at the left hip, limbs low and forward, near-static). Its sideways look is the pose, not a grip bug.
- In the shield set there are two guard families that do not join. **Family A (vertical disc covering head and torso): Block, CrouchBlock. Family B (shield held flat across the chest, body yawed side-on, sword forward-low): BlockIdle, CrouchBlockIdle, CrouchBlock2, Impact, and the first quarter of Block2.** Block -> BlockIdle therefore changes shield orientation and body yaw (expect a pop; crossfade 0.15 s or hold Block's last frames instead). Family B's flat-shield look may be a socket/roll artefact (verify the shield forward against the forearm in Unity).
- Block2 is not a slow Block lift. It starts in the BlockIdle pose, then raises the sword high and drops the shield flat at the belt (a low-shield, high-sword ready stance). Not a duplicate of Block.
- Impact3 is the heaviest reaction, not "barely moves"; Impact (1) is the one that barely moves because it is a hit while guarding.
- Kick and PowerUp cannot pass as a shield bash (see bash section).

## Bow clips

### Longbow_ShootArrow (10 s, side + front/back) - M
Full cycle: carry (0-0.10), right hand reaches over the shoulder to the quiver (0.10-0.28, hand behind the head at 0.25), bow lifts and the arrow is nocked at the chest (0.30-0.40), full draw with hand at the ear (0.48-0.63), release with the string hand flung back and bow arm lowering (0.64-0.72), recover to carry (0.72-0.90), idle tail.

Can it be split? Yes, cleanly; pose families match DrawArrow's hold. Fractions (+/-0.04, scrub to confirm):
- Draw: 0.28-0.48 (quiver reach is 0.10-0.28, only if a quiver is visible)
- Hold: 0.48-0.62 (about 1.4 s, near-static, loopable)
- Release: 0.63-0.72 (0.9 s real time, play 2x for about 0.45 s), then crossfade out; skip 0.72-1.0
As a whole clip it is far too slow for gameplay (BowFriction.DrawSeconds 0.8). Best used as the source of a good release slice, not played whole.

### Longbow_DrawArrow (1.03 s) - H
Same motion as ShootArrow 0.10-0.50 compressed: carry, hand to quiver at 0.25, nock at about 0.375, full draw at 0.5, then a dead static hold for the remaining half (frames 0.5-0.875 identical). Real draw is about 0.5 s; the second half is hold.
- Use: the draw clip. Trim the draw state to 0-0.52 normalized so BowDrawProgress (0.8 s via FitClipSpeed) matches the visible pose; otherwise progress completes while the arms are already still. Loop 0.50-1.0 as the hold.
- Show the arrow prop at about 0.28-0.30 (hand at the quiver), seated on the string by 0.38. Hide it on the release frame.
- Nock position: string hand at the ear/cheek, arrow runs along the line to the bow hand, perpendicular to the chest (bow arm points along the character's left). Spawn direction should follow the bow arm, not transform.forward (verify body yaw offset in Unity).

### Longbow_AimOverdraw (3.77 s) - M
Static for the whole clip. Both arms straight out at shoulder height (about 1.4 m between hands), bow canted horizontal, no anchor at the face. An arrow nocked at the right hand would stick out about 1.4 m behind the bow. Verdict: wrong pose family for a hold; redundant against DrawArrow's hold loop. Keep only if the author wants an "overdraw/power shot" look and fixes the bow roll.

### Longbow_AimRecoil (0.70 s) - M
Starts on the Overdraw pose, string hand flicks open at about 0.20-0.25 (release moment), arm drops by 0.40, then both arms relax to the hips with the bow at the left hip (not the Idle01 carry). Usable release only if AimOverdraw is the hold. With the recommended DrawArrow hold, prefer the ShootArrow 0.63-0.72 slice (same pose family) and use AimRecoil only if a short recoil is wanted. Early exit at about 0.4.

### Longbow_AimWalkForward / Back / Left / Right - M (pose), L (directions)
All four share the canted-bow upper body (bow arm out, string intact, fist at the chest), so they layer on one upper-body mask. Legs: Forward = bent-knee alternating steps along the bow-arm axis; Back = legs cross-stepping; Left = long lunging steps with a trailing leg; Right = short compact steps. Forward/Back move along the aim axis, Left/Right across it, as expected for a side-on archer stance. Left and Right are different cycles, not mirrors, so confirm root displacement sign (Left must move the character's left) in Unity; direction cannot be proven from stills.
- Fix the bow roll (per-clip or aim-layer offset) or the bow looks flat in every walk; it will not match the DrawArrow pose it is blended from.
- Loop seams not visible (last sample 0.875); check loopBlend on all four.

### Longbow_Idle01 (5.1 s) - H
Near-static carry. Loop pop risk low. Use as the unaimed bow idle. No grip change needed for this clip.

### Which Longbow clips are redundant
Keep: Idle01, DrawArrow (draw + hold loop), AimWalk x4 (after roll fix). Release: ShootArrow slice (preferred) or AimRecoil. Redundant: AimOverdraw (hold in the wrong pose), ShootArrow as a whole clip. A 2D blend of the four walks is still needed.

## Shield clips

### SwordShield_Block (0.57 s) - H
Body yaws to a side-on wide lunge while the vertical shield disc rises to cover head and torso, sword low and back. Shield is in place by about 0.40 (about 0.23 s real), then static to the end. Best: the all-round heater block raise, and the fastest candidate for a parry attempt at 1.4x (raise about 0.16 s). Not a small flick: it is a full stance change.

### SwordShield_Block2 (0.67 s) - M
BlockIdle pose, then sword rises and the shield drops flat at the belt. Low-guard / ready stance, exposes the head. Use as a low block or guard-drop; not a tower lift.

### SwordShield_BlockIdle (1.4 s) - M
Fully static, zero motion (loop is clean but lifeless; add procedural breathing). Family B pose (flat shield across the chest, wide lunge). Use as the held block only with a crossfade from Block, or hold Block's final frames instead for a consistent shield.

### SwordShield_CrouchBlock (0.50 s) - H
Starts already crouched; disc rises to cover head and torso, sword low, static from about 0.35. The best fit for a tower shield (full coverage, planted). Needs a crouch lead-in (SwordShield_Crouch) or it pops from standing.

### SwordShield_CrouchBlock2 (0.80 s) and CrouchBlockIdle (0.50 s) - M
CrouchBlock2 is essentially the CrouchBlockIdle pose (flat shield bar across the chest, sword forward) with a small shield lift around 0.4. Both are Family B; CrouchBlock2 is redundant with CrouchBlockIdle. Keep CrouchBlock plus CrouchBlockIdle only if the author wants a flat-shield crouch hold.

### SwordShield_Impact / Impact2 / Impact3 - H
- Impact (0.77 s): light. Starts and ends in the Family B guard pose; shield dips and returns with a small shoulder jolt. This is a block-hit reaction, not a flinch from idle. Also a fine parry-success jolt at 1.2x.
- Impact2 (0.97 s): medium. From idle, torso twists and shield shoves forward/out, recovers to idle.
- Impact3 (0.70 s): heavy. Torso twists back about 80 degrees, shield flies up/out, sword swings above head at 0.4-0.5, recovers to idle. Snappy for its size.
Use by damage tier as light/medium/heavy; for a tower shield use Impact (guard hit) while blocking, not Impact3.

### SwordShield_Death (2.3 s) vs Death2 (3.9 s) - M
Death: sword thrown overhead with an arched back (reads as a salute at 0.25-0.5), falls supine. Death2: sword lowered, staggers, drops to the knees (about 0.5-0.6) and topples prone, shield flung aside. **Death2 is better** for a grimdark tone; keep Death only as a backward-knockback death.

### SwordShield_SheathSword1 / 2 - M
- Sheath1 (1.27 s): cross-body motion; ends with the hand at the chest and the blade lying diagonally across the shield. Reads as mid-stow; needs a left-hip scabbard and the sword hidden at about 0.4.
- Sheath2 (0.83 s): raises the sword, sweeps it out, then drops the hand to the hip with the blade angled back. Ends in a natural relaxed carry.
**Sheath2 is better**: shorter and ends in a clean pose; hide or swap the sword prop to a hip scabbard at about 0.5.

### SwordShield_Casting (2.97 s) - M
Sword thrust straight up with the shield arm flung wide (0.1-0.4), then a crouch with the shield thrown overhead and the sword pointed down (0.5-0.65), lunge, return. Reads as a rally or "aegis" skill, or an overhead brace against a falling or ranged hit. Too long for combat; fine for a cutscene or skill.

### SwordShield_Casting2 (1.03 s) - M
Shield thrusts out sideways at shoulder or head height, arm extended (about 0.125-0.5), then draws back into a full-cover guard. This is the nearest thing to a shield swipe in the set.

## Shield bash verdict (spiked shield)

- Kick: no. A leg kick (peak 0.375-0.5); the shield and sword arms spread wide and the shield swings away from the body. Reads as a kick.
- PowerUp: no. Head thrown back, sword raised, shield held up at the side; a buff pose, nothing drives forward.
- Best interim stand-in: **Casting2 at 1.4x** with the hit window about 0.15-0.40 normalized (shield at full extension); it reads as an edge swipe at head height rather than a face-on shove (M, about 60%). Block at 1.4x is a raise, not a bash.
- The author should still source a true shield bash (forward shove with the shield face leading, then recovery).

## Shield role fit

| Role | Best existing clips | Fit |
|---|---|---|
| Buckler (parry) | Block at 1.4x for the attempt (raise about 0.16 s); Impact (1) at 1.2x for parry-success jolt | Partial. No small flick exists; Block changes the whole stance. A true wrist flick needs a new clip or an additive layer. |
| Heater (all-round) | Block + Block's last frames (or BlockIdle with a crossfade), Impact (1) while guarding, Impact2/3 by tier | Good. |
| Tower | CrouchBlock at 0.8x, hold its last frames, Impact (1) | Good for full coverage; needs a crouch lead-in; do not use Impact3. |
| Spiked (bash) | Casting2 at 1.4x interim | Weak; source a bash. |

## Notes for wiring

- Replace "Impact3 barely moves" and "Block2 = slow lift" in `shield-uses.md`.
- Replace "AimOverdraw -> PullHold" and the Idle01 grip-block finding in `longbow-issues.md`; the roll mismatch and the rigid string are the real blockers.
- Items to verify in Unity: bow arm direction vs body yaw (aim axis is the character's left in these clips), shield forward against the forearm in the Family B clips, Left/Right root displacement sign, loop seams on AimWalk.
