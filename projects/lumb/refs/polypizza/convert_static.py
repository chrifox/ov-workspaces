import bpy, sys
from mathutils import Matrix, Vector
src, dst, longest = sys.argv[-3], sys.argv[-2], float(sys.argv[-1])
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=src)
meshes = [o for o in bpy.data.objects if o.type == 'MESH']
for o in list(bpy.data.objects):
    if o.type != 'MESH': bpy.data.objects.remove(o)
for m in meshes:
    m.data.transform(m.matrix_world); m.parent = None; m.matrix_basis = Matrix.Identity(4)
pts = [v.co for m in meshes for v in m.data.vertices]
lo = Vector([min(p[i] for p in pts) for i in range(3)]); hi = Vector([max(p[i] for p in pts) for i in range(3)])
print("DIMS", [round(hi[i]-lo[i], 3) for i in range(3)])
s = longest / max(hi[i] - lo[i] for i in range(3))
t = Matrix.Scale(s, 4) @ Matrix.Translation((-(lo.x+hi.x)/2, -(lo.y+hi.y)/2, -lo.z))
for m in meshes:
    m.data.transform(t)
    for p in m.data.polygons: p.use_smooth = False
    print("MATS", [(x.name, tuple(round(c, 2) for c in x.diffuse_color)) for x in m.data.materials])
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.fbx(filepath=dst, use_selection=True, object_types={'MESH'}, apply_scale_options='FBX_SCALE_ALL', axis_forward='-Z', axis_up='Y', path_mode='STRIP')
print("DONE", dst)
