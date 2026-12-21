# Base head source

- File: `human_base_meshes_bundle.blend` and `blender_assets.cats.txt` from `human-base-meshes-bundle-v1.4.1.zip`, downloaded by the author from blender.org (Blender Demo Files, Asset Bundles) on 2026-12-21.
- Creator: Blender Studio and the Blender community. Licence: CC0 (public domain dedication); no credit required. Requires Blender 4.2 or newer; the project uses 5.3.
- Source page: https://www.blender.org/download/demo/asset-bundles/human-base-meshes/ ; documentation: https://wiki.blender.org/features/asset_system/asset_bundles/human_base_meshes/
- Asset Browser bundle, not an FBX: load with `bpy.data.libraries.load()`. Heads in it: realistic_head_anim (quad loops around the eyes and mouth, the one to use), realistic_head_sculpt, stylized_head, primitive heads, planar head. Also realistic_eye, realistic_jaw, realistic_skull.
- The models are closed volumes built for sculpting: delete the inner eyeball cap polygons so separate eye meshes sit inside the sockets without z-fighting.
- Used by: unity-tools T-014 head rig builder and Lumb T-040.
