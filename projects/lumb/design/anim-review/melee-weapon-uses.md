# Melee weapon uses from existing clips

Date 2026-12-14. Advisory only, nothing built. Durations = `lastFrame` in the .fbx.meta at an assumed 30 fps (Mixamo default; guess). Swing motions are inferred from names and Mixamo knowledge, not verified: the QA GIFs only showed a still. Re-check each clip in the QA GIF before committing a mapping.

## Facts that shape the proposal

- Superseded 2026-12-17: dagger, mace, axe, spear and torch now play their own Mixamo clips on the Attack layer (see `clip-groups.md`, Runtime wiring). Sword, staff and fists keep Mesh2Motion clips; the 49 `SwordShield_*` clips are still not played at runtime. Original note: live runtime does NOT play the 49 `SwordShield_*` clips. The Attack layer (`PlayerAssetBuilder.Layers.cs`) uses `Mesh2MotionAnimations.fbx` clips (Sword_Attack, Sword_Regular_B/C, jabs, Staff_Combo from `StaffStrike.fbx`, Power_Burst, Sword_Block). The `SwordShield_*` set is wired only into QA rows (`QaWeaponClips`) and the importer postprocessor. Any mapping below is therefore new wiring: an `AttackClip` index per weapon on the Attack layer, which already supports `mirror`.
- Attack playback is scaled to the swing: `AttackSpeed = clip length / AttackDuration` (windup+active+recovery). Light sword = 0.12+0.10+0.25 = 0.47 s. A 2.3 s clip (`Attack`) would play about 5x: unusable without trimming the clip range in the importer. Pick or trim clips so the strike lands where windup ends.
- Only `sword` (reach 1.2, pairsWithShield) exists in code with melee stats. No heavy profile, no weapon-class field. `ComboChain` is 3 steps (follow-up x1.15 dmg, finisher x1.6 dmg with 2x/1.3x/1.5x windup/active/recovery, cost x1.5). Per-weapon feel needs a per-weapon combo table plus a heavy profile (foundation item in `weapon-types.md`).
- Shared tuning to feel different against: stamina 100, regen 35/s after 1 s, light cost 8, dodge 12, parry window 0.20 s, weapon block cost 1.5x damage with 0.5 pass-through, shield 1.0x.

## Clip durations (s, 30 fps assumed) and my guess at motion

Attack1 2.33 (long, big swing), Attack2 1.30, Attack3 1.73, Attack4 1.00 (shortest, likely quick jab or cut). Slash1 1.50, Slash2 3.53 (very long, likely multi-hit or flourish), Slash3 1.67, Slash4 2.43, Slash5 1.37. Kick 1.20, PowerUp 2.37, StaffStrike 6.0 (multi-strike combo, already used), RunAndSwing 4.83, RunningSlide 3.07, StandingBlock 3.67. Mirror-able: any single-hand swing (flip to left hand for off-hand dagger feel; the shield arm will mirror too, so only valid with the shield hidden or for the dagger/two-hander).

## Archetypes

Basis for stats: sword baseline = windup 0.12 / active 0.10 / recovery 0.25, 12 dmg, 8 stamina, reach 1.2. Numbers are proposals, not tuned.

| Archetype | Clips: light combo / heavy / idle / locomotion / sheath | Feel: timing, reach, stamina, stagger, speed-scale | Still lacks (source later) | Ch1 discovery idea |
|---|---|---|---|---|
| Arming sword and shield (baseline, ships) | Light: Slash1, Slash3, Slash5 (shortest ones); Heavy: Attack1 trimmed; Idle2; Walk/Run/Strafe1-4; Sheath1 | 12 dmg, 8 sta, reach 1.2, can guard and parry; standard 0.47 s swing | Dedicated heavy and shield bash (Kick stands in) | Given by Tana, no find (D-164) |
| Hatchet / axe (one-hand, shield OK) | Light: Attack2, Attack3 at 1.15x slower; Heavy: Slash4 (long) cut to the strike; Idle3; same locomotion as sword; Sheath2 | Windup 0.18, recovery 0.32, 16 dmg, 10 sta, reach 1.0; hits shields for 1.5x block cost, so it punishes guard-hold; no pass-through help | Chop (downward) swing, hooking animation, axe mesh | Woodcutter's lean-to off Z03 waystation; hatchet stuck in stump behind a locked-off gate or past a Ghoul |
| Mace / flanged club (one-hand, shield OK) | Light: Attack1 at ~0.7 normalized start (slow overhead), Slash2 trimmed as heavy; Idle4; locomotion as sword; Sheath1 | Windup 0.25, active 0.12, recovery 0.4, 18 dmg, 12 sta, reach 1.0; high stagger (stagger 2x sword, breaks enemy windups), low combo chain length of 2 | Overhead smash, impact recoil on strike; mace mesh | Chapel or ruin in Z03; found on a dead soldier (past hearth) |
| Two-handed hammer / maul | Light: Slash2 (3.5 s, trimmed to strike) and Attack1 slowed; Heavy: PowerUp (2.4 s) as overhead; Idle3; locomotion Walk2/Run2 (shield hidden, stance off); Sheath2 | Windup 0.35, recovery 0.5, 26 dmg, 16 sta, reach 1.4; no guard (Block clips unusable), 0.75x move speed while swinging; stagger breaks guards; commits and punishes whiff | Two-handed idle/walk/run/strafe (all 49 are one-hand-and-shield stance), proper overhead slam, equip | Knoll Plate area, Z06 (heavy armour find); needs shield-less rig set; bone hammer already built (`BoneHammer`) |
| Dagger / short sword (fast, off-hand free) | Light: Attack4 (1.0 s, shortest), Slash5 (1.4 s), mirrored Attack2 as alternating hand; Heavy: Kick-cancel to jab; Idle1; Run2/Walk2; Sheath1 | Windup 0.07, recovery 0.15, 6 dmg, 4 sta, reach 0.8, combo up to 5 steps; cannot parry-block, relies on dodge; faster AttackSpeed (clip plays 1.3x); finisher is a lunge | Quick stab, backstab/riposte, a real dagger grip pose, dagger mesh | Dropped by Ansel the Hollow lore find (find-ansel) or taken off a body at Cliff Foot |
| Spear (two-hand reach, optional) | Light: Attack4 (jab-like) at slow window; Heavy: RunAndSwing trimmed; Idle2; locomotion as sword | Reach 1.8, windup 0.2, 9 dmg, 7 sta; hits early, weak in melee, narrow arc; stand-off poke | Thrust clips, spear idle and braced stance, spear mesh | Hidden past Riverbend far bank (find-far-bank), or from a shepherd; stretch only |

