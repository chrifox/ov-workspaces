import bpy, sys, bmesh
from mathutils import Matrix, Vector
src, dst_fbx, dst_img, target, longest = sys.argv[-5], sys.argv[-4], sys.argv[-3], int(sys.argv[-2]), float(sys.argv[-1])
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
bpy.ops.object.join()
high = bpy.context.active_object
high.name = "high"
pts = [v.co for v in high.data.vertices]
lo = Vector([min(p[i] for p in pts) for i in range(3)]); hi = Vector([max(p[i] for p in pts) for i in range(3)])
k = longest / max(hi - lo)
high.data.transform(Matrix.Scale(k, 4))
high.data.transform(Matrix.Translation((-(lo.x + hi.x) / 2 * k, -(lo.y + hi.y) / 2 * k, -lo.z * k)))
attr = high.data.color_attributes[0].name
print("COLATTR", attr, len(high.data.vertices), len(high.data.polygons))
hm = bpy.data.materials.new("hm"); hm.use_nodes = True
nt = hm.node_tree; bsdf = nt.nodes["Principled BSDF"]
ca = nt.nodes.new("ShaderNodeVertexColor"); ca.layer_name = attr
nt.links.new(ca.outputs["Color"], bsdf.inputs["Base Color"])
high.data.materials.clear(); high.data.materials.append(hm)
low = high.copy(); low.data = high.data.copy(); low.name = "Rosehip"
bpy.context.collection.objects.link(low)
bpy.ops.object.select_all(action='DESELECT'); low.select_set(True); bpy.context.view_layer.objects.active = low
bm = bmesh.new(); bm.from_mesh(low.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bm.to_mesh(low.data); bm.free()
for _ in range(8):
    now = len(low.data.polygons)
    if now <= target * 1.05: break
    mod = low.modifiers.new("d", 'DECIMATE'); mod.ratio = max(0.05, target / now * 0.9)
    bpy.ops.object.modifier_apply(modifier="d")
print("LOWTRIS", len(low.data.polygons))
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.uv.smart_project(angle_limit=1.1, island_margin=0.015); bpy.ops.object.mode_set(mode='OBJECT')
lm = bpy.data.materials.new("Rosehip"); lm.use_nodes = True
img = bpy.data.images.new("bake", 1024, 1024)
tn = lm.node_tree.nodes.new("ShaderNodeTexImage"); tn.image = img
lm.node_tree.nodes.active = tn
low.data.materials.clear(); low.data.materials.append(lm)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = 1
b = sc.render.bake
b.use_selected_to_active = True; b.cage_extrusion = 0.01; b.max_ray_distance = 0.03; b.margin = 6
b.use_pass_direct = False; b.use_pass_indirect = False; b.use_pass_color = True
bpy.ops.object.select_all(action='DESELECT'); high.select_set(True); low.select_set(True); bpy.context.view_layer.objects.active = low
bpy.ops.object.bake(type='DIFFUSE')
s = sc.render.image_settings; s.file_format = 'JPEG'; s.quality = 92; s.color_mode = 'RGB'
img.save_render(dst_img)
bpy.data.objects.remove(high)
bpy.ops.object.select_all(action='DESELECT'); low.select_set(True)
for p in low.data.polygons: p.use_smooth = True
print("RESULT", len(low.data.polygons))
bpy.ops.export_scene.fbx(filepath=dst_fbx, use_selection=True, object_types={'MESH'}, apply_scale_options='FBX_SCALE_ALL', axis_forward='-Z', axis_up='Y', path_mode='STRIP')
