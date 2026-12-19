import bpy, sys
from collections import Counter

args = sys.argv[sys.argv.index("--") + 1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=args[0])
arm = [o for o in bpy.data.objects if o.type == "ARMATURE"][0]
mesh = [o for o in bpy.data.objects if o.type == "MESH" and o.data.vertices][0]
names = {g.index: g.name for g in mesh.vertex_groups}
for side in ("Left", "Right"):
    for f in ("Thumb", "Index", "Middle", "Ring", "Pinky"):
        b = arm.data.bones.get("mixamorig:%sHand%s3" % (side, f))
        if not b:
            continue
        tail = arm.matrix_world @ b.tail_local
        dom = Counter()
        for v in mesh.data.vertices:
            p = mesh.matrix_world @ v.co
            if (p - tail).length < 0.012:
                g = max(v.groups, key=lambda g: g.weight) if v.groups else None
                dom[names[g.group].replace("mixamorig:", "") if g else "none"] += 1
        print("TIP", side, f, dict(dom))