Shortlist for the demo: sword baseline, hatchet, mace, dagger. Spear and two-handed hammer need new two-hand idles/locomotion, so they are the ones that "feel different" most but cost the most. If only three discoverables: hatchet (reach/chop), mace (stagger), dagger (fast). Hammer is a Ch2 candidate.

## Differentiation levers without new clips

- Per-weapon attack timing: set `AttackProfile` and let `AttackSpeed` retime the clip. Slower windups read as heavier on the same swing.
- Per-weapon combo table: which clip index per combo step, plus step count (dagger 5, sword 3, mace 2).
- Mirror alternate hands per step for the dagger, and use `mirror` on the shield-less variants.
- Sword-specific clips (hold sword and shield): `SwordShield_BlockIdle`, `Block`, `Block2`, `Crouch*Block*`, `Impact*` (shield-arm reactions) belong to guard weapons only: sword, hatchet, mace. Two-hander and dagger sets must not use them (no shield).
- Generic clips usable by all (body only, no weapon pose): Walk/Run/Strafe loops, Turn, 180Turn, Jump, Crouch family, Death, Impact (if the shield arm is hidden), Kick, PowerUp (heavy windup), RunningSlide.

## Redundant or unsuited (candidates to cut later, do not delete yet)

- Idle variants: Idle (3.7 s) vs Idle2 (7.5 s) vs Idle3 (8.7 s) vs Idle4 (2.5 s): keep 2 and use for weapon-specific stances. Remaining are redundant (4 idles, 1-2 distinct).
- Walk vs Walk2, Run vs Run2, Strafe 1-4: duplicates by speed or style. Keep one pair, plus a fast variant for the dagger.
- Crouch family: 9 clips (Crouch, CrouchIdle, Crouching x3, CrouchBlock x2, CrouchBlockIdle) unused by combat; keep only if a stealth/crouch mechanic exists.
- Jump and Jump2, Turn and Turn2, 180Turn and 180Turn2, Impact1-3, Death and Death2: pairs are near-duplicates; keep one per pair for QA cost.
- Casting, Casting2 and PowerUp: unsuited for melee (spell and buff actions); PowerUp could serve as a hammer heavy windup, Casting for the staff/Torch.
- Slash2 (3.5 s) and Slash4 (2.4 s) and Attack1 (2.3 s) are very long for a 0.5 s swing: need trimming or become heavy attacks, otherwise unsuited.
- SheathSword1 and SheathSword2: one is enough; the second can serve the axe/mace.
- Unusable for a no-shield or two-handed set: all 49 (shield arm baked in), so hammer, spear and dagger realistically need new clips (or the shield hidden with partially wrong arm pose).
- Non-sword: `StaffStrike`, `StandingBlock` (staff only), `RunAndSwing` and `RunningSlide` (shared sprint attacks; mixed use).

## Open points

- Clips are Mixamo S&S: left arm holds the shield; every attack will show the shield arm in the guard pose, so two-hand weapons will clip against the off-hand unless the pose is overridden or a new set is sourced.
- Numbers need a tuning pass against the tuning table in the demo contract (item 2). Update `archive/design/playtest.md` coupling table if weapon ids change.

## Author decisions (2026-12-14)

- Demo is one-handed weapons only. Two-handed (hammer, greatweapons) is revisited for the full game.
- Dagger and torch get their own new animations later; they do not reuse the `SwordShield_*` swings.
- Demo shortlist is therefore sword, hatchet and mace. A one-handed spear or rapier-style thrust weapon is a candidate fourth only if a thrust clip exists among the 49.
- Because all one-handed weapons share one clip set, differences are timing, reach, stamina and stagger. Source a thrust and an overhead clip if the shortlist feels samey.
