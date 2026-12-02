import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bpy
import bmesh
import numpy as np
from mathutils import Vector

import common

out = common.out_dir()
tex_dir = os.path.join(out, "Textures")
os.makedirs(tex_dir, exist_ok=True)
common.clear_scene()

H = 1.8

BONES = {
    "Hips": (None, (0, 0, 0.95), (0, 0, 1.08)),
    "Spine": ("Hips", (0, 0, 1.08), (0, 0, 1.25)),
    "Chest": ("Spine", (0, 0, 1.25), (0, 0, 1.45)),
    "Neck": ("Chest", (0, 0, 1.45), (0, 0, 1.55)),
    "Head": ("Neck", (0, 0, 1.55), (0, 0, 1.80)),
}
for side, s in (("Left", 1), ("Right", -1)):
    BONES[side + "Shoulder"] = ("Chest", (s * 0.04, 0, 1.43), (s * 0.18, 0, 1.43))
    BONES[side + "UpperArm"] = (side + "Shoulder", (s * 0.18, 0, 1.43), (s * 0.48, 0, 1.43))
    BONES[side + "LowerArm"] = (side + "UpperArm", (s * 0.48, 0, 1.43), (s * 0.76, 0, 1.43))
    BONES[side + "Hand"] = (side + "LowerArm", (s * 0.76, 0, 1.43), (s * 0.90, 0, 1.43))
    BONES[side + "UpperLeg"] = ("Hips", (s * 0.10, 0, 0.95), (s * 0.10, 0, 0.52))
    BONES[side + "LowerLeg"] = (side + "UpperLeg", (s * 0.10, 0, 0.52), (s * 0.10, 0, 0.09))
    BONES[side + "Foot"] = (side + "LowerLeg", (s * 0.10, 0, 0.09), (s * 0.10, -0.12, 0.04))
    BONES[side + "Toes"] = (side + "Foot", (s * 0.10, -0.12, 0.04), (s * 0.10, -0.22, 0.02))

bpy.ops.object.armature_add(location=(0, 0, 0))
arm_obj = bpy.context.object
arm_obj.name = "GuideRig"
arm_obj.data.name = "GuideRig"
bpy.ops.object.mode_set(mode="EDIT")
eb = arm_obj.data.edit_bones
eb.remove(eb[0])
for name, (parent, head, tail) in BONES.items():
    b = eb.new(name)
    b.head = head
    b.tail = tail
for name, (parent, head, tail) in BONES.items():
    if parent:
        eb[name].parent = eb[parent]
bpy.ops.object.mode_set(mode="OBJECT")


def part(kind, bone, centre, size, name, rot=(0, 0, 0)):
    if kind == "sphere":
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=1, location=centre)
    elif kind == "cyl":
        bpy.ops.mesh.primitive_cylinder_add(vertices=16, radius=1, depth=2, location=centre)
    else:
        bpy.ops.mesh.primitive_cube_add(size=2, location=centre)
    obj = bpy.context.object
    obj.name = name
    obj.scale = size
    obj.rotation_euler = rot
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    obj.vertex_groups.new(name=bone).add(range(len(obj.data.vertices)), 1.0, "REPLACE")
    return obj


def join(objs, name):
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    bpy.ops.object.join()
    obj = bpy.context.object
    obj.name = name
    obj.data.name = name
    return obj


def bind(obj):
    obj.parent = arm_obj
    mod = obj.modifiers.new("Armature", "ARMATURE")
    mod.object = arm_obj


def limb(bone, a, b, ra, rb, name):
    mid = [(a[i] + b[i]) / 2 for i in range(3)]
    d = Vector(b) - Vector(a)
    obj = part("cyl", bone, (0, 0, 0), (1, 1, 1), name)
    rot = Vector((0, 0, 1)).rotation_difference(d.normalized())
    length = d.length / 2
    for v in obj.data.vertices:
        t = (v.co.z + 1) / 2
        r = ra + (rb - ra) * t
        v.co = rot @ Vector((v.co.x * r, v.co.y * r, v.co.z * length)) + Vector(mid)
    return obj


