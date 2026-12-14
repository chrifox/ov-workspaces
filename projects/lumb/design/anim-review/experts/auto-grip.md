# Automatic weapon grips (design)

## Findings in the repo
- No in-editor grip tuning tool exists. Grep for GripTable/Grip/Tune in Editor folders finds nothing; the only weapon editor file is `Player/Editor/MixamoWeaponClipPostprocessor.cs` (clip import settings). `PlayerAssetBuilder.Prefab.cs` creates `socket_mainhand`/`socket_offhand` from the l/r hand bones.
- `GripTable.cs` is a static dictionary `(item, GripPose) -> Grip(position, euler)`. `WeaponModels.Spec(item, pose, ...)` turns a row into an `ItemSpec` (static readonly fields); `WeaponModels.Create` instantiates the FBX under the socket, sets `localScale = ModelScale`, then `localPosition/localRotation = spec` (the grip is "socket <- model-origin" transform). `PlayerBody` slots (`SwordSlot`, `ShieldSlot`, ...) choose Bone vs Held spec; `CharacterScenario.Hold(...)` is the QA hook.
- Reference rows: sword Bone `(0.03,0.03,0.06) / (130.5,211.4,24.6)`, shield Bone `(-0.025,0.018,0.137) / (73.5,284.9,216.6)`. Bow Bone is also hand-tuned, so it is a free held-out test. Hammer/staff Bone rows are zero (raw FBX frame).
- Held/Idle/Combat poses are floating (non-bone) offsets and stay hand data; this design covers Bone only.
- Pack materials: handle = DarkWood/LightWood, metal = Steel/LightSteel/DarkSteel (Sword, Spear, Axe_Small share this set). Bows are wood only; shields mixed.

## Core idea
A grip is two things: (a) features of the model in model space (grip point `c`, long axis `a`, flat/edge normal `n`), and (b) a fixed target frame in socket space, calibrated once from the sword and shield. Solve `R, t` so model features land on the target features. No per-weapon numbers.

## Algorithm
1. Sample: read mesh vertices per submesh with material name (FBX import with Read/Write on is only needed in the editor; baking happens offline). Transform to the prefab root space, applying the FBX root scale and `ModelScale`. Weight vertices by triangle area (area-weighted samples) so dense pommel geometry does not skew centroids.
2. Classify handle vs metal by material name: wood set W, metal set M. If W is empty (bow) use all verts; if M is empty treat as wood-only.
3. Features by class (table below):
   - `cw` = centroid of W, `cm` = centroid of M.
   - Long axis `a`: blade/dagger/axe/spear = unit(cm - cw) (handle to head), sign included. Cross-check with PCA: the largest-variance axis of all verts must have |dot| > 0.8 with `a`, else fail the bake loudly.
   - Normal `n`: smallest-variance PCA axis of M (blade flat). For shield/bow the smallest-variance axis of all verts. Sign: skewness (sign of mean minus bbox midpoint along `n`) for shield (dome front) and bow (limbs curve toward target); resolved the same way on the calibration model, so the sign is consistent.
   - Grip point `c`: W centroid projected on the axis, then moved along `a` by class `gripAlong` (fraction of handle length, from the W extent along `a`: 0 = pommel end, 1 = guard end). Shield `c` = bbox centre of all verts pushed to the back face along `-n` by `strapDepth`. Bow `c` = bbox centre along limb axis, at the belly (back face) of the grip along `n`.
4. Calibrate once (see below) to get target frame `T = {c_s, a_s, n_s}` per hand-role (blade-in-main, shield-in-off, bow-in-off).
5. Solve rotation: `R1 = FromToRotation(a, a_s)`; then roll about `a_s` so `R1*n` matches `n_s` (project both onto the plane perpendicular to `a_s`, `SignedAngle`). `R = Roll * R1`.
6. Solve position: `t = c_s - R * c` (c already includes scale). Apply class `offset` (data) in socket space after the solve.
7. Output `Grip(position = t, euler = R.eulerAngles)` into the Bone row.

## Calibration (once, in the baker)
- Run steps 1-3 on `Sword.fbx` and `Shield.fbx` to get their model features `(c, a, n)`.
- Take the hand-tuned reference grips `G` from the current rows: `c_s = G.pos + G.rot*c`, `a_s = G.rot*a`, `n_s = G.rot*n`. That is the inversion: "what a sword looks like in this hand".
- Keep the two reference rows as data (`ReferenceGrips`) and never regenerate them. Calibration targets are recomputed at bake time, so nothing is hard-coded.
- Cross-check: solve the bow with the shield-style off-hand target and compare with the hand-tuned bow Bone row; angle error under ~10 degrees and position under ~3 cm means the method is sound. If bigger, the class table (not the algorithm) gets a fix.
- Both-handed one-hand weapons share the sword target (same hand). Off-hand items other than shields/bows reuse the shield target only where a strap exists.

## Data structures (runtime assembly, plain data)
```
enum GripClass { Blade, Dagger, Axe, Mace, Spear, Shield, Bow }
readonly struct GripClassSpec   // the class table, constants
{ GripClass Class; Hand Hand; float GripAlong; float StrapDepth;
  Vector3 SocketOffset; Vector3 EulerOffset; bool UseWoodAxis; }
readonly struct ModelFeatures { Vector3 C, A, N; float HandleLength, HeadLength; }
readonly struct GripTarget   { Vector3 C, A, N; }   // per hand role, calibrated
```
Per-item data stays small: `(item, resource, GripClass, optional SocketOffset/EulerOffset delta)`. Poses other than Bone keep their existing absolute rows.

