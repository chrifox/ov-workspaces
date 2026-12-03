import math
import sys

import bpy
from mathutils import Matrix


def main():
    src, dst, deg = sys.argv[sys.argv.index("--") + 1:][:3]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=src)
    arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
    meshes = [o for o in bpy.data.objects if o.type == "MESH"]
    rot = Matrix.Rotation(math.radians(float(deg)), 4, "Z")
    for o in meshes:
        o.data.transform(o.matrix_world.inverted() @ rot @ o.matrix_world)
    for a in bpy.data.actions:
        a.name = a.name.split("|")[-1]
        a.use_fake_user = True
    arm.animation_data_create().action = None
    bpy.ops.object.select_all(action="DESELECT")
    for o in [arm] + meshes:
        o.select_set(True)
    bpy.ops.export_scene.fbx(
        filepath=dst, use_selection=True, object_types={"MESH", "ARMATURE"}, add_leaf_bones=False,
        bake_anim=True, bake_anim_use_all_actions=True, bake_anim_use_nla_strips=False,
        bake_anim_simplify_factor=0.0, mesh_smooth_type="FACE", path_mode="STRIP", embed_textures=False,
    )
    print("OK", [a.name for a in bpy.data.actions])


main()
