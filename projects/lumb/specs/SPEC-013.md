+++
id     = "SPEC-013"
title  = "Area 1 art pipeline and visual slice"
status = "accepted"
+++
# Area 1 art pipeline (Blender to Unity) and visual slice

Read this before any Area 1 art or rendering ticket. It records how the Black Lake slice was built, how to run it, and what is still short of AA quality.

## Goal
Area 1 should reach AA-level visuals in the spirit of the concept art (cold teal, wet dark rock, a moonlit well shaft, mist, webs, moss). The concept art is for colour, mood and style only; it contains no creatures to copy. Concept art and reference renders: `C:/Users/confo/ov-workspace/projects/lumb/refs/area1/concept/` and `C:/Users/confo/ov-workspace/projects/lumb/refs/area1/compare_slice.png` (concept 001 vs the current Unity render). Map: `C:/Users/confo/ov-workspace/projects/lumb/refs/area1/area_1_map_002.svg`.

## Where things live
- Repo, committed outputs only: `Assets/Resources/Area1/Area1_Cave.fbx`, `Assets/Resources/Area1/Textures/*.png` (sets named `Cave_<Set>_Albedo|Normal|Mask`; Mask is R metallic, G occlusion, A smoothness), `Assets/Resources/Area1/Materials/*.mat`, `Assets/Resources/Rendering/LightShaft.shader`.
- Repo code: `Assets/Game/Regions/Hollow/Area1/` (`Area1Map.cs` holds the layout for the game until T-229 loads it from `Assets/Resources/Area1/scene.json`, a copy of `refs/area1/scene.json`; `Area1Skin.cs` loads the FBX, swaps materials and hides greybox renderers while keeping their colliders; `CaveAtmosphere.cs` lake glow and shaft beam; `CavePostProcess.cs` grade; `WaterScroll.cs`; `CaveLighting.cs`), `Editor/Area1ShotTool.cs`, `Editor/Area1MaterialBuilder.cs`, and `Assets/Game/Rendering/Editor/` (`ShotRenderer`, `MaterialSetBuilder`, `TextureConventions`, `RendererSetup`).
- Workspace tools, never committed (project rule): `C:/Users/confo/ov-workspace/tools/lumb-art/` with `ucommon.py` (mesh builder, noise, FBX export, previews), `kit.py` (instanced kit pieces), `texgen.py` (tileable PBR textures), and `WORKFLOW.md`. The generator is the unity-tools `scene_mesh` build (separate repo, not editable by workers), driven by `refs/area1/scene_build.json` (style overrides, kit plug-in `kit.py`) and the layout `refs/area1/scene.json`. `area1/area1_cave.py`, `cavemap.py` and `make_svg.py` are retired (D-031). Tools may be edited by workers; keep them readable and update WORKFLOW.md when behaviour changes.

## How to run (Windows, from the repo root; the Unity editor GUI must not be open on the project)
1. Generate geometry: `unity-tools run C:/Users/confo/ov-workspace/projects/lumb/refs/area1/scene_build.json` (scene_mesh build from `refs/area1/scene.json`; writes `refs/area1/build/Area1_Cave.fbx`, the blend and previews). Check the layout first with `unity-tools scene validate refs/area1/scene.json`; draw the map with `unity-tools scene map`. Copy `build/Area1_Cave.fbx` to `Assets/Resources/Area1/`.
2. Generate textures: `python C:/Users/confo/ov-workspace/tools/lumb-art/texgen.py C:/Users/confo/ov-workspace/projects/lumb/refs/area1/build/textures 1024`, copy the PNGs to `Assets/Resources/Area1/Textures/`.
3. Rebuild materials after changing textures or material settings: `"C:/Program Files/Unity/Hub/Editor/6000.6.9f1/Editor/Unity.exe" -batchmode -projectPath . -quit -executeMethod Lumb.Regions.Hollow.Area1.Editor.Area1MaterialBuilder.Build`.
4. Render the real Unity view: `"C:/Program Files/Unity/Hub/Editor/6000.6.9f1/Editor/Unity.exe" -batchmode -projectPath . -quit -executeMethod Lumb.Regions.Hollow.Area1.Editor.Area1ShotTool.Render -shotDir <dir>` (no `-nographics`; needs the GPU; add `-shotFill 1` for a debug fill light that shows geometry in the dark). Shots are defined in `Area1ShotTool.Shots()`; add shots for the zone you change. View the PNGs before finishing and attach or describe what you saw.
5. Tests: `-runTests -testPlatform EditMode -testFilter Lumb.Regions.Hollow.Area1.Tests -testResults <file>` (this one may use `-nographics`). `Area1SkinTests` checks the skin's bounds against the zone footprints (catches mirroring and scale), that kit pieces share meshes, and that the cave materials are applied.
6. Unity makes the `.meta` files on import; commit them with their assets. Do not hand-edit `.meta`, `.mat` or scene YAML: build assets from editor scripts.

