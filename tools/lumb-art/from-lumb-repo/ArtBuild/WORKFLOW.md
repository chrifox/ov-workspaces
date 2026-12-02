# Art build workflow

## One command

From the repo root, with the Unity editor GUI closed on the project:

    powershell -File Tools/ArtBuild/build_asset.ps1 area1

Optional: `-Repo <path>`, `-Unity <Unity.exe>`. The script fails before any step if the editor has the project open (locked `Temp/UnityLockfile` or a non-batch Unity.exe on the repo).

Steps, in order, each checked for exit code and expected output; the first failure skips the rest, a PASS/FAIL/SKIP table is printed and the exit code is nonzero:

1. `unity-tools run <buildConfig>` (the asset's `scene_build.json`), expects `<buildDir>/<outputFbx>`.
2. Texture generation (`textureScript <textureDir> <textureSize>`), expects PNGs.
3. Copy the FBX and PNGs into `resourcesDir` (and `Textures/`).
4. Material builder via `-executeMethod` (Unity log scanned for compile errors).
5. Shot tool via `-executeMethod` (no `-nographics`) into `<buildDir>/shots/<timestamp>`; each PNG path is listed.
6. EditMode tests for `testFilter`, result XML must show `failed=0`.

## Asset manifest

`Tools/ArtBuild/<name>/asset.json`, selected by the first argument. Keys: `buildConfig` (the asset's scene_build.json), `buildDir`, `outputFbx`, `textureScript`, `textureSize`, `textureDir` (`{buildDir}` is expanded), `resourcesDir` (repo relative), `materialBuilder`, `shotMethod`, `testFilter`. To add an asset, create `<name>/asset.json` and add its FBX name to `ModelConventions.ListedNames` (or name it `*_Cave`).

## Importer config

`Lumb.Rendering.Editor.ModelConventions` applies to `.fbx` files directly under `Assets/Resources/<Asset>/` whose name ends `_Cave` or is in `ListedNames`: no colliders, no material import, no secondary UVs, non-readable mesh. Every other model is untouched.

## SPEC-013 corrections

- The Area 1 namespace is `Lumb.Regions.ShadeAquifer.Area1` (not `Hollow`), including the `-executeMethod` and `-testFilter` values.
- Steps 1 to 5 of "How to run" are now `build_asset.ps1 area1`; model import rules are opt-in via `ModelConventions`, like texture rules.
