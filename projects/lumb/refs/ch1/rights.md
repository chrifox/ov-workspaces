# Ch1 asset rights (D-052: owned or licensed rights to everything)

Status: own = made by us with our tools; licensed = licence text in the repo; unknown = the repo does not say, needs a human to confirm. Nothing below is guessed: where the repo is silent the licence is `unknown`.

| Asset | Where | Source | Tool | Licence | Status |
|---|---|---|---|---|---|
| Valley terrain, cliffs, roads, ruins, waystation, props | Assets/Resources/Ch1/ch1.fbx, ch1.modules.json | design/maps/ch1-low-road.scene.json | unity-tools terrain_mesh (Blender 5.3), our code | own | own |
| Ch1 scene data | Assets/Resources/Ch1/ch1.scene.json | our map design | hand-authored | own | own |
| Ch1 ground, mud, rock, stone, cliff, trunk, conifer, water textures and materials | Assets/Resources/Ch1/Materials, Assets/Resources/Ch1 textures | procedural | tools/lumb-art/texgen_ch1.py (Pillow) | own | own |
| Guide body, eyes, growth, veins | Assets/Resources/Ch1/Guide (Guide.fbx, Guide.prefab, Guide_*.mat, Textures/*) | modelled for Lumb (T-407) | tools/lumb-art Blender script, texgen | own | own |
| Guide skeleton and animations | Guide rig | tools/lumb-art/guide.py builds GuideRig and its mesh from scratch in Blender, no imported rig or clips (checked 2026-12-03, T-432) | Blender | own | own |
| Shaders Ch1Sky, Ch1Silhouette, terrain shader | Assets (Rendering) | our code | hand-written | own | own |
| Dusk lighting profile | Resources/Ch1/Ch1_Dusk | our settings | Unity | own | own |
| Player model, rig, animations | Assets/Art/Player (Male, Female) | Quaternius | none recorded | CC0 1.0 per Assets/Art/Player/Quaternius_License.txt | licensed |
| Spider enemies (placeholder for the Ch1 roster) | Assets/Resources/Creatures | Quaternius | none recorded | CC0 1.0 per Assets/Resources/Creatures/Quaternius_License.txt | licensed |
| Weapons | Assets/Resources/Weapons | Quaternius | none recorded | CC0 1.0 per Assets/Resources/Weapons/Quaternius_License.txt | licensed |
| Main menu music main_menu.mp3 | Assets/Resources/Audio | "Defending the Village" by Benjamin Botkin, uppbeat.io | none | Uppbeat licence terms not recorded in the repo (Botkin_Credit.txt gives credit only) | unknown |
| Footsteps (dirt 1-5, stone 1-6), jump_start, jump_land, water_splash, submerged, take_item, restore, arrow_impact, arrow_release, bell_toll, boss_enter, ambience_loop (wav) | Assets/Resources/Audio | not recorded | not recorded | not recorded | unknown |
| menu_click, menu_back, menu_confirm, parry, sword_swing, heartbeat, spider_hurt, spider_death (mp3), spider_chitter (ogg) | Assets/Resources/Audio | not recorded | not recorded | not recorded | unknown |
| Lumb logo and glyph | Assets/Art/Branding, Assets/Resources/Branding | not recorded | not recorded | not recorded | unknown |
| Concept art | projects/lumb/concept_art | not shipped in the build | not recorded | not recorded | unknown (not in the build) |

## Unknown, needs a human

1. Every audio file except the menu music credit: find the source and licence.
2. Main menu music: confirm the Uppbeat licence covers a commercial release.
3. Guide rig and animations: resolved as own (T-432, 2026-12-03).
4. Logo and glyph: confirm origin.
5. Any AI-generated item: none is recorded, none is known to be present.
