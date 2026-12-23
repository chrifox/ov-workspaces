# Ch1 asset rights (D-052: owned or licensed rights to everything)

Status: own = made by us with our tools; licensed = licence text in the repo; unknown = the repo does not say, needs a human to confirm. Nothing below is guessed: where the repo is silent the licence is `unknown`.

| Asset | Where | Source | Tool | Licence | Status |
|---|---|---|---|---|---|
| Valley terrain, cliffs, roads, ruins, waystation, props | Assets/Content/Ch1/ch1.fbx, ch1.modules.json | design/maps/ch1-low-road.scene.json | unity-tools terrain_mesh (Blender 5.3), our code | own | own |
| Ch1 scene data | Assets/Content/Ch1/ch1.scene.json | our map design | hand-authored | own | own |
| Ch1 ground, mud, rock, stone, cliff, trunk, conifer, water textures and materials | Assets/Content/Ch1/Materials, Assets/Content/Ch1 textures | procedural | tools/lumb-art/texgen_ch1.py (Pillow) | own | own |
| Guide body, eyes, growth, veins | Assets/Content/Ch1/Guide (Guide.fbx, Guide.prefab, Guide_*.mat, Textures/*) | modelled for Lumb (T-407) | tools/lumb-art Blender script, texgen | own | own |
| Guide skeleton and animations | Guide rig | tools/lumb-art/guide.py builds GuideRig and its mesh from scratch in Blender, no imported rig or clips (checked 2026-12-03, T-432) | Blender | own | own |
| Shaders Ch1Sky, Ch1Silhouette, terrain shader | Assets (Rendering) | our code | hand-written | own | own |
| Dusk lighting profile | Resources/Ch1/Ch1_Dusk | our settings | Unity | own | own |
| Player model, rig, animations | Assets/Art/Player (Male, Female) | Quaternius | none recorded | CC0 1.0 per Assets/Art/Player/Quaternius_License.txt | licensed |
| Spider enemies (placeholder for the Ch1 roster) | Assets/Resources/Creatures | Quaternius | none recorded | CC0 1.0 per Assets/Resources/Creatures/Quaternius_License.txt | licensed |
| Weapons | Assets/Resources/Weapons | Quaternius | none recorded | CC0 1.0 per Assets/Resources/Weapons/Quaternius_License.txt | licensed |
| Main menu music main_menu.mp3 | Assets/Resources/Audio | "Defending the Village" by Benjamin Botkin, uppbeat.io | none | Uppbeat licence terms not recorded in the repo (Botkin_Credit.txt gives credit only) | unknown |
| Sound effects and ambience cut from Freesound clips | Assets/Game/*/Resources/Audio | Per-clip source URL, author and licence in refs/audio/proof-log.csv (CC0 or CC BY); credit lines in Assets/Game/Menus/Resources/Audio/AUDIO_CREDITS.txt, shown on the credits screen | unity-tools audio/clean_cue.py | CC0, CC BY 3.0 and CC BY 4.0, read on each Freesound page | licensed |
| Chest, Well | Assets/Scenery/Resources/Chest, Cave/Well.FBX | Chest: "Free Stylized Chest 3D Model" by solvkart, CGTrader #2528669. Well: "StoneWell" by Masius, CGTrader #352008. Product pages read 2026-12-15 | none | Royalty Free License (no AI), shown on both product pages; terms in refs/rights/terms/cgtrader.md. Embedded in the game as Incorporated Product, files not redistributed | licensed |
| Shovel (Gravedigger's spade) | Assets/Scenery/Resources/Ch1/Props/Ch1_Spade.fbx | "Shovel" by Teslov, sketchfab.com/3d-models/shovel-2301339e2f1c4418837e0b3b534ce02d, converted from glTF with Blender 2026-12-15 | Blender 5.3 | CC-BY-4.0, text beside the model, credit in CreditsText | licensed |
| Tombstone (menu grave markers, Z04 grave slabs, Z01 spade grave headstone) | Assets/Game/Regions/LowRoad/Resources/Ch1/Props/Ch1_Tombstone.fbx | "CC0 - Tombstone" by plaggy, sketchfab.com/3d-models/cc0-tombstone-3990a38c91c5435f84bd2f8c05dfb189, converted from glTF with Blender 2026-12-18 (refs/ch1/tombstone_convert.py), textures downscaled from 4096 to 1024 (refs/ch1/tombstone_textures.py), source in refs/ch1/models/cc0_tombstone | Blender 5.3, Pillow | CC-BY-4.0 per the license.txt (the title says CC0), text beside the model, credit in CreditsText | licensed |
| menu_click, menu_back, menu_confirm, parry, sword_swing, heartbeat, spider_hurt, spider_death (mp3), spider_chitter (ogg) | Assets/Resources/Audio | not recorded | not recorded | not recorded | unknown |
| arrow_release.wav | Assets/Game/Player/Resources/Audio | not recorded (listed as deleted in AUDIO_CREDITS.txt 2026-12-06, back in the repo since T-640) | not recorded | not recorded | unknown |
| Lumb logo and glyph | Assets/Art/Branding, Assets/Resources/Branding | not recorded | not recorded | not recorded | unknown |
| Concept art | projects/lumb/concept_art | not shipped in the build | not recorded | not recorded | unknown (not in the build) |

## Unknown, needs a human

1. Audio: arrow_impact.wav was removed 2026-12-16 (T-848) for the same reason and no replacement is imported yet; the remaining unknown rows are the pre-2026-12-06 clips, which were deleted and replaced from Freesound (see AUDIO_CREDITS.txt). Menu click, back and confirm are CC0 Freesound as of 2026-12-08.
2. Main menu music: confirm the Uppbeat licence covers a commercial release.
3. Guide rig and animations: resolved as own (T-432, 2026-12-03).
4. Logo and glyph: confirm origin.
5. Any AI-generated item: none is recorded, none is known to be present.

Note: the tools/lumb-art scripts named here are deleted; they are in the workspace git history.
