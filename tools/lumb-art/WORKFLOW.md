# Generated asset workflow (Blender -> Unity)

Proven on Area 1 (`area1/`). Shared code: `ucommon.py`. Rules come from the lumb project notes: scripts, `.blend` files, previews and concept art stay in the workspace; only the exported FBX is committed.

## Update 2026-11-25: generator moved to unity-tools

Geometry is built by `unity-tools run <workspace>/projects/lumb/refs/area1/scene_build.json` (scene_mesh). Layout is `refs/area1/scene.json` (validate with `unity-tools scene validate`, map with `unity-tools scene map`); tuning is `style` in scene_build.json; kit pieces still come from `kit.py`, textures from `texgen.py`. `area1/area1_cave.py`, `cavemap.py`, `layout.py`, `solve.py`, `emit.py` and `make_svg.py` are retired and kept only for reference: do not edit them. Pipeline steps 1 to 3 and the build command below describe the old generator; the Unity side (steps 5 to 7) is unchanged.

## Pipeline

1. **Spec lives in C#.** The game's data (zone outlines, links, cover positions) is the source of truth. The generator parses it (`area1/cavemap.py`), so layout and art cannot drift.
2. **Generator** (`area1_cave.py`) builds meshes in Unity world coordinates with `ucommon.Mesh`, one object per material class and zone (`Floor_Z01`, `Rock_Z01`, `Moss_Z01`, `Web_Z01`). Seeded RNG, so output is reproducible.
3. **Export** `ucommon.export_fbx` (Blender -> Unity axis mapping `(x, y, z) -> (-x, -z, y)` verified by test; no materials in the FBX).
4. **Preview** `ucommon.render_shots` renders PNGs from chosen eye/target points into `refs/<asset>/build/previews`. Look at them before importing.
5. **Import** copy the FBX to `Assets/Resources/<Asset>/`; Unity generates the `.meta` (needs the editor closed: `-batchmode` refuses an open project).
6. **Skin at runtime** (`Area1Skin`): instantiate the FBX, assign one double-sided material copy plus per-class colour via `MaterialPropertyBlock`, hide greybox renderers but keep their colliders.
7. **Verify** an EditMode test compares the imported meshes' bounds to the game data (catches mirroring, unit scale and offset), run with `-testFilter`.

Build command:
`blender.exe -b --python tools/lumb-art/area1/area1_cave.py -- <workspace refs>/area1/build` (add `-- --no-render` to skip previews).

## Conventions that paid off

- **Greybox keeps collision, art is visual-only.** Visual walls displace outward, ceilings upward, floors downward only, so art never sits inside walkable space.
- **Double-sided material** removes any dependence on winding/handedness.
- **Shared vertices at seams**: walls, ceiling and floor boundaries come from one sampled ring, with displacement damped near doorways.
- **Merge per class** to keep object counts low (about 60 objects, 170k faces for Area 1).
- Write files LF-safe: the Write tool produced CRLF Python; read with universal newlines before patching.

## Gaps and next improvements

| Gap | Improvement |
|---|---|
| Walls read flat under dim light; no surface detail | Generate a tileable normal/albedo texture (numpy) and add box-projected UVs, or a URP triplanar shader graph; add vertex-colour moisture/AO |
| Webs and props are untextured primitives | Alpha-cut web texture on quads; prop library (rocks, bones, crates) as separate FBX with Unity prefabs instead of per-zone merged meshes |
| Generator is one 500-line script | Split into `zones.py`, `props.py`, `links.py`; one entry script per asset; common CLI (`--seed`, `--no-render`, `--only Z02`) |
| Preview shots are hand-picked | Auto contact sheet (all zones in one PNG) and a Blender-vs-concept side-by-side image |
| Manual import + test steps | One `build_asset.ps1`: blender -> copy FBX -> unity import -> filtered tests -> print pass/fail (still needs the editor closed) |
| Importer defaults only | Editor script setting FBX import (no colliders, no materials, lightmap UVs off) so it is committed config, not defaults |
| Lighting judged by eye | Bake a Blender-vs-Unity comparison later; add a QA scenario (`Lumb.QaScenarios`) that screenshots POVs in Unity |
| Lakes, shaft, water are still code-built | Add them to the generator once water shading is decided |
| Only static geometry | Same pattern extends to characters/props: Blender rig script -> FBX -> importer config -> animator tests |

