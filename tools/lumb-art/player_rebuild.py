import sys

import bpy

src, dst = sys.argv[sys.argv.index("--") + 1:][:2]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=src)
arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
meshes = [o for o in bpy.data.objects if o.type == "MESH"]
bpy.ops.object.select_all(action="DESELECT")
for o in [arm] + meshes:
    o.select_set(True)
bpy.ops.export_scene.fbx(
    filepath=dst, use_selection=True, object_types={"MESH", "ARMATURE"}, add_leaf_bones=False,
    bake_anim=False, mesh_smooth_type="FACE", path_mode="STRIP", embed_textures=False,
)
print("OK", len(arm.data.bones), len(meshes))