body_parts = [
    part("sphere", "Hips", (0, 0, 1.02), (0.17, 0.12, 0.12), "hips"),
    part("sphere", "Spine", (0, 0, 1.2), (0.16, 0.11, 0.12), "spine"),
    part("sphere", "Chest", (0, 0, 1.38), (0.2, 0.12, 0.14), "chest"),
    limb("Neck", (0, 0, 1.46), (0, 0, 1.58), 0.05, 0.045, "neck"),
    part("sphere", "Head", (0, 0, 1.68), (0.1, 0.11, 0.125), "head"),
    part("cube", "Head", (0, -0.075, 1.77), (0.115, 0.06, 0.03), "hood_brow"),
]
for side, s in (("Left", 1), ("Right", -1)):
    body_parts += [
        part("sphere", side + "Shoulder", (s * 0.17, 0, 1.43), (0.07, 0.07, 0.07), side + "_shoulder"),
        limb(side + "UpperArm", (s * 0.18, 0, 1.43), (s * 0.48, 0, 1.43), 0.055, 0.045, side + "_upperarm"),
        limb(side + "LowerArm", (s * 0.48, 0, 1.43), (s * 0.76, 0, 1.43), 0.045, 0.038, side + "_lowerarm"),
        part("cube", side + "Hand", (s * 0.83, 0, 1.43), (0.07, 0.035, 0.045), side + "_hand"),
        limb(side + "UpperLeg", (s * 0.10, 0, 0.95), (s * 0.10, 0, 0.52), 0.085, 0.065, side + "_upperleg"),
        limb(side + "LowerLeg", (s * 0.10, 0, 0.52), (s * 0.10, 0, 0.09), 0.065, 0.045, side + "_lowerleg"),
        part("cube", side + "Foot", (s * 0.10, -0.06, 0.05), (0.05, 0.12, 0.045), side + "_foot"),
    ]
body = join(body_parts, "Guide_Body")
bind(body)

body_mat = bpy.data.materials.new("Guide_Body")
body_mat.diffuse_color = (0.18, 0.15, 0.12, 1)
body.data.materials.append(body_mat)


def shell(src, name, inflate, bones_filter=None):
    obj = src.copy()
    obj.data = src.data.copy()
    obj.name = name
    obj.data.name = name
    bpy.context.collection.objects.link(obj)
    for mod in list(obj.modifiers):
        obj.modifiers.remove(mod)
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    bm.normal_update()
    for v in bm.verts:
        v.co += v.normal * inflate
    bm.to_mesh(obj.data)
    bm.free()
    obj.data.materials.clear()
    bind(obj)
    return obj


veins = shell(body, "Guide_Veins", 0.006)
mat = bpy.data.materials.new("Guide_Veins")
veins.data.materials.append(mat)

growth_parts = []
spikes = [
    ("Chest", (0.12, 0.08, 1.52), (0.04, 0.04, 0.14), (0.5, 0.4, 0)),
    ("Chest", (-0.13, 0.09, 1.50), (0.035, 0.035, 0.12), (0.4, -0.5, 0)),
    ("Chest", (0.0, 0.11, 1.40), (0.05, 0.05, 0.16), (0.7, 0, 0)),
    ("Spine", (0.05, 0.11, 1.22), (0.04, 0.04, 0.11), (0.9, 0.2, 0)),
    ("LeftShoulder", (0.2, 0.02, 1.5), (0.04, 0.04, 0.12), (0.2, 0.6, 0)),
    ("RightShoulder", (-0.2, 0.02, 1.49), (0.035, 0.035, 0.10), (0.1, -0.7, 0)),
    ("LeftLowerArm", (0.6, 0.0, 1.47), (0.03, 0.03, 0.08), (0, 0.9, 0)),
    ("Head", (0.06, 0.07, 1.78), (0.025, 0.025, 0.07), (0.6, 0.3, 0)),
]
for i, (bone, loc, size, rot) in enumerate(spikes):
    growth_parts.append(part("sphere", bone, loc, size, "g%d" % i, rot))
growth_parts.append(part("sphere", "Spine", (0, 0.09, 1.3), (0.12, 0.05, 0.14), "g_crust"))
growth = join(growth_parts, "Guide_Growth")
bind(growth)
growth.data.materials.append(bpy.data.materials.new("Guide_Growth"))

