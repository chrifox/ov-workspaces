"""Push garment vertices that sit inside the body back out, editing only the FBX vertex array (skeleton, weights, colours, UVs untouched).
Vertices are judged as the game shows them: garment bind pose, body rest bones.
Usage: blender -b --python push_garment_out.py -- <body.fbx> <garment.fbx> [--write]"""
import sys, os, bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

args = sys.argv[sys.argv.index("--") + 1:]
body_path, garment_path, write = os.path.abspath(args[0]), os.path.abspath(args[1]), "--write" in args
CLEARANCE = 0.004
TRIGGER = -0.004
ROUNDS = 3

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=body_path)
body = next(o for o in bpy.data.objects if o.type == "MESH" and "_Mesh" in o.name)
body_arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
rest = {b.name: body_arm.matrix_world @ b.matrix_local for b in body_arm.data.bones}
tree = BVHTree.FromPolygons([body.matrix_world @ v.co for v in body.data.vertices], [list(p.vertices) for p in body.data.polygons])

before = set(bpy.data.objects)
bpy.ops.import_scene.fbx(filepath=garment_path)
new = [o for o in bpy.data.objects if o not in before]
arm = next(o for o in new if o.type == "ARMATURE")
own = {b.name: arm.matrix_world @ b.matrix_local for b in arm.data.bones}


def rebound(bone):
    b = arm.data.bones[bone]
    anchor = b
    while anchor is not None and anchor.name not in rest:
        anchor = anchor.parent
    return rest[anchor.name] @ own[anchor.name].inverted() if anchor else None


def blend(o, v):
    total, m = 0.0, None
    for g in v.groups:
        name = o.vertex_groups[g.group].name
        if name not in own or g.weight <= 0:
            continue
        part = rebound(name) * g.weight
        m = part if m is None else m + part
        total += g.weight
    return m * (1.0 / total)


def signed(p):
    hit, normal, _, distance = tree.find_nearest(p)
    return hit, normal, -distance if (p - hit).dot(normal) < 0 else distance


def render(garment, points, path):
    mesh = bpy.data.meshes.new("worn")
    mesh.from_pydata([p[:] for p in points], [], [list(p.vertices) for p in garment.data.polygons])
    shown = bpy.data.objects.new("worn", mesh)
    scene = bpy.context.scene
    scene.collection.objects.link(shown)
    shown.color, body.color = (0.55, 0.12, 0.1, 1), (0.6, 0.6, 0.6, 1)
    hidden = [o for o in bpy.data.objects if o.type == "MESH" and o not in (shown, body)]
    for o in hidden:
        o.hide_render = True
    scene.render.engine = "BLENDER_WORKBENCH"
    scene.display.shading.light, scene.display.shading.color_type = "STUDIO", "OBJECT"
    scene.render.resolution_x, scene.render.resolution_y = 700, 700
    zs = [p.z for p in points]
    camera = bpy.data.objects.new("c", bpy.data.cameras.new("c"))
    scene.collection.objects.link(camera)
    scene.camera = camera
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = (max(zs) - min(zs)) * 1.5
    for view, location, turn in (("front", (0, -4, 0), 0.0), ("back", (0, 4, 0), 3.14159)):
        camera.location = Vector((0, 0, (max(zs) + min(zs)) / 2)) + Vector(location)
        camera.rotation_euler = (1.5708, 0, turn)
        scene.render.filepath = f"{path}_{view}.png"
        bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(shown)
    bpy.data.objects.remove(camera)


fixes = {}
for o in [o for o in new if o.type == "MESH"]:
    mats = [blend(o, v) for v in o.data.vertices]
    worn = [m @ (o.matrix_world @ v.co) for m, v in zip(mats, o.data.vertices)]
    deep = sum(1 for p in worn if signed(p)[2] < -0.01) / len(worn)
    offset = [Vector() for _ in worn]
    for _ in range(ROUNDS):
        for i, p in enumerate(worn):
            hit, normal, d = signed(p + offset[i])
            if d < TRIGGER:
                offset[i] += hit + normal * CLEARANCE - (p + offset[i])
        near = [[] for _ in worn]
        for e in o.data.edges:
            a, b = e.vertices
            near[a].append(b)
            near[b].append(a)
        offset = [max(offset[i], (offset[i] + sum((offset[j] for j in n), Vector()) / len(n)) / 2 if n else offset[i], key=lambda x: x.length)
                  for i, n in enumerate(near)]
    after = sum(1 for p, f in zip(worn, offset) if signed(p + f)[2] < -0.01) / len(worn)
    print(f"PUSH {os.path.basename(garment_path)} {o.name} deep {deep:.1%} -> {after:.1%} max move {max(f.length for f in offset) * 100:.1f} cm")
    local = []
    for m, f in zip(mats, offset):
        local.append(np.array((m @ o.matrix_world).to_3x3().inverted() @ f))
    if "--render" in args:
        for tag, points in (("before", worn), ("after", [p + f for p, f in zip(worn, offset)])):
            render(o, points, args[args.index("--render") + 1] + "_" + tag)
    fixes[o.data.name] = (np.array([v.co[:] for v in o.data.vertices]), np.array(local))

if write:
    from io_scene_fbx import parse_fbx, encode_bin, data_types
    import array
    root, version = parse_fbx.parse(garment_path)
    geometries = [g for top in root.elems if top.id == b"Objects" for g in top.elems if g.id == b"Geometry" and any(c.id == b"Vertices" for c in g.elems)]
    for geometry in geometries:
        verts = next(c for c in geometry.elems if c.id == b"Vertices")
        points = np.array(verts.props[0], np.float64).reshape(-1, 3)
        coords, deltas = next(f for f in fixes.values() if len(f[0]) == len(points))
        design = np.c_[points, np.ones(len(points))]
        fit, *_ = np.linalg.lstsq(design, coords, rcond=None)
        assert np.abs(design @ fit - coords).max() < 1e-3, "vertex order or transform does not match"
        points += deltas @ np.linalg.inv(fit[:3])
        verts.props[0] = array.array("d", points.ravel())

    def convert(e):
        out = encode_bin.FBXElem(e.id)
        for value, kind in zip(e.props, e.props_type):
            adders = {data_types.BOOL: out.add_bool, data_types.CHAR: out.add_char, data_types.INT8: out.add_int8,
                      data_types.INT16: out.add_int16, data_types.INT32: out.add_int32, data_types.INT64: out.add_int64,
                      data_types.FLOAT32: out.add_float32, data_types.FLOAT64: out.add_float64, data_types.BYTES: out.add_bytes,
                      data_types.STRING: out.add_string, data_types.INT32_ARRAY: out.add_int32_array,
                      data_types.INT64_ARRAY: out.add_int64_array, data_types.FLOAT32_ARRAY: out.add_float32_array,
                      data_types.FLOAT64_ARRAY: out.add_float64_array, data_types.BOOL_ARRAY: out.add_bool_array,
                      data_types.BYTE_ARRAY: out.add_byte_array}
            adders[kind](value)
        out.elems = [convert(c) for c in e.elems if c is not None]
        return out

    top = convert(root)
    encode_bin.write(garment_path, top, version)
    print("PUSH written")
