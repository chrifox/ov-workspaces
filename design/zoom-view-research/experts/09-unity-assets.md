# Expert 09: Unity / game asset pipeline (lumb)

## What lumb actually is (measured)
- Repo `repos/lumb`: 1917 .meta, 921 .cs, 101 .asmdef (+ ~50 generated .csproj), 8 .prefab, only 2 scenes (`Bootstrap.unity` 7 KB, `Ch1.unity` **20.5 MB, 32,873 YAML objects, 32,868 GameObjects**), 101 .fbx, 83 audio files, 63 .mat, 10 .asset, 14 .anim/.controller.
- Almost everything is **generated, not hand-authored in Unity**. The world is authored as JSON in the ov workspace (`projects/lumb/design/world.json` + `design/maps/chN-*.scene.json` + `mkchN.mjs` generators), shipped into `Assets/Resources/Ch1/ch1.fbx` + `ch1.modules.json` (1774 lines of modules: name, class, tag, position, yaw, bounds) + `ch1.dressing.json`, and `Resources/World/StreamingWorld.json` lists chapters with `model`, `sidecar`, `offsetX/Z`. Ch1.unity is a rebuilt artefact (most GameObjects are foliage like `alder_743`, `Z01_bracken_3`).
- Authoring lives in the ov workspace, not the repo (memory: "tools/sources stay in ov workspace"): `design/*.md` (story, ch1..ch7, zones, creatures, qa-plan), `concept_art/*.png` + `board.json` (prompt profiles, named by `<area>_<topic>_NNN`), `audio/board.json` (Suno cue prompts), `refs/` (models, rights, polyhaven, sketchfab, characters), `tickets/`, `specs/`, `milestones.toml`.
- Code is organised by feature asmdef under `Assets/Game/<Feature>/Lumb.<Feature>.asmdef` with sibling `Tests/` asmdefs; `references: [...]` is an explicit dependency graph.

## The hierarchy a human wants (project > ... > clip)
Two parallel trees that must be joined, not one:
1. **World tree (story)**: Project > Chapter (ch1..ch7, from world.json) > Zone (Z00..Z06, `zones.md`, module `tag`/name prefix) > Module/Prop (modules.json entry) > asset used (fbx/material/texture).
2. **Asset tree (disk)**: Project > top folder (Art, Game, Resources, Scenes) > feature folder > file > sub-asset (mesh, material, clip, bone) .
3. **Code tree**: asmdef > namespace > class (existing codemap handles C#).
4. **Content tree**: Characters (Player M/F, Guide, GuideDog, creatures) > body fbx > clothing garments (`Resources/Clothing/Starter*{,_Female}.fbx`, Fabrics) > animations (Mixamo, Mesh2Motion, Quaternius clips); Audio > category (amb_, sfx, music cue) > clip; Concept art > area > image.

Recommended top-level lens split of lumb: **World, Characters, Audio, Art, Code, Management (tickets/specs/milestones)**. Chapter is the natural primary axis because tickets, concept art prefixes (`aquifer_`, `arches_`, `bastion_`, `climb_`), design docs (`ch2-climb.md`) and map files all key on it.

## Cross-reference edges (the "related" panel)
- **GUID edges**: `.meta` line 2 `guid:`; refs in YAML as `{fileID: N, guid: <32hex>, type: 2|3}`. Scene/prefab/material/asset files reference by regex `guid: ([0-9a-f]{32})`. Build a `guid -> path` map from all .meta, then per-file out-edge sets; invert for "used by". Scripts are MonoBehaviour refs `m_Script: {fileID: 11500000, guid: X}` -> .cs.meta -> class; asmdef references are by **name** (`GUID:` form also occurs), and asmdef files give code-to-code edges.
- Ch1.unity out-edges collapse to a few hundred distinct GUIDs (e.g. 298 uses of one script guid): **aggregate per scene as `{guid: count}`**, never as per-object edges.
- **Name/path edges (no GUID)**: `StreamingWorld.json.model "Ch1/ch1"` -> Resources path (extensionless); `modules.json source.scene` -> workspace map; `world.json.shipped` relative path; concept filename prefix -> chapter; ticket text mentions (`T-693`, paths) -> asset; audio filename -> `AUDIO_CREDITS.txt`/`refs/rights`; garment `_Female` suffix -> female body. Resources.Load string literals in .cs link code -> asset (grep `Resources.Load`).
- **Git edges**: ticket branch/commit `T-NNN:` prefix -> changed files (cheap, high value, git log already used by churn).

## What to extract per asset type
- **.unity scene**: do NOT parse fully in browser or per request. Stream line-by-line in Go (20 MB is ~0.3 s). Extract: root GameObject count, total objects, component-type histogram (`--- !u!<classID>`), script guid histogram, PrefabInstance count, top-N most common name prefixes (strip trailing `_\d+` to get `alder`, `Z01_bracken`), RenderSettings/lighting, scene GUID. Show as clusters, not 32k nodes. Hard rule: never emit one node per GameObject in the scene; cap and group.
- **.prefab**: root name, child hierarchy (small, 8 total; parse fully), components with script names, referenced models/materials.
- **.fbx**: binary, cannot read cheaply. Use `.meta` importer (scale, rig type humanoid/generic, clip list, material remaps) and file size/mtime; optionally sidecar tool JSON. Skip mesh parsing; render a thumbnail only if one exists (don't generate).
- **.mat/.asset**: text YAML; shader, texture guids, key colours. Cheap.
- **.wav/.ogg**: duration/size from header (WAV header is trivial), category from prefix, credit line from AUDIO_CREDITS.txt, cue brief from `audio/board.json`. Waveform optional.
- **.anim/.controller**: YAML; clip length, curve count; controller states/transitions (small).
- **.png/.jpg concept**: the image itself IS the leaf; thumbnail via existing image serving; metadata from board.json prompt + area.
- **modules.json / world.json / StreamingWorld.json**: these are the real map data; chapter bounds, offsets, module count by `tag` and `class`, positions give a 2D minimap for free (x,z). That is the single best "zoom" visual for the world level.
- **.cs/asmdef**: reuse codemap; asmdef -> assembly nodes with `references` edges.

## Traps
- `Library/`, `Temp/`, `obj/`, `Logs/`, `*.csproj`, `Packages/` must be excluded (use `git ls-files`, as codemap does; Library is untracked).
- .meta pairing: a folder has `Foo.meta`; every asset has `Foo.ext.meta`; orphan metas happen. Ignore .meta as nodes; use as GUID source.
- Unity "Force Text" YAML with `--- !u!<class> &<fileID>` multi-doc, stripped docs; fileIDs are scene-local: edge target = (guid) only, sub-object = fileID (show as sub-asset only for fbx/prefab).
- Rebuild changes the scene wholesale (20 MB diffs); cache by git blob hash/mtime, never reparse unchanged.
- Ch1.unity lives in the repo but its source of truth is the ov-workspace JSON: the zoom page should show the generation edge (map.json -> modules.json -> ch1.fbx -> Ch1.unity) as a pipeline strip.

## Recommendations
1. Backend `internal/assetgraph`: one Go pass over `git ls-files` building `nodes[]` (id=guid or path, kind, parent, size, meta) and `edges[]` (kind: guid|path|asmdef|ticket) with stdlib only; scenes streamed and aggregated.
2. Hierarchy = *typed lenses over one graph*, chapter-first for world; at scene level show grouped clusters + a 2D minimap from modules.json, not objects.
3. Related panel groups edges by kind ("uses", "used by", "concept art", "tickets", "audio") with counts.
