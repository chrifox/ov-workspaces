import sys

import bpy
from mathutils import Vector

for path in sys.argv[sys.argv.index("--") + 1:]:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=path)
    print("FILE", path)
    arm = [o for o in bpy.data.objects if o.type == "ARMATURE"]
    print(" arm", [(a.name, tuple(round(x, 3) for x in a.scale), tuple(round(x, 3) for x in a.rotation_euler)) for a in arm])
    if arm:
        bones = [b.name for b in arm[0].data.bones]
        print(" bones", len(bones), bones[:4], bones[-2:])
    for o in bpy.data.objects:
        if o.type == "MESH":
            pts = [o.matrix_world @ v.co for v in o.data.vertices]
            lo = Vector((min(p[i] for p in pts) for i in range(3)))
            hi = Vector((max(p[i] for p in pts) for i in range(3)))
            print(" mesh", o.name, len(o.data.vertices), len(o.data.polygons), [m.name for m in o.data.materials if m], [round(x, 3) for x in lo], [round(x, 3) for x in hi], "vg", len(o.vertex_groups), "uv", len(o.data.uv_layers))
    print(" actions", [a.name for a in bpy.data.actions])