## Class table (defaults; tune the number once per class, never per weapon)
| Class | Items | a (handle to head) | Grip point | Extra |
|---|---|---|---|---|
| Blade | Sword, Sword_2, Sword_Golden, Shortsword | wood to steel | W centroid, along 0.5 | none (reference) |
| Dagger | Dagger_2 | wood to steel | W centroid | none; same target as Blade, reverse-grip is a different clip, not a different grip |
| Axe | Axe_Small | shaft axis = PCA of W; head side = toward M centroid | W along 0.30 from pommel | blade edge faces `n_s` (edge direction = M major axis perpendicular to `a`) |
| Mace/Hammer | Hammer_Small | shaft PCA, head = M side | along 0.20 (pommel at palm) | none |
| Spear | Spear | wood to steel | W along 0.33 from the pommel end (a third up the shaft) | length 3x blade: keep tip height under head height by clamping lift; check clip |
| Shield | Shield, Shield_Heater, Shield_Round | `n` out the front | bbox centre, `StrapDepth` behind the rim plane | shield-in-off-hand uses the shield target; rim up = largest in-plane variance axis |
| Bow | Bow_Wooden, Bow_Wooden2 | limb axis = largest PCA axis | bbox centre | `n` = limbs toward target; string handled by arrow row, left as is |
Overrides live in the class spec or as a per-item delta row; never in solver code.

## Where to implement
Recommended: pure solver in the runtime assembly (testable), baked offline by an editor tool into a generated table. Not runtime in `Create`.
- Runtime in `WeaponModels.Create`: pros: zero stored data, new FBX just works. Cons: needs Read/Write meshes or per-instantiate vertex scans (cost and build size), static-readonly `ItemSpec`s are built before any model loads, results cannot be reviewed or diffed, a mis-detected axis fails silently in play.
- `AssetPostprocessor`: pros: automatic on import. Cons: reimport loops if it writes assets, import order issues with the sword/shield calibration reads, hidden side effects. Use at most to flag stale data.
- Editor baker (recommended): menu `Lumb/Weapons/Bake Grips` runs the solver over `Resources/Weapons/*.fbx` listed in a class manifest and writes `GripTable.Generated.cs` (a partial dictionary of Bone rows). Pros: output diffable and reviewable in git, no hand-edited YAML, no runtime cost, one-shot "regenerate all" when the convention changes. Cons: a domain reload after bake; stale if someone forgets, so add the staleness test below.
- Repo rules: no comments by default; editor tools preferred; no hand-edited YAML (the generated output is C# written by the tool, and the manifest is C# constants).

## File / function layout
- `Player/GripClass.cs`: enums, `GripClassSpec` table.
- `Player/GripSolver.cs` (runtime asm, no UnityEditor): `ModelFeatures Extract(MeshSample[] samples, GripClassSpec)`, `GripTarget Calibrate(Grip reference, ModelFeatures)`, `Grip Solve(ModelFeatures, GripTarget, GripClassSpec)`.
- `Player/Editor/GripBaker.cs`: loads FBX via `AssetDatabase`, builds `MeshSample[]` from `MeshFilter`/`SkinnedMeshRenderer` plus material names, calls the solver, writes `GripTable.Generated.cs`.
- `Player/GripTable.cs`: becomes `partial`; keeps hand reference rows (sword, shield, bow, staff poses, Held rows), merges generated rows.
- `Player/WeaponModels.cs`: new `ItemSpec`s are one line each via `Spec(item, GripPose.Bone, ...)`; no other change.
- Tests next to code (EditMode): `GripSolverTests` (synthetic meshes: a stick with wood handle and steel head must land the head at `a_s` for every class; a translated/rotated/scaled copy gives the same grip), `GripBakeStaleTests` (re-solve every manifest FBX, compare to the generated table within 1e-3; plus sword and shield reproduce their reference rows exactly; bow within the tolerance above).

## Limits and per-clip handling
- Automatic fitting fixes the static grip only. Mocap (Mixamo SwordShield_/Stab_/Club_/Longbow_) hand poses differ per clip: the fingers wrap an imaginary handle whose position and tilt drift by a few cm and degrees, and a sword-and-shield clip was captured with a different sword than a spear clip. Expect small residual float or clipping in some clips.
- Pick the clip family per class (blade uses SwordShield_, spear uses Stab_, mace/axe uses Club_) so the grip matches the mocap's implied prop; do not force one clip set across classes.
- Per-clip offsets: data only if QA shows a visible miss: `ClipGripOffset(item, clip) -> (dPos, dEuler)` default zero, applied in the slot when that clip plays (precedent: Idle/Combat staff rows). Do not add them speculatively.
- Better long-term fix for persistent misses: a two-bone / hand IK constraint (Animation Rigging) that pins the grip point to the hand's palm target while the weapon keeps its solved rotation. Out of scope now.

## Verification (QA rows only; author triggers the QA run, it is disruptive)
Add rows to the Character scenario using the existing `Hold(...)` helper, no builds or tests invoked from this design:
1. One row per new weapon in its class clip at the clip's idle frame: held model with a screenshot of the hand; pass if the grip point sits in the palm, blade or head points forward/up like the reference sword, flat faces the right way.
2. Reference row: the original sword and shield with the baked table; must look identical to now (regression).
3. Bow held-out row: bow from the baked table vs the hand-tuned bow in the same frame.
4. Per class one attack/swing frame (peak of stab, chop, cast) to catch the per-clip drift; any row that visibly fails gets a `ClipGripOffset` or a class-table change, not a per-weapon hand tweak.
5. Number of failing rows by class decides whether the class table is wrong (all in class fail) or a clip offset is needed (one clip fails).