## Adding a new asset

1. Put the layout/data in C# first; add parse helpers beside `cavemap.py`.
2. Copy `area1_cave.py` as a template, import `ucommon`, define `COLORS` and `preview_shots()`.
3. Add a `<Asset>Skin.cs` modelled on `Area1Skin` and an EditMode bounds test modelled on `Area1SkinTests`.
4. Run, inspect previews, import, test, commit FBX plus `.meta`.

## Vertical slice update (Black Lake)

New reusable pieces, all in the workspace except the committed outputs:

| Piece | Where | Purpose |
|---|---|---|
| `texgen.py` | tools | Tileable albedo/normal/mask sets (FFT noise); swap any set for authored files of the same names |
| `kit.py` + `ucommon.box_project` | tools | Detailed kit pieces instanced as shared mesh data; world-scale box UVs so any tileable set maps |
| `Lumb.Rendering.Editor` | Assets/Game/Rendering | `ShotRenderer` (edit-mode PNG renders through URP), `TextureConventions`, `MaterialSetBuilder`, `RendererSetup` |
| `Area1ShotTool` | Area1/Editor | `-executeMethod ...Area1ShotTool.Render -shotDir DIR` (no `-nographics`; `-shotFill 1` adds a debug fill light) |
| `CaveAtmosphere`, `CavePostProcess`, `WaterScroll` | Area1 | Lake glow, shaft beam shader, grade volume, rippling water |

Loop that works: edit generator -> Blender (`--no-render`) -> copy FBX -> Unity `MaterialBuilder` -> Unity `ShotTool` -> view PNGs -> filtered tests.

Lessons: URP ignores volumes until the renderer has post-processing data; default skybox reflections make water read as a bright mirror (set `reflectionIntensity` 0); spot/point intensities in URP need hundreds at 20 m; keep texture-import rules opt-in by suffix or they rewrite unrelated `.meta` files; shaders loaded by code must live in `Resources`.

Slice result: mood, light shaft and stalactite silhouettes are directionally right; still missing vs concept art: mist/volumetric fog, readable water with reflections, moss/rock foreground clutter, web drapes with alpha textures, true sculpted rock kit. Next: roll the kit to all zones, alpha-card webs, planar reflection or screen-space reflection for the lake, particle mist and drips, hand-sculpted hero pieces.

## Delivered kit in the generator (T-206)

`kit.Kit(procedural=False)` imports Kit_Stalactite/Stalagmite/Boulder_N.fbx from refs/area1/inbox, re-bases the origin to the contact point (top for stalactites, base otherwise), scales stalactites and stalagmites to height 1, decimates above 5,000 triangles and shares the mesh data. A missing file falls back to the procedural piece. Set `"args": {"procedural": true}` under `style.kit` in scene_build.json for the old kit. `texgen.py` copies Kit_Wall_* to Cave_Rock by default; `--procedural` restores the generated rock set. Floor, moss and water stay procedural.

## Kit export and painterly textures (T-205)

| Script | Purpose |
|---|---|
| `kit_cave.py` | `wall_panel`, `ceiling_panel`, `column`; panel edges are damped to one shared profile so any variants butt together |
| `build_kit.py` | `blender -b --python build_kit.py -- <out_dir>` exports every kit piece as its own FBX at the origin (Kit_Wall_0, Kit_Stalactite_0..2, ...) |
| `texgen_paint.py` | `python texgen_paint.py <out_dir> [size]` writes a Kit_<Piece>_Albedo/Normal/Mask set per piece with a painterly look (palette ramp, brush streaks, edge highlights, cavity ink) |

Target look is painterly stylised semi-realism, so photoscans were rejected. Painted height comes from two layers of warped Voronoi facets (flat-shaded planes with painted edge lines) plus strata and brush streaks. Known weaknesses: colour is bimodal (cool blue vs warm tan) and facets can read like cracked glaze; tune palettes and facet scale after judging on meshes in the Unity shot tool. Kit_Slab and Kit_Floor were dropped (D-030, floor slab not needed). Unity import and bounds checks of the kit pieces are not done yet.
