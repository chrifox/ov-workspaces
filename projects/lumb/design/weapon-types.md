# Weapon types plan (T-797)

Status: plan only. Nothing is built. No Blender run happens without asking the author first.
Date: 2026-12-14.
Rules that override this plan (D-179, D-180): no heavy attacks and no spins; weapons have equal time to kill and differ in feel; each weapon's depth comes from its two abilities. The day estimates in the cost table are obsolete.

## Goal

Each weapon type feels unique through its own animation set, not only stat differences. Vision limits apply: depth over breadth, hard fair stamina-and-timing combat, short readable fights, no loot treadmill. Few types, each distinct.

## What exists today

Code (`Assets/Game/Combat`):
- `WeaponCatalog`: `sword`, `bow`. The staff is not a player weapon; only the guide boss uses its clip. Code-built placeholders. `AttackProfile(windup, active, recovery, damage, staminaCost, reach)`.
- `WeaponLoadout`: `fists`, `torch`. Torch overrides the equipped weapon when lit or held.
- Shared tuning in `CombatTuning`: light attack windup 0.12 / active 0.10 / recovery 0.72, damage 28, stamina 10, dodge cost 12, max stamina 100, regen 35/s after 1s, parry window 0.20s.
- `EquipmentLayout.WeaponTypes`: UI types `sword_shield`, `bow`, `torch`. Matching is by `item.Weapon.Id`.
- `WeaponModels` (`Assets/Game/Player`): grip specs for sword, hammer (`BoneHammer`), bow.
- No heavy attack profile or weapon-type enum exists. Types are identified by string id only.

Meshes (`Assets/Game/Player/Resources/Weapons`, Quaternius CC0): `Sword.fbx`, `Shield.fbx`, `Hammer_Double.fbx`, `Bow_Wooden.fbx`, `Arrow.fbx`.

Arrows: the quiver is finite (12 to start, cap 30). Fired and lodged arrows use `Arrow.fbx`, fall under gravity, lodge tip-first along their flight and can be walked over to retrieve. An arrow that lands on an enemy stays in the struck bone and is taken back with "Take arrows" once the enemy is dead for good; shield-blocked and non-enemy hits drop flat to the ground as the walk-over pickup. Fired arrows never glow. Each player has their own quiver, refilled to at least 12 at a cairn and topped up by four 6-arrow bundles in Z02 to Z05. The count shows above the weapon tile in the bottom-right HUD of that player while the bow is the held weapon.

Clips (`Assets/Art/Player/Mixamo`):
- Sword and shield: 49 `SwordShield_*` clips (attack 1-4, slash 1-5, block, crouch block, kick, run, strafe, walk, idle, impact, death, turn, jump, sheath, casting, power up).
- Longbow: `Longbow_Idle01`, `AimWalk{Forward,Back,Left,Right}`, `AimOverdraw`, `AimRecoil`, `DrawArrow`.
- Other: `StaffStrike` (guide boss attack only), `RunAndSwing`, `RunningSlide`, `RunningJump`, `Mesh2MotionAnimations`.
- No clips of any kind for axe, rapier, katana, hammer, short bow or crossbow.

## Per-type table

Legend: Have = exists in repo. Missing = must be made or sourced.
Clip names are proposed. Core set per melee type: idle, walk, run, strafe (x4 or 2D blend), light x3 combo, dodge reuse (shared), block/guard (if it guards), impact, death (shared), equip/sheath. Shared clips (dodge, death, impact, jump, turn) can stay on sword and shield and be reused across types to save cost.

### Sword and shield (baseline, ships)
- Clips: have 49. Gap: no shield bash clip beyond `Kick`.
- Mesh: have `Sword.fbx`, `Shield.fbx`.
- Stats and feel: balanced. Reach 1.2, light 28 dmg, 8 stamina, guards and parries only with a shield in the offhand. The reference every other type is tuned against.
- Missing: nothing blocking.

### Longbow
- Clips: have idle, 4 aim walks, overdraw, recoil, draw arrow. Gap: unaimed locomotion (walk, run, strafe) with bow stowed or held low, dodge-with-bow, melee shove, equip.
- Mesh: have `Bow_Wooden.fbx`, `Arrow.fbx`.
- Stats and feel: reach 2.5 (code placeholder, needs a real projectile range), slow draw, held draw adds damage, high stamina cost while drawn. Rewards positioning, punishes being closed on.
- Code needed: projectile, charge draw, aim camera. A bow already exists in the catalog as a placeholder.
- Cost: low for animation (mostly present), medium for code.

### Hammer (two-handed)
- Clips: missing all. Needed: idle, walk, run, strafe, light x2 (overhead, sweep), overhead ability, impact, equip, guard-less dodge reuse.
- Mesh: have `Hammer_Double.fbx` (already has `BoneHammer` grip spec).
- Stats and feel: slow and heavy. Windup about 0.35, recovery about 0.5, same time to kill as the sword (D-179), stamina about 16, high stagger, no shield. Poise break against armoured enemies. Commits the player.
- Cost: medium. Whole new two-handed set.

