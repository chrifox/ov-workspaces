# Longbow clip review (Elias, Humanoid, bow in `socket_offhand`)

Method: static review of the 8 `.fbx.meta` files, `MixamoWeaponClipPostprocessor`, `WeaponModels`/`GripTable`/`PlayerBody`/`PlayerAnimator`/`PlayerController.Combat`, `weapon-types.md`, and the QA renders (adhoc.20261214-150115, clip-99..114). The GIFs were read as stills only (one frame each), so motion-dependent calls (foot slide, string-hand path, timing feel) are marked "verify". Frame counts at 30 fps from the meta files.

Severity: **blocks** = cannot ship use; **import** = fixable in import/settings/wiring; **cosmetic**.

## Wiring (largest finding)

| Clip | Problem | Sev | Fix |
|---|---|---|---|
| All 8 | The Animator has no Longbow clips. The `Bow` layer (`PlayerAssetBuilder.Layers.cs`) uses `Bow_Pull_Back`/`Bow_Pull_Hold`/`Bow_Release`; Longbow_* only appear in `QaWeaponClips`. The bow set is not in the game yet. | blocks | Map DrawArrow to `PullBack`, AimOverdraw (looped) to `PullHold`, AimRecoil to `Release`, AimWalk* to a 2D blend tree, Idle01 to the bow idle. Then drop the old `Bow_*` states. |

## Grip and orientation

| Clip | Problem | Sev | Fix |
|---|---|---|---|
| Idle01 (clip-99/100), DrawArrow | The still shows the bow lying roughly horizontal across the torso with limbs pointing forward/back, not vertical in the fist. `GripTable ("bow", Bone)` = pos (-0.016,-0.05,-0.003), euler (18, 66.4, 195) was never verified against these clips (bow has no other user). | blocks | Tune the grip per `socket_offhand` on the Mixamo hand pose: bow long axis (Quaternius mesh Y) must run along the fist's up axis, belly toward the target. Judge it in the Aim* clips, not Idle, since Idle01 is a relaxed carry. |
| AimOverdraw/AimRecoil/AimWalk* (clip-103..114) | Bow in the aim pose reads as a small V near the fingertips, limbs angled ~30-40 deg off vertical. The mesh looks short/low against the arm reach (`BoneBow` 1.1 high placeholder, `0.05x1.1x0.2` fallback). | import | Set mesh scale so the bow is ~1.3-1.5 m (longbow ~ shoulder to above the head); re-solve the grip after scaling. One grip for all clips, so choose it in the aim pose. |
| Rig-wide | `socket_offhand` is shared with the shield (`ShieldSlot`) and `LeftHandSocket` is also the arrow spawn origin (`FindBowHand`), so a grip change moves the shot origin. | cosmetic | Keep the grip fix inside the bow `ItemSpec` and re-check the arrow origin after. |
| Rig-wide | Bow is hidden when the torch is held (`TorchHidesBowAndCanParry`), so no hand/bow conflict for torch carry. Mixamo clips are for a left-hand-bow archer, which matches the off-hand socket. | cosmetic | None. |

## String hand, arrow nock, arrow in hand

| Clip | Problem | Sev | Fix |
|---|---|---|---|
| DrawArrow, AimOverdraw, AimRecoil | The clips carry no arrow. The arrow is a prop in `RightHandSocket` shown only while `IsDrawingBow` (`SetWeaponModels(..., drawing)`), so it pops on at frame 0 of the draw and pops off on release. `GripTable ("arrow")` places it in a fist grip, not on the string. In the stills the drawn string hand is at the cheek/ear with a flat string line; no arrow is visible on it. | blocks | Place the arrow nocked at the string: pos/rot on the right-hand socket so the nock sits between the fingers and the shaft points along the bow forward, tip past the bow hand. Fix against AimOverdraw (full draw), then check DrawArrow start. |
| DrawArrow | Hand starts at the quiver/hip, so the arrow should appear at the pull-from-quiver moment, not on frame 0. | import | Show the arrow ~35-40% into DrawArrow (Animation Event or normalized-time gate); hide on the release frame. Verify the exact frame in the clip. |
| Release (AimRecoil) | Arrow spawn is `FireFromHand(LeftHandSocket)`, the bow hand, which is correct for flight, but the prop in the right hand should disappear at the same frame. | cosmetic | Hide the arrow prop on the first recoil frame (event on AimRecoil). |
| Overdraw | `PlayerAnimation.Grip` closes the right hand only while drawing, so the string fingers are clenched and not hooked on the string. | cosmetic | Use a half-curl hook pose or leave the Mixamo finger curves unmasked for the right hand. |

## Draw/release timing vs gameplay

