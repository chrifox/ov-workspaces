import bpy, math, sys
from mathutils import Matrix, Vector
dst = sys.argv[-1]
SCALE = 3.5
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath="B:/Users/confo/ov-workspace/projects/lumb/refs/polyhaven/nettle_plant/nettle_plant.gltf")
for o in list(bpy.data.objects):
    if o.type != 'MESH': bpy.data.objects.remove(o)
meshes = sorted([o for o in bpy.data.objects if o.type == 'MESH'], key=lambda o: o.name)
ring = 0.09 * SCALE
for i, m in enumerate(meshes):
    m.data.transform(m.matrix_world); m.parent = None; m.matrix_basis = Matrix.Identity(4)
    pts = [v.co for v in m.data.vertices]
    cx = (min(p.x for p in pts) + max(p.x for p in pts)) / 2; cy = (min(p.y for p in pts) + max(p.y for p in pts)) / 2
    a = i / len(meshes) * math.tau
    place = Matrix.Translation((math.cos(a) * ring, math.sin(a) * ring, 0)) @ Matrix.Rotation(a * 2.3, 4, 'Z') @ Matrix.Scale(SCALE, 4) @ Matrix.Translation((-cx, -cy, 0))
    m.data.transform(place)
bpy.ops.object.select_all(action='DESELECT')
for m in meshes: m.select_set(True)
bpy.context.view_layer.objects.active = meshes[0]
bpy.ops.object.join()
o = bpy.context.active_object; o.name = "Ch1_Nettle_Patch"
for _ in range(6):
    now = len(o.data.polygons)
    if now <= 14000: break
    md = o.modifiers.new("d", 'DECIMATE'); md.ratio = max(0.1, 13000 / now)
    bpy.ops.object.modifier_apply(modifier="d")
pts = [v.co for v in o.data.vertices]
print("DIMS", [round(max(p[i] for p in pts) - min(p[i] for p in pts), 2) for i in range(3)], "tris", len(o.data.polygons), "mats", [m.name for m in o.data.materials])
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.fbx(filepath=dst, use_selection=True, object_types={'MESH'}, apply_scale_options='FBX_SCALE_ALL', axis_forward='-Z', axis_up='Y', path_mode='STRIP')