### Axe (one-handed)
- Clips: missing all. Can pair with shield, so it could reuse the sword and shield locomotion, block and impact sets and only add attack clips (light x3, chop ability).
- Mesh: missing. Source: Quaternius or other CC0 pack first. Blender build only after author approval.
- Stats and feel: between sword and hammer. Slightly slower, higher damage, short reach 1.0, bonus against shields or guard. Chop, not slash.
- Cost: low to medium if locomotion reuses sword and shield. Cheapest new melee type.

### Rapier
- Clips: missing all. Needed: idle (en garde), walk, run, strafe, thrust x2, lunge (ability), parry-riposte, impact, equip.
- Mesh: missing.
- Stats and feel: fast, long reach 1.6, low damage, low stamina 5, narrow arc, parry-riposte focus. Rewards timing. No shield (off-hand free).
- Cost: medium-high. Full new set with a distinct stance.

### Katana
- Clips: missing all. Needed: idle, walk, run, strafe, draw-cut (from sheath), light x3, guard/parry, impact, sheath.
- Mesh: missing.
- Stats and feel: fast, fluid, stance-driven, medium reach 1.4, bleed-style damage, two-handed. Closest to sword so risk of "reskinned sword" is high.
- Cost: high. Two weapons in one (draw state).
- Fit: weakest for the setting. Grimdark European-medieval tone. Recommend cut or last.

### Short bow
- Clips: missing. Can reuse the longbow aim set with a faster draw. Needs distinct quick-draw, run-and-shoot.
- Mesh: missing (recolour or scale of `Bow_Wooden.fbx` is possible, author decision).
- Stats and feel: faster draw, lower damage, shorter range, mobile.
- Cost: low if it shares the longbow rig and clips. Risk: too similar to longbow. Option: merge into one bow type with a light/heavy draw instead.

### Crossbow
- Clips: missing. Needed: idle, aim walk x4, shoot, long reload, equip.
- Mesh: missing.
- Stats and feel: no draw time, slow reload (2 to 3s), high damage, slow turn while aiming. Tension is the reload window.
- Cost: medium. Reload clip and loop are the bulk.

## Constraints

- Co-op, Ch1 and the torch flow rely on the current loadout. Ch1 players wake gearless and take the sword and shield from cairn 1 (D-165, D-182). Do not change Ch1 loadouts.
- Playtest bot (`archive/design/playtest.md` coupling table): any change to weapon ids, classes or tuning constants touches checks. Update `Assets/Game/Playtest` and that doc in the same change.
- QA scenarios: player animation rows are added only when a clip is added. Player shots only front and left side.
- Items: no loot treadmill, so each type is a few hand-placed finds, not random drops.
- Animation source: Mixamo or Mesh2Motion (existing pipeline) or `unity-tools` in Blender. Blender runs need author approval first.

## Proposed build order

1. Foundation (no art): a `WeaponClass` enum or data field, per-type ability profile (two abilities per weapon), per-type animator layer selection. Without this, every later type is a hack on string ids.
2. Longbow polish (ships Ch1): add stowed locomotion and equip clips, projectile and charge. Most clips already exist.
3. Hammer (Ch1 stretch or Ch2): mesh exists, one new clip set. Gives the first strongly different melee feel.
4. Axe: cheapest new melee type, shares sword and shield locomotion. Needs a mesh.
5. Crossbow: new reload loop, distinct from bow.
6. Rapier: new stance set.
7. Short bow: only if it can be made distinct from the longbow. Otherwise fold into longbow.
8. Katana: last or cut.

## Ch1 versus later

- Ch1 (M-034 and near): sword and shield, torch, longbow. No new weapon types. Only the foundation work if it is cheap.
- Next milestone: hammer, axe.
- Later: crossbow, rapier.
- Maybe never: short bow, katana.

## Rough cost (per type, art plus code)

| Type | Clips to make | Mesh | Code | Estimate |
|---|---|---|---|---|
| Longbow polish | about 6 | have | projectile, charge | 2 to 3 days |
| Hammer | about 14 | have | abilities, stagger | 3 to 4 days |
| Axe | about 6 (reuse locomotion) | needed | low | 2 days |
| Crossbow | about 10 | needed | reload | 3 days |
| Rapier | about 14 | needed | riposte | 4 days |
| Short bow | about 4 | needed | low | 1 to 2 days |
| Katana | about 16 | needed | draw state | 4 to 5 days |

Estimates are rough and assume Mixamo-style sourced clips. Hand-authored Blender clips cost more.

## Open questions for the author

1. Is a Blender run approved for meshes and clips, or stay with sourced CC0 and Mixamo?
2. Merge short bow into longbow with a draw-time option?
3. Keep or cut katana (tone fit)?
4. Should hammer guard or is it pure commit?

## Ch1 chest weapons (T-895)

Built as player items: falchion (sword family, sword combo), shortsword and dagger (two-step Stab chain: Stab_3, clip 13, then Stab_2, clip 12, as the finisher), axe (axe chain), mace (mace chain). The Filleting knife reuses the dagger definition. Each lies in a hidden Ch1 chest (see `ch1-finds.md`). Light attack numbers are first guesses in `CombatTuning`. No golden sword, spear or hammer item.
