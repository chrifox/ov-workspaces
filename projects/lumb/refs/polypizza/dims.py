import bpy, sys
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=sys.argv[-1])
for o in bpy.data.objects:
    if o.type == 'MESH':
        c = [o.matrix_world @ Vector(v) for v in o.bound_box]
        print("DIMS", o.name, [round(max(p[i] for p in c) - min(p[i] for p in c), 3) for i in range(3)], "minz", round(min(p.z for p in c), 3))
