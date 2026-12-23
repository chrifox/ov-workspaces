# Poly Pizza models (2026-12-07)

| File | Source | Author | Licence | Credit |
|---|---|---|---|---|
| stag/stag.glb | https://poly.pizza/m/tQdzbZ1Cmw | Quaternius | CC0 1.0 | none needed |
| doe/doe.glb | https://poly.pizza/m/T6Cs7tmMHJ | Quaternius | CC0 1.0 | none needed |
| boar3/boar3.glb | https://poly.pizza/m/57fSWum6F1P | Poly by Google | CC-BY 3.0 | "Boar" by Poly by Google, CC-BY 3.0 (https://poly.pizza/m/57fSWum6F1P) |

Licence read from each Poly Pizza page. Stag and doe: rigged, 13 clips (Idle, Walk, Gallop, Attack_Headbutt, Attack_Kick, Death, HitReact L/R, Eating). Boar: static mesh, no rig, no clips. Not yet converted or copied into lumb.

## Converted and in lumb (2026-12-07, commit fd0df724)

- `convert.py` (Blender 5.3 headless): drops the stray Icosphere, bakes the 100x armature scale into the bones, meshes and clips, skins the bone-parented horns to Head, keeps 7 clips renamed for EnemyClips (Idle, Walk, Run, Attack, Hit, Death, Graze). Run: `blender -b -P convert.py -- <glb> <fbx> <name> <height m>`.
- `out/Ch1_Stag.fbx` (1.45 m body, about 2.0 m with antlers) replaced `Ch1_Stag.fbx`. `out/Ch1_Deer.fbx` (doe, 1.2 m) replaced the WildMesh deer `Ch1_Deer.fbx`. The WildMesh textures were removed from lumb.
- Both are untextured (material colours only). Loops are set by `DeerClipImport.cs`.
- Everything here is a stand-in: the plan is to replace almost all models with commissioned art if the Unity Fellowship funds it.

## Boar (2026-12-07)

- Built by `tools/lumb-art/boar_build2.py` (copy of `boar_build.py`; run `BOAR_FLIP=1 blender -b --python boar_build2.py -- <out dir>`). Same 10 bones and clips (Boar_Idle, Walk, Attack, Sleep, Hit, Death) as the old boar; skinned to the Poly by Google mesh, 1.4 m long, 0.79 m high, albedo from the glb texture. Previews in `boar_build/`.
- The rig is rotated 180 degrees about Z at export so the boar faces Blender -Y (Unity +Z, per the workspace rule). Check facing in Unity: the old boar had its head on Blender +Y and may have faced backwards.
- The hilily boar (refs/boar) is superseded and unused. Credit: "Boar" by Poly by Google, CC BY 3.0.

## Props (2026-12-07, chosen by the author)

| File | Source | Author | Licence | Use |
|---|---|---|---|---|
| cart/cart.glb | https://poly.pizza/m/NBDHe8J7f9 ("Broken Cart") | Quaternius | CC0 1.0 | overturned cart, road glimpse |
| torch_hand/torch_hand.glb | https://poly.pizza/m/pNsfJzhXiD ("Wooden Torch") | Quaternius | CC0 1.0 | hand-held torch (Tana, hollow) |
| torch_wall/torch_wall.glb | https://poly.pizza/m/Gq38E7hFZw ("Torch") | Quaternius | CC0 1.0 | wall torch for underground ruins and interiors |

Standing torches: build from primitives in code; a VFX flame only on the few that are lit (heat and light draw ghouls, so most are cold). Not converted or copied into lumb yet.
| campsite/campsite.glb | https://poly.pizza/m/Azj9hJwwwG ("Bonfire") | Quaternius | CC0 1.0 | cold fire ring for abandoned campsites (logs, ring of stones; no flame mesh) |

## Superseded for style (2026-12-07)

The author finds the Quaternius and other Poly Pizza models too cartoony for the game. The cart, hand torch and Quaternius animals are in lumb as stand-ins; the Bonfire (campsite) and wall torch are replaced by Poly Haven picks below. See refs/polyhaven/SOURCE.md.

## Rock hole fix (2026-12-07)

`fix_holes.py` closes holes in `Ch1_Rock_070.fbx` (95 open edges, 2 loops) and `Ch1_Rock_100.fbx` (5 open edges plus 2 non-manifold). Originals are in `rocks_orig/`. Both are now 0 boundary and 0 non-manifold edges, same dimensions. New faces use a flat UV (average of the neighbouring UVs). `Ch1_Rock_040` and `Ch1_Rock_150` were already clean. Rocks look Tripo-made: terms still unsaved (T-631).

## Wall torch (2026-12-08, T-678)
torch_wall (Quaternius, CC0 1.0) converted to Ch1_TorchWall.fbx (Body plus separate FlameMesh) in lumb Assets/Resources/Ch1/Props. No credit required.

## Letter scroll
https://poly.pizza/m/MWGB9nxMIc "Scroll", Quaternius, CC0. 956 tris, beige paper + dark red seal. convert_static.py, 0.3 m long, lying flat. Lumb: Ch1_Letter.fbx, used by the hollow letter pickup. Alternatives left unused: Parchment IrjGNYRB3f, Scroll QDfuU9mE6V.

Note: the tools/lumb-art scripts named here are deleted; they are in the workspace git history.
