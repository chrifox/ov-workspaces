import bpy, sys
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=sys.argv[-1])
for o in bpy.data.objects:
    if o.type=='MESH':
        ws=[o.matrix_world@Vector(c) for c in o.bound_box]
        print("BB",o.name,[round(min(w[i] for w in ws),2) for i in range(3)],[round(max(w[i] for w in ws),2) for i in range(3)],"parent",o.parent.name if o.parent else None)
    else: print("OBJ",o.name,o.type,tuple(o.scale),tuple(o.rotation_euler))
