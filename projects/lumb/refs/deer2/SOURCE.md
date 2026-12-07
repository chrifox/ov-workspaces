# Ch1 deer (refs/deer2)

Credit line: Realistic Deer 3D Model 2.0 (Demo) by WildMesh 3D, CC BY 4.0

- Source file: `deer_demo.glb` (Sketchfab export, generator Sketchfab-16.95.0)
- Title in glb: Realistic Deer 3D Model 2.0 (Demo Free Download)
- Author per glb asset.extras: WildMesh 3D (https://sketchfab.com/WildMesh_3D)
- Licence per glb asset.extras: CC BY 4.0 (http://creativecommons.org/licenses/by/4.0/)
- Sketchfab URL: https://sketchfab.com/3d-models/realistic-deer-3d-model-20-demo-free-download-30bd8d8458c54b0cb2d66cc12471f1d0
- CGTrader link given by the user: https://www.cgtrader.com/designers/landy

FLAG: the author names differ. The glb says WildMesh 3D; the CGTrader link is the designer "landy". Confirm that landy is the same person or studio as WildMesh 3D (or that the CGTrader listing is a legitimate redistribution) before shipping. Attribution under CC BY 4.0 must name the actual author.

## Output (`out/`)

- `Ch1_Deer.fbx`: Mesh and Armature only, 59 bones, 6 takes at 30 fps (idle, walk, run, graze, hit, death)
- `Ch1_Deer_Body_albedo.png` (1024x1024, sRGB), `Ch1_Deer_Antler_albedo.png` (1024x1024, sRGB), `Ch1_Deer_Antler_normal.png` (512x512, Non-Color, set as Normal Map in Unity)
- `previews/`: idle, walk, run (mid gallop), graze, death end

## What was changed

- Imported the glb; discarded the Sketchfab wrapper empties, the stray `Icosphere` and the 100x node scale.
- The glb rest pose was not the visible pose (bind pose about 90 m away, animation pulled it back). Baked the frame-0 pose into the meshes, rebuilt the armature from that pose and re-keyed the idle from the old rig's world matrices.
- Scale 0.01 so 1 unit = 1 m, rotated so the deer faces Blender -Y (Unity +Z), origin at the floor midway between the four hooves. Scale (1,1,1), rotation 0 on all objects.
- Bones: 80 -> 59. Removed `_rootJoint` (Sketchfab wrapper) and 20 `*_end_*` leaf bones that had no weights and sat on a junk point. `Root_01` is the single root, repositioned at the floor origin (non-deforming, 0.3 m long).
- Meshes: body (7,378 verts, 13,048 tris, 58 weight groups) and the two antler meshes joined into `Deer_Antlers` (1,848 verts, 2,912 tris), skinned 100% to `Head_09` (the original antlers were bone-parented, not skinned). Extra antler UV sets removed. Custom normals cleared, smooth shading. Total 15,960 tris.
- Materials renamed `Ch1_Deer_Body`, `Ch1_Deer_Antler`. Textures were already within limits (1024/1024/512) so none were resized. Only albedo (body, antler) and a normal map (antler) exist; no roughness or metal map (roughness is a constant 1.0 body, 0.79 antler).
- Clips were authored procedurally on the existing bones; legs use a planar IK solved per frame and baked to FK keys. All clips are IN PLACE (Root_01 does not travel; the death clip moves Root_01 only to roll the body onto the floor).

| Clip | Frames (key range) | Length | Loop |
|---|---|---|---|
| Deer_Idle | 1-151 | 5.0 s | yes (original idle, trimmed with a 1 s crossfade so the end matches the start) |
| Deer_Walk | 1-25 | 0.8 s | yes (stance foot speed 1.1 m/s) |
| Deer_Run | 1-16 | 0.5 s | yes (rotary gallop, stance foot speed about 4 m/s) |
| Deer_Graze | 1-121 | 4.0 s | yes (head down, chewing, ear flicks, tail twitch) |
| Deer_Hit | 1-16 | 0.5 s | no |
| Deer_Death | 1-46 | 1.5 s | no, holds the last pose |

## Unity import steps (not stored in the FBX)

- Rig: Generic, Root node = `Root_01`.
- Clips: tick Loop Time on Deer_Idle, Deer_Walk, Deer_Run, Deer_Graze. Leave Loop Time off on Deer_Hit and Deer_Death. Takes are named `Armature|Deer_*`.
- Root motion: none. Drive movement from script or CharacterController (clips are in place).
- Antler normal map: mark `Ch1_Deer_Antler_normal.png` as Normal Map.

SUPERSEDED 2026-12-07: replaced in lumb by the CC0 doe in refs/polypizza. Licence never verified; do not use.
