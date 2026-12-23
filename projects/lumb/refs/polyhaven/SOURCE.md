# Poly Haven models (2026-12-07)

All Poly Haven assets are CC0 1.0 (https://polyhaven.com/license). No credit needed. glTF 1k texture sets downloaded from the Poly Haven API into `<id>/`. Not converted or copied into lumb yet.

| Id | Page | Author(s) | Tris | Real size (m, approx) | Use |
|---|---|---|---|---|---|
| nettle_plant | https://polyhaven.com/a/nettle_plant | Rob Tuytel, Rico Cilliers | 46k | 1.1 x 0.1 x 0.2 | nettle herb pickup (Z03 ruins) |
| stone_fire_pit | https://polyhaven.com/a/stone_fire_pit | Sebastian Platen | 3.9k | 1.4 x 1.4 x 0.4 | cold campfire at abandoned camps |
| rock_07 | https://polyhaven.com/a/rock_07 | Jenelle van Heerden | 28k | small | boss arena cover and dressing |
| boulder_01 | https://polyhaven.com/a/boulder_01 | Rico Cilliers | 124k | 1.3 x 1.8 x 1.0 | boss arena pillar candidate (decimate first) |
| tree_stump_01 | https://polyhaven.com/a/tree_stump_01 | Rob Tuytel | 41k | 1.4 x 1.6 x 0.6 | dressing, camp seat |
| fern_02 | https://polyhaven.com/a/fern_02 | Rob Tuytel, Rico Cilliers | 6k | 2.0 x 1.7 x 0.4 | forest floor dressing |

Poly Haven has no cart, medieval torch, banner, tent, pack or period boots.

## CC0 props (2026-12-08, T-678)

stone_fire_pit, tree_stump_01 and fern_02 converted by tools/lumb-art/ch1_props_cc0.py into Assets/Resources/Ch1/Props (Ch1_FirePit, Ch1_Stump, Ch1_Fern). All CC0 1.0, no credit required.

## Nettle in lumb (2026-12-07)

`refs/polypizza/convert_nettle.py` joins the 6 scanned plants into one clump (scaled 3.5x, about 0.8 m wide and 0.76 m tall, 31k tris) as `Ch1_Nettle.fbx`, with albedo and normal in `Assets/Resources/Ch1/Props/Textures`. `Ch1HerbPatch.BuildAll` uses it for every herb patch (Z02 and Z03); there is no other herb model yet. Roughness map not used.

## Rocks in lumb (2026-12-07)

`refs/polypizza/convert_rock.py` welds, decimates and exports: `Ch1_Boulder.fbx` (boulder_01, 66k -> 13.5k tris, about 1.3 x 1.8 x 1.0 m) and `Ch1_RockScan.fbx` (rock_07, 14.8k -> 8k tris, small, 0.17 x 0.32 x 0.14 m). Textures in `Assets/Resources/Ch1/Props/Textures` (albedo, normal). Spawn with `Ch1PropModels.SpawnTextured(Ch1PropModels.Boulder, ...)`. Not placed in the scene yet (T-679).

## Added 2026-12-07 (downloaded, not converted)
| shrub_01 | https://polyhaven.com/a/shrub_01 | Rico Cilliers | bilberry stand-in (dark flowers) |
| grass_medium_01 | https://polyhaven.com/a/grass_medium_01 | Rob Tuytel, Rico Cilliers | ground scatter |
| grass_medium_02 | https://polyhaven.com/a/grass_medium_02 | Rico Cilliers | ground scatter |
| moss_01 | https://polyhaven.com/a/moss_01 | Rob Tuytel | moss on trees, rocks, old props |
All CC0.

shrub_01 is six tall thin plants (pale flower clusters, Crofton weed look) laid in a row, 2.6 m wide. Not bilberry. Converted once to polypizza/out/Ch1_Bilberry.fbx (15.6k tris), not installed. Better fit: meadowsweet (tall, creamy flower heads) once split into single plants.

Note: the tools/lumb-art scripts named here are deleted; they are in the workspace git history.
