import bpy, sys
from mathutils import Matrix, Vector
src, dst, target, longest = sys.argv[-4], sys.argv[-3], int(sys.argv[-2]), float(sys.argv[-1])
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
o = bpy.context.active_object
tris = sum(len(p.vertices) - 2 for p in o.data.polygons)
import bmesh
bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bm.to_mesh(o.data); bm.free()
for _ in range(6):
    now = sum(len(p.vertices) - 2 for p in o.data.polygons)
    if now <= target * 1.05: break
    mod = o.modifiers.new("d", 'DECIMATE'); mod.ratio = max(0.1, target / now * 0.9)
    bpy.ops.object.modifier_apply(modifier="d")
pts = [v.co for v in o.data.vertices]
lo0 = Vector([min(p[i] for p in pts) for i in range(3)]); hi0 = Vector([max(p[i] for p in pts) for i in range(3)])
o.data.transform(Matrix.Scale(longest / max(hi0 - lo0), 4))
pts = [v.co for v in o.data.vertices]
lo = Vector([min(p[i] for p in pts) for i in range(3)]); hi = Vector([max(p[i] for p in pts) for i in range(3)])
o.data.transform(Matrix.Translation((-(lo.x + hi.x) / 2, -(lo.y + hi.y) / 2, -lo.z)))
for p in o.data.polygons: p.use_smooth = True
print("RESULT", tris, "->", sum(len(p.vertices) - 2 for p in o.data.polygons), "dims", [round(hi[i] - lo[i], 2) for i in range(3)], "uv", len(o.data.uv_layers), "mats", [m.name for m in o.data.materials])
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.fbx(filepath=dst, use_selection=True, object_types={'MESH'}, apply_scale_options='FBX_SCALE_ALL', axis_forward='-Z', axis_up='Y', path_mode='STRIP')
