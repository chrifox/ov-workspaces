# Held-item grip review (QA contact sheets)

Clips looked at: SwordShield_Idle (1,2), Slash (37,38), Block (57,58), Stab_1 (117), Club_Combo (123), Longbow_Idle01 (99), DrawArrow (103,104), Torch_Idle01 (125,126), Torch_AttackStab (127).
Limit: figures are ~100 px tall, so a fist cannot be resolved. "Grip inside fist" is judged from where the crossguard / limb centre / handle meets the hand, not from fingers. Corrections are estimates (+-15 deg, +-3 cm); confirm in the editor with one clip.

## Sword (right hand, socket_mainhand; GripTable sword Bone 0.03,0.03,0.06 / 130.5,211.4,24.6)
- Idle, Slash, Attack: crossguard sits just above/at the top of the fist, blade leaves the hand up and forward, tilted ~30 deg outward in the idle pose, edge-on to the camera in the front view (flat faces left/right). Natural. Overhead slash frames show the blade vertical with the guard at the fist. No visible clipping or floating.
- Verdict: orientation OK, grip point plausible. Possible small error: grip looks ~1-2 cm toward the pommel side (guard visible clear of the fist). Correction if wanted: shift ~1.5 cm along the blade axis toward the tip (i.e. pull the hilt deeper into the fist so the guard touches the index finger). Confidence low (35%). No rotation change.
- Same in every clip: yes (guard-to-fist relation is constant), so it is a grip-table matter and a minor one. Blade angle varies by clip purely from mocap wrist pose.
- Block: blade swings out horizontal/forward and low by the hip (side view: blade points down-back). Animation-driven, hand pose of the mocap is a guard that never expected a sword at the 0.4 m length. Not a grip error.

## Shield (left forearm, socket_offhand; GripTable shield Bone -0.025,0.018,0.137 / 73.5,284.9,216.6)
- Idle and Block: disc face points away from the forearm / toward the front camera, centred over the forearm and chest, rim does not pierce the torso in these frames. Looks correct and strapped on the forearm.
- Block side view: the shield is raised in front of the character at the outstretched left arm, face outward. Correct.
- Stab_1 and Slash (extended-arm frames): the disc turns flat (face up) when the mocap left arm is thrown out sideways, and in the front view it is edge-on. That is the mocap forearm roll, not the grip. A spear thrust clip expects an empty off hand, so the shield looks absurd there.
- Verdict: no grip correction; same on every clip, difference per clip is mocap. Confidence 60%. (Floating edge: Idle back view shows the shield hovering ~5 cm off the arm; if anything push it 2-3 cm toward the forearm / palm side, confidence 25%.)

## Bow (left hand; GripTable bow Bone -0.016,-0.05,-0.003 / 18,66.4,195)
- Longbow_Idle01 (carry): bow is horizontal across the thigh with the grip near the centre of the hand and limbs pointing front and back. For a lowered carry that is plausible; limbs are not vertical, which is the animation (arm hangs, bow lies along the forearm axis). Looks as if the bow axis is parallel to the forearm; a carried bow usually hangs ~perpendicular. Mild.
- DrawArrow / Aim frames: grip is at the hand, string faces the archer, limbs close to vertical but the top limb leans away from the archer and toward the target by ~20-25 deg, in the back view limbs also appear rolled ~15 deg. Correction: roll the bow about the hand's forward (forearm) axis by ~-20 deg (top limb back to vertical), then rotate ~10 deg about the grip so the plane of the limbs is vertical. Position fine, shift <1 cm. Confidence 40%.
- Note this means the aim pose will be wrong because the bow tilt is tied to the idle roll, not the aim roll. Because the bow looks near-vertical in the aim but horizontal in idle, the grip table row is roughly right for aim and the idle needs the animation fixed, not the grip.
- Same in every clip: the leaning is constant, but the carry vs aim difference comes from the mocap hand pose.

## Torch (moved to left hand for QA; HeldTorch/TorchProp tuned for the right hand)
- Idle: torch axis continues straight out of the fist along the forearm (arm hangs ~45 deg out, torch points down-forward in the front view), flame at the far end pointing along the forearm, not up. Side view: a long stick extends behind the fist up and back toward the shoulder, the flame end ahead. So the handle is held through the fist near its middle and the torch lies colinear with the forearm.
- Attack frames: when the mocap rotates the wrist (overhead frames) the flame goes up and it looks right; at rest it is wrong. That means the relative rotation is wrong in every clip, only hidden in clips where the hand points up.
- Correction: pitch the torch ~90 deg (flame toward the back of the hand/up, perpendicular to the forearm, wrist neutral), and since the table is mirrored for the left hand, also mirror the roll (negate Z euler / swap sign of the lateral offset). Position: move the grip ~4-5 cm toward the pommel end (tail), so the fist sits at 1/4 of the handle from the bottom and the flame clears the knuckles. Confidence: 65% on the 90 deg pitch, 40% on the sign.
- First frame of every torch clip shows the prop unlit with a cyan square marker: render artifact (fire not started yet), ignore for grip purposes.

## Stabs and club
- Stab_1/2/3: the sword is the wrong item. Mocap is a two-handed or one-handed spear thrust: right arm straight out, blade goes backward along the arm (blade lies behind the wrist with the tip toward the character) or drops down, so the tip points the wrong way relative to the thrust. A spear or pike is needed (axis along the forearm, point forward). Left hand also holds the shield when it should hold the shaft. Confidence 80%.
- Club_Combo: overhead and horizontal blunt swings; the blade flattens, lies across the head in frame 3 and is edge-on at the end of the swings. A sword swung that way reads as hitting with the flat. Item should be a club or mace (grip at the end, head forward). Confidence 75%.

## Summary: grip table vs animation
- Grip table (same every clip): torch (wrong rotation, plus mirror), sword guard depth (minor).
- Animation/mocap (varies per clip): shield flat in the stabs, bow carry horizontal, sword block hand pose.
- Wrong item: Stab_*, Club_Combo.
