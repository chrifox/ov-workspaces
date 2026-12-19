import bpy, sys

for path in sys.argv[sys.argv.index("--") + 1:]:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=path)
    mesh = [o for o in bpy.data.objects if o.type == "MESH"][0]
    arm = [o for o in bpy.data.objects if o.type == "ARMATURE"][0]
    print("MATS", path.rsplit("/", 2)[-2], [s.material.name if s.material else None for s in mesh.material_slots], len(arm.data.bones), round(arm.scale[0], 4), tuple(round(x, 3) for x in mesh.dimensions))