| Clip | Problem | Sev | Fix |
|---|---|---|---|
| DrawArrow | 32 frames = 1.07 s; `BowFriction.DrawSeconds` = 0.8 s. `FitClipSpeed` makes it 1.33x, fine if wired the way the old `Bow_Pull_Back` is (`BowPullSpeed`). | import | Keep `BowPullSpeed` driven by `DrawArrow` length. Gameplay reads `BowDrawProgress` from the `PullBack` normalized time (`BowPullEnd` 0.95); keep that state name. |
| AimOverdraw | 114 frames = 3.8 s, non-looping. The hold state needs an indefinite hold; if the player holds past 3.8 s it will drop or snap. Also it begins as an additional pull (overdraw), not a pure hold, which conflicts with DrawArrow already reaching full draw. | blocks | Use it as a loop of its final ~0.5 s (new clip range with loopTime), or hold on the last frame; do not play it from frame 0 after DrawArrow. |
| AimRecoil | 22 frames = 0.73 s. After `Release`, `DrawBow` can re-trigger immediately (`ExitTo(release, pull)`), so a 0.73 s recoil sets a shot-rate floor of about 0.73 + 0.8 s. Cancel on re-draw if too slow. | import | Exit early (~50% normalized) when `DrawBow` is held again. |
| DrawArrow/AimOverdraw | `bowWasFullyDrawn` fires on `PullHold`; if Overdraw is mapped to Hold, the release happens up to 3.8 s after draw start but the pose is the "extra" draw; fine only once looped. | import | Same fix as Overdraw looping. |

## Aim-walk direction

| Clip | Problem | Sev | Fix |
|---|---|---|---|
| AimWalkForward/Back/Left/Right | While drawing, `PlayerController` moves relative to the camera forward and strafes (`PlanarDirection(cameraTransform.forward)`), so facing and move direction differ. Four separate clips need a 2D freeform blend (MoveX, MoveZ in the facing frame), not a state per direction. The stills (clip-107..114) show the feet crossing wide-stance; directions look plausible but unverified for motion. | import | Add a Freeform Directional blend tree on the `Bow` layer: Fwd (0,1), Back (0,-1), Left (-1,0), Right (1,0), Idle at (0,0) from the Aim idle. Verify Left/Right are not swapped (Mixamo Left moves the character's left). |
| All AimWalk | Move speed while drawing is multiplied by `DrawMoveScale` 0.45, so real speed is well below the Mixamo walk speed; foot sliding is likely. | import | Scale the clip speed by `actualSpeed / clipSpeed` (like `FitClipSpeed`), or raise `DrawMoveScale`. Verify in the render. |
| Left/Right (clip-111..114), Back | The feet/hands/held-item angles the author saw off: the aim walks are full-body and fight `upperMask`. The legs go through the full-body clip while a masked Bow layer also drives the legs. | import | Mask the Bow layer to the upper body only and drive the legs from base locomotion, or give the aim walks full-body weight on the Bow layer. Pick one, not both. |

## Loop flags and root motion

| Clip | Problem | Sev | Fix |
|---|---|---|---|
| AimWalk x4, Idle01 | `loopTime` = 1 (the `Idle`/`Walk` tokens), but `loopBlend` = 0 on all. The loop seam pops if first and last poses differ. | import | In the postprocessor set `loopTime`, `loopPose` (`loopBlend`) for looped clips; check the loop-match indicator for each walk and Idle01. |
| DrawArrow, AimOverdraw, AimRecoil | `loopTime` = 0, correct as one-shots. Overdraw is the exception above. | cosmetic | See the Overdraw hold. |
| All | Root motion: the postprocessor sets `lockRootRotation/HeightY/PositionXZ` plus the `keepOriginal*` flags on all clips; `loopBlendOrientation/PositionY/PositionXZ` = 1 in each meta, so XZ, Y and rotation are baked into the pose. In place, no drift expected, which suits the `CharacterController`. `heightFromFeet` = 0. | cosmetic | None. Check the Mixamo "In Place" export was used so the walks do not slide against baked XZ (the lock suppresses the motion but keeps the stride). |
| All | `GetVersion()` = 1; later edits to the postprocessor will not reimport until the version is bumped. | import | Bump it when changing loop settings. |

## Missing clips for a complete bow set, and cover from SwordShield_*

| Gap | Cover | Sev |
|---|---|---|
| Unaimed locomotion (walk/run/strafe, bow carried) | Use `SwordShield_Walk/Run/Strafe*` on the base layer with the bow prop in the left hand; set the left-arm hold via an avatar mask or accept the sword-style arm pose. Better: Mixamo "Bow/Longbow Run/Walk" (source the real ones). Idle01 covers unaimed idle. | blocks (visible every step) |
| Dodge / roll | Reuse the shared `Roll`/`Dodge_*` (already shared per `weapon-types.md`); `IsDrawingBow` already ends on dodge. | none |
| Equip / unequip | `SwordShield_SheathSword1/2` retargeted as a draw/stow with the bow prop toggled at the hand-on-back frame; or just toggle the prop on sheathe (cosmetic). | cosmetic |
| Melee shove / bash | `SwordShield_Kick` (the existing shield-bash stand-in) for a close-range push. | cosmetic |
| Hip-fire / snap shot | No clip; reuse `DrawArrow` at 2x speed + `AimRecoil`, or skip (the design has one draw mode). | cosmetic |
| Aim idle | `Longbow_Idle01` is a relaxed carry; there is no true aim-hold idle (standing still while drawn). Loop the last part of `AimOverdraw` for it. | import |
| Hit reaction / death while holding a bow | Shared `SwordShield_Impact*`/`Death*` on the base layer. | none |

## Top priorities

1. Wire the clips into the Bow layer and replace `Bow_*` (nothing uses Longbow_* yet).
2. Re-solve the bow grip and mesh scale in the aim pose, and nock the arrow on the string with correct show/hide frames.
3. Fix Overdraw as a hold loop, loop-blend the walks and Idle01, and build the 2D aim-walk blend with speed fitting.
