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
    part("sphere", "Head", (0, 0.07, 1.8), (0.05, 0.05, 0.05), "bun"),
    part("cube", "Chest", (0, 0.1, 1.05), (0.26, 0.02, 0.42), "cloak_back"),
    part("cube", "Chest", (0, 0.04, 1.46), (0.27, 0.15, 0.03), "cape_shoulders"),
    part("sphere", "Chest", (0, -0.02, 1.5), (0.14, 0.12, 0.07), "hood_fold"),
    part("cube", "Spine", (0, 0, 1.18), (0.185, 0.125, 0.025), "belt"),
    part("cube", "Hips", (0.17, -0.02, 1.0), (0.04, 0.05, 0.05), "pouch"),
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
        part("cyl", side + "LowerLeg", (s * 0.10, 0, 0.2), (0.075, 0.075, 0.14), side + "_bootcuff"),
        part("cyl", side + "LowerArm", (s * 0.55, 0, 1.43), (0.058, 0.058, 0.06), side + "_sleeveroll", (0, math.pi / 2, 0)),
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
import rigkit as rk

ARMS_DOWN = 72


def stand(extra=None):
    pose = {
        "LeftUpperArm": {"rot": [("y", ARMS_DOWN)]},
        "RightUpperArm": {"rot": [("y", -ARMS_DOWN)]},
        "LeftLowerArm": {"rot": [("z", -18)]},
        "RightLowerArm": {"rot": [("z", 18)]},
    }
    for bone, spec in (extra or {}).items():
        merged = {"rot": list(pose.get(bone, {}).get("rot", [])) + list(spec.get("rot", []))}
        if "loc" in spec:
            merged["loc"] = spec["loc"]
        pose[bone] = merged
    return pose


def guide_hit(t):
    k = rk.pulse(t, 0.0, 0.25, 1.0)
    return stand({
        "Hips": {"loc": (0, 0.05 * k, -0.03 * k)},
        "Spine": {"rot": [("x", -14 * k)]},
        "Chest": {"rot": [("x", -10 * k)]},
        "Head": {"rot": [("x", -18 * k), ("z", 12 * k)]},
        "LeftUpperArm": {"rot": [("y", -25 * k)]},
        "RightUpperArm": {"rot": [("y", 25 * k)]},
    })


def guide_attack(t):
    w = rk.pulse(t, 0.0, 0.4, 0.5)
    s = rk.pulse(t, 0.42, 0.55, 0.85)
    return stand({
        "Spine": {"rot": [("x", -8 * w + 22 * s)]},
        "Chest": {"rot": [("x", -6 * w + 12 * s)]},
        "Head": {"rot": [("x", 8 * s)]},
        "LeftUpperArm": {"rot": [("y", -(ARMS_DOWN + 30) * w + 20 * s), ("x", -60 * s)]},
        "RightUpperArm": {"rot": [("y", (ARMS_DOWN + 30) * w - 20 * s), ("x", -60 * s)]},
        "LeftLowerArm": {"rot": [("z", 18 * s)]},
        "RightLowerArm": {"rot": [("z", -18 * s)]},
    })


def guide_death(t):
    d = rk.window(t, 0.0, 0.8)
    pose = stand({
        "Hips": {"loc": (0, -0.12 * d, -0.45 * d)},
        "Spine": {"rot": [("x", 30 * d)]},
        "Chest": {"rot": [("x", 25 * d)]},
        "Head": {"rot": [("x", 35 * d)]},
        "LeftUpperArm": {"rot": [("y", -10 * d)]},
        "RightUpperArm": {"rot": [("y", 10 * d)]},
    })
    for side in ("Left", "Right"):
        pose[side + "UpperLeg"] = {"rot": [("x", 80 * d)]}
        pose[side + "LowerLeg"] = {"rot": [("x", -125 * d)]}
        pose[side + "Foot"] = {"rot": [("x", 45 * d)]}
    return pose


def face_minus_y(fn):
    def wrapped(t):
        pose = fn(t)
        for spec in pose.values():
            spec["rot"] = [(a, -d if a == "x" else d) for a, d in spec.get("rot", [])]
            if "loc" in spec:
                x, y, z = spec["loc"]
                spec["loc"] = (x, -y, z)
        return pose
    return wrapped


for clip, frames, fn in (("hit", 14, guide_hit), ("attack", 30, guide_attack), ("death", 40, guide_death)):
    rk.pose_clip(arm_obj, clip, frames, face_minus_y(fn))
sun = bpy.data.objects.new("ClipSun", bpy.data.lights.new("ClipSun", "SUN"))
sun.data.energy = 4
sun.rotation_euler = (0.9, 0.2, 0.6)
bpy.context.scene.collection.objects.link(sun)
bpy.context.scene.world = bpy.data.worlds.new("w")
bpy.context.scene.world.color = (0.35, 0.35, 0.37)
for clip, peak in (("hit", 0.25), ("attack", 0.52), ("death", 1.0)):
    rk.pose_at(arm_obj, clip, peak)
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_EEVEE"
    sc.render.resolution_x = sc.render.resolution_y = 512
    cam = bpy.data.objects.new("ClipCam", bpy.data.cameras.new("ClipCam"))
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = 2.6
    sc.collection.objects.link(cam)
    sc.camera = cam
    cam.location = (10, 0, 0.9)
    cam.rotation_euler = (Vector((0, 0, 0.9)) - cam.location).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = os.path.join(out, "guide_%s.png" % clip)
    bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(cam)
arm_obj.animation_data.action = None
for pb in arm_obj.pose.bones:
    pb.rotation_quaternion = (1, 0, 0, 0)
    pb.location = (0, 0, 0)

bpy.ops.object.select_all(action="DESELECT")
for obj in (arm_obj, body, veins, growth, eyes):
    obj.select_set(True)
bpy.ops.export_scene.fbx(
    filepath=os.path.join(out, "Guide.fbx"), use_selection=True, object_types={"ARMATURE", "MESH"},
    apply_unit_scale=True, global_scale=1.0, bake_space_transform=False, add_leaf_bones=False,
    use_mesh_modifiers=False, bake_anim=True, bake_anim_use_all_actions=True, bake_anim_use_nla_strips=False,
    bake_anim_simplify_factor=0.0, path_mode="STRIP", mesh_smooth_type="FACE")

common.render_previews(out, "guide", angles=(0, 90, 180, 270), size=512)