eye_parts = []
for s in (1, -1):
    bpy.ops.mesh.primitive_circle_add(vertices=16, radius=0.018, fill_type="NGON", location=(s * 0.04, -0.098, 1.69))
    e = bpy.context.object
    e.name = "eye"
    e.rotation_euler = (math.pi / 2, 0, 0)
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    bm = bmesh.new()
    bm.from_mesh(e.data)
    uv = bm.loops.layers.uv.verify()
    for f in bm.faces:
        for l in f.loops:
            l[uv].uv = ((l.vert.co.x - s * 0.04) / 0.036 + 0.5, (l.vert.co.z - 1.69) / 0.036 + 0.5)
    bm.to_mesh(e.data)
    bm.free()
    e.vertex_groups.new(name="Head").add(range(len(e.data.vertices)), 1.0, "REPLACE")
    eye_parts.append(e)
eyes = join(eye_parts, "Guide_Eyes")
bind(eyes)
eyes.data.materials.append(bpy.data.materials.new("Guide_Eyes"))

SIZE = 512
rng = np.random.default_rng(407)


def noise(scale, seed):
    r = np.random.default_rng(seed)
    grid = r.random((scale, scale))
    ys = np.linspace(0, scale, SIZE, endpoint=False)
    i = ys.astype(int)
    f = ys - i
    f = f * f * (3 - 2 * f)
    i1 = (i + 1) % scale
    a = grid[i][:, i] * (1 - f)[None, :] + grid[i][:, i1] * f[None, :]
    b = grid[i1][:, i] * (1 - f)[None, :] + grid[i1][:, i1] * f[None, :]
    return a * (1 - f)[:, None] + b * f[:, None]


def fbm(seed, base=4, octaves=4):
    total = np.zeros((SIZE, SIZE))
    amp = 1.0
    norm = 0.0
    for o in range(octaves):
        total += noise(base * 2 ** o, seed + o) * amp
        norm += amp
        amp *= 0.5
    return total / norm


def save(name, rgba):
    img = bpy.data.images.new(name, SIZE, SIZE, alpha=True)
    img.pixels = np.flipud(rgba).reshape(-1).tolist()
    img.filepath_raw = os.path.join(tex_dir, name + ".png")
    img.file_format = "PNG"
    img.save()


n = fbm(11, 3, 5)
line = np.clip(1 - np.abs(n - 0.5) * 18, 0, 1)
n2 = fbm(23, 6, 4)
line2 = np.clip(1 - np.abs(n2 - 0.5) * 26, 0, 1) * 0.7
v = np.clip(line + line2, 0, 1)
rgba = np.zeros((SIZE, SIZE, 4))
rgba[..., 0] = 0.10 + 0.25 * v
rgba[..., 1] = 0.02
rgba[..., 2] = 0.16 + 0.30 * v
rgba[..., 3] = v
save("Guide_Veins_Albedo", rgba)

yy, xx = np.mgrid[0:SIZE, 0:SIZE] / SIZE
d = np.sqrt((xx - 0.5) ** 2 + (yy - 0.5) ** 2) / 0.5
glow = np.clip(1 - d, 0, 1) ** 1.5
core = np.clip(1 - d * 2.2, 0, 1)
rgba = np.zeros((SIZE, SIZE, 4))
rgba[..., 0] = 0.55 + 0.45 * core
rgba[..., 1] = 0.25 + 0.7 * core
rgba[..., 2] = 0.9
rgba[..., 3] = np.clip(glow * 1.4, 0, 1)
save("Guide_Eyes_Albedo", rgba)

crust = fbm(37, 5, 5)
ridge = np.clip(1 - np.abs(crust - 0.5) * 8, 0, 1)
rgba = np.zeros((SIZE, SIZE, 4))
rgba[..., 0] = 0.05 + 0.12 * crust + 0.1 * ridge
rgba[..., 1] = 0.04 + 0.08 * crust
rgba[..., 2] = 0.07 + 0.14 * crust + 0.12 * ridge
rgba[..., 3] = 1.0
save("Guide_Growth_Albedo", rgba)

for obj in (body, veins, growth, eyes):
    obj.select_set(True)
bpy.ops.object.select_all(action="DESELECT")
for obj in (arm_obj, body, veins, growth, eyes):
    obj.select_set(True)
bpy.ops.export_scene.fbx(
    filepath=os.path.join(out, "Guide.fbx"), use_selection=True, object_types={"ARMATURE", "MESH"},
    apply_unit_scale=True, global_scale=1.0, bake_space_transform=False, add_leaf_bones=False,
    use_mesh_modifiers=False, bake_anim=False, path_mode="STRIP", mesh_smooth_type="FACE")

common.render_previews(out, "guide", angles=(0, 90, 180, 270), size=512)
