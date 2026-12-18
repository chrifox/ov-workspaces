# Clip groups (current, 2026-12-14)

Only clips that are in the game. One-handed weapons only. Standing attacks only: no lunges, leaps, spins or dance moves. Every melee weapon has a combo, or at least two different attacks.

## Attacks

Weapon types share one attack set: dagger and shortsword; sword, golden sword and falchion; axe; club and mace.

| Type | Attacks | Status |
|---|---|---|
| Sword (sword, golden sword, falchion) | Combo: SwordShield_Slash, SwordShield_Slash3, then SwordShield_Attack | Attack is a kneeling leap-in lunge, kept by the author as the finisher. Slash steps forward: check it is standing enough. |
| Axe | Axe_Combo (Standing Melee Combo Attack Ver. 2) split in 3 (Axe_Combo_1, _2, _3) | Importer cuts at 0.33 and 0.66: scrub to refine. |
| Dagger and shortsword | Stab_2 (mirrored, two jabs), Stab_3 | Wired: Stab_2, Stab_2_2, then Stab_3. |
| Club and mace | Club_Combo split in 3 (Club_Combo_1, _2, _3) | Importer cuts at 0.33 and 0.66: scrub to refine. |
| Spear | Stab_4 (Bayonet Stab, two-handed) | Not in the demo. Model and clips (Stab_4, Stab_1) kept; QA row shows Stab_4 only. |
| Torch | Torch_Attack02, Torch_Combo05 split in 3 (_1, _2, _3) | Importer cuts at 0.33 and 0.64: scrub to refine. |
| Torch (interaction) | Torch_AttackStab | Special instances only: plunge the torch into a mob. |
| Bow | See below | Only weapon usable in stealth. |
## Runtime wiring (2026-12-17)

Attack layer indexes (`AttackClip`, appended after the Mesh2Motion ones, `AttackPlan` + `PlayerAssetBuilder.Layers.cs`; re-run the player asset builder to regenerate the controller):

- Dagger (weapon id dagger, the filleting knife): 3-step chain Stab_2 (12), Stab_2_2 (13), Stab_3 (14, finisher scaling as the sword's).
- Mace (id mace): Club_Combo_1..3 (16..18). Axe (id axe): Axe_Combo_1..3 (19..21). Spear (id spear): Stab_4 (15), single repeating stab.
- Torch: Torch_Attack02 (22) then Torch_Combo05_1 (23). Torch_AttackStab and Combo05 parts 2 and 3 stay unwired. T-920 audit: the table (AttackPlan.TorchChain), AttackClipNames and the builder state order all give 22 then 23, looping to step 0; TorchSwingTests pins it, including a timed-out combo and a sword equipped under the torch. No mapping fault found, so a wrong-looking combo comes from the clips themselves (Combo05_1 is a vertical swing like Attack02): visual only, author to scrub.
- Sword 0..2, fists 3 and 4, staff 6 unchanged. The spade plays the axe chain (19 to 21, T-915); any other melee weapon repeats Sword_Attack (0).
- Importer trims (`MixamoWeaponClipPostprocessor`): Stab_2 0.15-0.45 and 0.50-0.75 (second is Stab_2_2), Stab_3 0.05-0.40, Torch_Attack02 0.10-0.48, all from the expert fractions: scrub to refine. Stab_2 and Torch_ clips are mirrored by the importer, so the Animator states are not mirrored again.
- Player hit shape: grip to blade tip, stretched along the blade to at least 0.6 x the weapon's reach (`CombatTuning.WeaponHitReachShare`) so a short knife still reaches.

## Bow (all nine)

Idle01, ShootArrow (full shot, draw 0.28-0.48, hold 0.48-0.62, release 0.63-0.72), DrawArrow, AimOverdraw, AimRecoil, AimWalkForward, AimWalkBack, AimWalkLeft, AimWalkRight. Directions of the left and right walks are unverified.

## Sword and shield: stance, idle, movement

- Idle: SwordShield_Idle4 is the regular idle. SwordShield_Idle (the variation) is kept for dark or ambush areas when the player is idle. Idle2 and Idle3 are removed.
- Walk forward SwordShield_Walk, walk backward SwordShield_Walk2. Run forward SwordShield_Run. Run2 is backward and is not used: players do not run backwards.
- Strafe, Turn, 180Turn, Jump2 as listed in the gallery.
- Player death with the melee set active: SwordShield_Death2 only.
- Sheathing: SheathSword1 for the sword (hip). SheathSword2 is removed (it ends in a relaxed stance). The shield is sheathable and ends on the player's back. Sheathed items stay visible with simple physics from a waist attach point. Not built.
- Casting and PowerUp are not used by the player.
- Crouching auto-sheathes the sword and shield; only the bow works in stealth. The author will handle the sheathed crouch later with the sheathed weapon and shield models.

## Shield

Block for blocking (BlockIdle is removed). All shields can block; effectiveness: small, spiked, medium, large. Small shield: parry only. Spiked shield: bash only (replaces parry). Shield bash is a stand-in (Casting2 at 1.4x) until a real clip exists.

## Torch

Torch_Idle01 is kept as the torch idle. InspectUp and InspectDown are interactions.

## Open

- Mace and torch split points are approximate.
- Stab_1/3 and the Stab_2 mirror are unverified in motion.

## Kept, no home yet

SwordShield_Kick (author likes it, will use it later). Not wired to any weapon.

## Player weapon families (T-895)

`AttackPlan` picks the chain by `WeaponDefinition.Family`: family `sword` (sword, falchion) plays the three-step sword combo; family `dagger` (dagger, shortsword, Filleting knife) plays clips 12 to 14 (Stab chain); `axe` plays 19 to 21; `mace` plays 16 to 18; family `spade` also plays 19 to 21 but stays out of the Axe weapon type.
