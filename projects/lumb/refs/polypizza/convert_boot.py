import bpy, sys
from mathutils import Matrix, Vector
src, dst, longest = sys.argv[-3], sys.argv[-2], float(sys.argv[-1])
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=src)
for o in list(bpy.data.objects):
    if o.type != 'MESH': bpy.data.objects.remove(o)
ms = [o for o in bpy.data.objects if o.type == 'MESH']
for m in ms:
    m.data.transform(m.matrix_world); m.parent = None; m.matrix_basis = Matrix.Identity(4)
bpy.ops.object.select_all(action='DESELECT')
for m in ms: m.select_set(True)
bpy.context.view_layer.objects.active = ms[0]
if len(ms) > 1: bpy.ops.object.join()
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.separate(type='LOOSE'); bpy.ops.object.mode_set(mode='OBJECT')
parts = [o for o in bpy.data.objects if o.type == 'MESH']
print("PARTS", [(o.name, len(o.data.polygons), round(sum(v.co.x for v in o.data.vertices) / len(o.data.vertices), 3)) for o in parts])
left = [o for o in parts if sum(v.co.x for v in o.data.vertices) / len(o.data.vertices) < 0]
for o in parts:
    if o not in left: bpy.data.objects.remove(o)
bpy.ops.object.select_all(action='DESELECT')
for m in left: m.select_set(True)
bpy.context.view_layer.objects.active = left[0]
bpy.ops.object.join()
o = left[0]
pts = [v.co for v in o.data.vertices]
lo = Vector([min(p[i] for p in pts) for i in range(3)]); hi = Vector([max(p[i] for p in pts) for i in range(3)])
k = longest / max(hi - lo)
o.data.transform(Matrix.Scale(k, 4))
pts = [v.co for v in o.data.vertices]
lo = Vector([min(p[i] for p in pts) for i in range(3)]); hi = Vector([max(p[i] for p in pts) for i in range(3)])
o.data.transform(Matrix.Translation((-(lo.x + hi.x) / 2, -(lo.y + hi.y) / 2, -lo.z)))
print("RESULT tris", sum(len(p.vertices) - 2 for p in o.data.polygons), "dims", [round(hi[i] - lo[i], 3) for i in range(3)], "mats", [m.name for m in o.data.materials])
bpy.ops.object.select_all(action='DESELECT'); o.select_set(True)
bpy.ops.export_scene.fbx(filepath=dst, use_selection=True, object_types={'MESH'}, apply_scale_options='FBX_SCALE_ALL', axis_forward='-Z', axis_up='Y', path_mode='COPY', embed_textures=False)
