import bpy

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=r"B:/Users/confo/ov-workspace/.cache/worktrees/lumb/T-915/Assets/Game/Player/Resources/Weapons/Ch1_Spade.fbx")
for o in bpy.data.objects:
    if o.type == "MESH":
        vs = [o.matrix_world @ v.co for v in o.data.vertices]
        lo = [round(min(v[i] for v in vs), 3) for i in range(3)]
        hi = [round(max(v[i] for v in vs), 3) for i in range(3)]
        print("OBJ", o.name, lo, hi, tuple(o.rotation_euler), tuple(o.scale))
