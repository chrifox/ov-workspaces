import bpy, bmesh, math, sys
from mathutils import Matrix, Vector

R = "B:/Users/confo/ov-workspace/projects/lumb/refs/"
OUT = sys.argv[-1]
JOBS = [
    ("Ch1_TorchWall", R + "polypizza/torch_wall/torch_wall.glb", 0, "split"),
    ("Ch1_FirePit", R + "polyhaven/stone_fire_pit/stone_fire_pit.gltf", 0, ""),
    ("Ch1_Stump", R + "polyhaven/tree_stump_01/tree_stump_01.gltf", 12000, ""),
    ("Ch1_Fern", R + "polyhaven/fern_02/fern_02.gltf", 0, "ring"),
]


def tris(o):
    return sum(len(p.vertices) - 2 for p in o.data.polygons)


def load(src):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=src)
    for o in list(bpy.data.objects):
        if o.type != 'MESH':
            bpy.data.objects.remove(o)
    ms = [o for o in bpy.data.objects if o.type == 'MESH']
    for m in ms:
        m.data.transform(m.matrix_world)
        m.parent = None
        m.matrix_basis = Matrix.Identity(4)
    return ms


def join(ms):
    bpy.ops.object.select_all(action='DESELECT')
    for m in ms:
        m.select_set(True)
    bpy.context.view_layer.objects.active = ms[0]
    if len(ms) > 1:
        bpy.ops.object.join()
    return bpy.context.active_object


def weld(o):
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bm.to_mesh(o.data)
    bm.free()


def decimate(o, target):
    for _ in range(6):
        now = tris(o)
        if now <= target * 1.05:
            break
        mod = o.modifiers.new("d", 'DECIMATE')
        mod.ratio = max(0.1, target / now * 0.9)
        bpy.ops.object.modifier_apply(modifier="d")


def floor_origin(objs):
    pts = [v.co for o in objs for v in o.data.vertices]
    lo = Vector([min(p[i] for p in pts) for i in range(3)])
    hi = Vector([max(p[i] for p in pts) for i in range(3)])
    for o in objs:
        o.data.transform(Matrix.Translation((-(lo.x + hi.x) / 2, -(lo.y + hi.y) / 2, -lo.z)))
    return [round(hi[i] - lo[i], 3) for i in range(3)]


def export(path):
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.export_scene.fbx(filepath=path, use_selection=True, object_types={'MESH'}, apply_scale_options='FBX_SCALE_ALL', axis_forward='-Z', axis_up='Y', path_mode='STRIP')


for name, src, target, mode in JOBS:
    ms = load(src)
    if mode == "ring":
        ring = 0.22
        ms.sort(key=lambda o: o.name)
        for i, m in enumerate(ms):
            pts = [v.co for v in m.data.vertices]
            cx = (min(p.x for p in pts) + max(p.x for p in pts)) / 2
            cy = (min(p.y for p in pts) + max(p.y for p in pts)) / 2
            a = i / len(ms) * math.tau
            m.data.transform(Matrix.Translation((math.cos(a) * ring, math.sin(a) * ring, 0)) @ Matrix.Rotation(a * 2.3, 4, 'Z') @ Matrix.Translation((-cx, -cy, 0)))
    o = join(ms)
    weld(o)
    if target:
        decimate(o, target)
    for p in o.data.polygons:
        p.use_smooth = True
    if mode == "split":
        fire_idx = [i for i, m in enumerate(o.data.materials) if m.name == "Fire"][0]
        bpy.ops.object.mode_set(mode='EDIT')
        bpy.ops.mesh.select_all(action='DESELECT')
        o.active_material_index = fire_idx
        bpy.ops.object.material_slot_select()
        bpy.ops.mesh.separate(type='SELECTED')
        bpy.ops.object.mode_set(mode='OBJECT')
        parts = [x for x in bpy.data.objects if x.type == 'MESH']
        for x in parts:
            x.name = "FlameMesh" if any(m and m.name == "Fire" for m in x.data.materials) and len(set(p.material_index for p in x.data.polygons)) == 1 and x.data.materials[x.data.polygons[0].material_index].name == "Fire" else "Body"
        dims = floor_origin(parts)
        print("RESULT", name, [(x.name, tris(x)) for x in parts], dims)
    else:
        dims = floor_origin([o])
        o.name = name
        print("RESULT", name, tris(o), dims, "uv", len(o.data.uv_layers))
    export(OUT + "/" + name + ".fbx")