## Conventions that must be kept
- Generator vertices are Unity world coordinates; `ucommon.to_blender` is `(x, y, z) -> (-x, -z, y)` and is verified by the bounds test. Do not change it.
- Materials are double sided; visual meshes never sit inside walkable space (walls displace outward only, ceilings up, floors down) because collision is still the greybox boxes.
- Kit pieces are shared mesh data placed as instances (`kit.Kit.place`), so the FBX stores each once. Placements are baked into the FBX; no placement JSON in the repo.
- Box-projected world-scale UVs (6 m per texture repeat, `ucommon.UV_TILE`) let any tileable set map without authored UVs.
- Texture import rules are opt-in by suffix (`_Albedo`, `_Normal`, `_Mask`) under a `/Textures/` folder, so unrelated assets are never re-imported.
- Shaders loaded by code live in `Assets/Resources/` so builds include them; material keywords are baked into committed `.mat` files, not set at runtime (player builds strip runtime keywords).
- Generated art is seeded (`ucommon.SEED`) so output is reproducible.

## Lessons
- URP ignores Volumes until the renderer data has post-processing data (`RendererSetup.EnablePostProcessing` fixed this once) and the camera has `renderPostProcessing` on (`CavePostProcess.EnableOn`).
- The default skybox reflection makes water a bright mirror; `CaveLighting` sets `reflectionIntensity` to 0 and removes the skybox.
- Point and spot intensities in URP need hundreds of units at 20 m. The cave is lit by the player glow, a cold `Lake_Glow` point light, the shaft spot light and an additive `Shaft_Beam` mesh.
- Blender renders and Unity renders look very different. Always judge in the Unity shot tool.

## State after the Black Lake slice (what exists and what is short of AA)
Exists: textured rock, floor and moss materials; wet floor; instanced stalactites, stalagmites, boulders and a hero slab in the lake zone only; lake zone walls at 0.8 m resolution; shaft beam; lake glow; cold grade (bloom, vignette, tonemapping); rippling water normals.
Short of AA: water reads as a black void with no reflection; no mist or volumetric fog; no moss or rock foreground clutter; webs are thin geometry tubes; stalactites read as blades; rock texture reads as marble veining rather than rock; rock is procedural noise rather than sculpted; only the lake zone uses the kit and fine walls (the other eleven zones use the earlier procedural pieces); no LODs, occlusion or draw-call plan (about 330k faces, many objects).

## Rules for every ticket in this group
- Only the generated FBX files, texture PNGs, materials, shader and code go in the repo; Blender scripts, `.blend` files and previews stay in the workspace.
- Art that needs human authoring (sculpting, purchased or downloaded packs) is a monkey ticket; workers never invent binary assets.
- Do not name other games anywhere in tickets, comments or docs; describe visual requirements in plain terms.
- Keep each Area 1 EditMode test green (`Lumb.Regions.Hollow.Area1.Tests`) and add or update tests next to the code.

## Feedback
pass: approved
