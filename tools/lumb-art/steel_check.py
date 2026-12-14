import sys, bpy
pairs = sys.argv[sys.argv.index("--") + 1:]
def dims(path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=path)
    from mathutils import Vector
    pts = [ob.matrix_world @ Vector(c) for ob in bpy.data.objects if ob.type == "MESH" for c in ob.bound_box]
    lo = [min(p[i] for p in pts) for i in range(3)]; hi = [max(p[i] for p in pts) for i in range(3)]
    return [round(hi[i] - lo[i], 3) for i in range(3)], [round(lo[i], 3) for i in range(3)], sorted(m.name for m in bpy.data.materials)
for i in range(0, len(pairs), 2):
    print("ORIG", pairs[i], dims(pairs[i]))
    print("NEW ", pairs[i + 1], dims(pairs[i + 1]))
