import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bmesh
import bpy
import ch1_creatures as cc
import common
import numpy as np
import rigkit as rk
from mathutils import Matrix, Vector

SRC = "B:/Users/confo/ov-workspace/projects/lumb/refs/boar/source/"
TAU = math.tau
LENGTH = 1.4
TEX = 512


def S(t, c=1, ph=0.0):
    return math.sin(TAU * (t * c) + ph)


FLIP = os.environ.get("BOAR_FLIP", "1") == "1"
GLB = "B:/Users/confo/ov-workspace/projects/lumb/refs/polypizza/boar3/boar3.glb"
HEIGHT_FIT = 0.87


def import_boar():
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=GLB)
    obj = [o for o in bpy.data.objects if o.type == "MESH" and o not in before][0]
    for o in list(bpy.data.objects):
        if o not in before and o is not obj:
            bpy.data.objects.remove(o)
    obj.parent = None
    obj.name = "Boar"
    obj.data.transform(obj.matrix_world)
    obj.matrix_world = Matrix.Identity(4)
    pts = [v.co.copy() for v in obj.data.vertices]
    lo = Vector([min(p[i] for p in pts) for i in range(3)])
    hi = Vector([max(p[i] for p in pts) for i in range(3)])
    s = LENGTH / (hi.y - lo.y)
    cx = (lo.x + hi.x) / 2
    cy = (lo.y + hi.y) / 2
    rot = Matrix.Rotation(math.radians(180), 4, "Z") if FLIP else Matrix.Identity(4)
    m = rot @ Matrix.Scale(s, 4) @ Matrix.Translation((-cx, -cy, -lo.z))
    obj.data.transform(m)
    for p in obj.data.polygons:
        p.use_smooth = True
    obj.data.update()
    return obj


def make_texture(out):
    img = bpy.data.images["Tex_Boar"]
    path = os.path.join(out, "Ch1_Boar_albedo.png")
    img.filepath_raw = path
    img.file_format = "PNG"
    img.save()
    return path


def make_material(obj, tex_path):
    obj.data.materials.clear()
    mat = bpy.data.materials.new("Boar")
    mat.use_nodes = True
    nodes = mat.node_tree.nodes
    bsdf = nodes["Principled BSDF"]
    node = nodes.new("ShaderNodeTexImage")
    node.image = bpy.data.images.load(tex_path)
    mat.node_tree.links.new(node.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.9
    obj.data.materials.append(mat)


SPEC0 = {
    "Root": (None, (0, 0, 0.55), (0, 0.1, 0.55)),
    "Spine": ("Root", (0, -0.55, 0.68), (0, 0.22, 0.74)),
    "Neck": ("Spine", (0, 0.22, 0.74), (0, 0.38, 0.64)),
    "Head": ("Neck", (0, 0.38, 0.64), (0, 0.69, 0.52)),
    "Jaw": ("Head", (0, 0.4, 0.5), (0, 0.66, 0.46)),
    "Tail": ("Spine", (0, -0.62, 0.72), (0, -0.66, 0.27)),
}
for _n, _s in (("L", 1), ("R", -1)):
    SPEC0["LegF" + _n] = ("Spine", (_s * 0.12, 0.07, 0.46), (_s * 0.12, 0.05, 0.02))
    SPEC0["LegB" + _n] = ("Spine", (_s * 0.12, -0.45, 0.48), (_s * 0.12, -0.5, 0.02))


SPEC = {k: (par, (h[0], h[1], h[2] * HEIGHT_FIT), (t[0], t[1], t[2] * HEIGHT_FIT)) for k, (par, h, t) in SPEC0.items()}


FPS = 24
RUN_FRAMES = 8
STANCE_FRAMES = 2
RUN_SPEED = float(os.environ.get("BOAR_RUN_SPEED", "5.4"))
TOUCHDOWN = {"LegBL": 0, "LegBR": 1, "LegFL": 4, "LegFR": 5}
BOB = (-0.2, -0.4, 0.2, 0.5, -0.2, -1.0, 0.0, 1.0)
PITCH = (3, 7, 5, 0, -7, -5, -1, 2)
ARCH = (-3, 1, 4, 6, 2, -2, -4, -6)
BOB_AMP = 0.024
TUCK = 0.065
SOLE = 0.035
FIT_PASSES = 6
FIX = {(leg, k): Vector((0, 0, 0)) for leg in TOUCHDOWN for k in range(RUN_FRAMES)}


def turn(v, deg):
    return Matrix.Rotation(math.radians(deg), 3, "X") @ v


def forward_angle(v):
    return math.degrees(math.atan2(v.y, -v.z))


def hoof(leg, frame):
    travel = RUN_SPEED * STANCE_FRAMES / FPS
    since = (frame - TOUCHDOWN[leg]) % RUN_FRAMES
    if since <= STANCE_FRAMES:
        return travel * (0.5 - since / STANCE_FRAMES), 0.0
    s = (since - STANCE_FRAMES) / (RUN_FRAMES - STANCE_FRAMES)
    return travel * (rk.smooth(s) - 0.5), TUCK * math.sin(math.pi * s)


def run_pose(t):
    k = int(round(t * RUN_FRAMES)) % RUN_FRAMES
    pitch, arch = PITCH[k], ARCH[k]
    lift = Vector((0, 0, BOB_AMP * BOB[k]))
    root = Vector(SPEC["Root"][1])
    spine = Vector(SPEC["Spine"][1])
    p = {
        "Root": {"loc": tuple(lift), "rot": [("x", pitch)]},
        "Spine": {"rot": [("x", arch)]},
        "Neck": {"rot": [("x", -0.6 * pitch)]},
        "Head": {"rot": [("x", -8 - 0.4 * pitch - arch)]},
        "Tail": {"rot": [("x", -30 - 10 * S(t, 2))]},
    }
    for leg in TOUCHDOWN:
        hip = Vector(SPEC[leg][1])
        rest = Vector((hip.x, SPEC[leg][2][1], 0))
        off, up = hoof(leg, k)
        posed = root + lift + turn(spine + turn(hip - spine, arch) - root, pitch)
        reach = Vector((hip.x, rest.y + off, up)) + FIX[leg, k] - posed
        bone = rest - hip
        stretch = reach.normalized() * (reach.length - bone.length)
        p[leg] = {
            "loc": tuple(turn(stretch, -(pitch + arch))),
            "rot": [("x", forward_angle(reach) - forward_angle(bone) - pitch - arch)],
        }
    return p


def fit_run(arm, obj):
    rest = [v.co.copy() for v in obj.data.vertices]
    feet = {}
    for leg in TOUCHDOWN:
        hip = SPEC[leg][1]
        feet[leg] = [i for i, v in enumerate(rest) if v.z < SOLE and (v.x > 0) == (hip[0] > 0) and (v.y > -0.2) == (hip[1] > -0.2)]
    for n in range(FIT_PASSES):
        act = rk.pose_clip(arm, "Boar_Run", RUN_FRAMES, run_pose)
        worst = 0.0
        for k in range(RUN_FRAMES):
            bpy.context.scene.frame_set(1 + k)
            ev = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
            for leg, ids in feet.items():
                off, up = hoof(leg, k)
                posed = [ev.data.vertices[i].co for i in ids]
                want_y = sum(rest[i].y for i in ids) / len(ids) + off
                miss = Vector((0, want_y - sum(v.y for v in posed) / len(ids), up - min(v.z for v in posed)))
                FIX[leg, k] += miss
                if up == 0.0:
                    worst = max(worst, miss.length)
        print("RUN_FIT", n, round(worst, 4), {leg: len(ids) for leg, ids in feet.items()})
        bpy.data.actions.remove(act)
    return rk.pose_clip(arm, "Boar_Run", RUN_FRAMES, run_pose)


def pose(clip, t):
    if clip == "run":
        return run_pose(t)
    p = {}
    if clip == "idle":
        p["Root"] = {"loc": (0, 0, 0.006 * S(t))}
        p["Spine"] = {"rot": [("x", 0.8 * S(t))]}
        p["Head"] = {"rot": [("x", 5 * S(t, 1, 1.0)), ("z", 4 * S(t, 2))]}
        p["Jaw"] = {"rot": [("x", -2 - 2 * S(t))]}
        p["Tail"] = {"rot": [("z", 12 * S(t, 2)), ("x", 4 * S(t))]}
        p["LegFL"] = {"rot": [("x", 3 * rk.pulse(t, 0.55, 0.65, 0.78))]}
    elif clip == "walk":
        p["Root"] = {"loc": (0, 0, 0.022 * S(t, 2, math.pi / 2))}
        p["Spine"] = {"rot": [("z", 4 * S(t))]}
        p["Neck"] = {"rot": [("z", -3 * S(t))]}
        p["Head"] = {"rot": [("x", -6 + 3 * S(t, 2)), ("z", 5 * S(t))]}
        p["Tail"] = {"rot": [("z", 14 * S(t))]}
        for side, ph in (("L", 0.0), ("R", math.pi)):
            p["LegF" + side] = {"rot": [("x", 26 * S(t, 1, ph))]}
            p["LegB" + side] = {"rot": [("x", 26 * S(t, 1, ph + math.pi))]}
    elif clip == "attack":
        w = rk.window(t, 0.0, 0.1) * (1 - rk.window(t, 0.26, 0.3))
        g = rk.window(t, 0.28, 0.34) * (1 - rk.window(t, 0.58, 0.64))
        r = rk.window(t, 0.58, 0.68) * (1 - rk.window(t, 0.68, 1.0))
        tc = max(0.0, t - 0.28) / 0.3
        paw = rk.pulse(t, 0.0, 0.1, 0.27) * 0 + w
        p["Root"] = {
            "loc": (0, 0.1 * g - 0.04 * r - 0.05 * w, -0.04 * w + 0.045 * g * abs(S(tc, 2)) - 0.03 * r),
            "rot": [("x", -9 * w - 5 * g + 8 * r)],
        }
        p["Spine"] = {"rot": [("z", 5 * g * S(tc, 2))]}
        p["Neck"] = {"rot": [("x", -14 * w - 8 * g)]}
        p["Head"] = {"rot": [("x", -18 * w - 12 * g + 6 * r), ("z", 20 * r * S(t, 6))]}
        p["Jaw"] = {"rot": [("x", -12 * g - 8 * r)]}
        p["Tail"] = {"rot": [("x", 35 * g + 10 * w), ("z", 15 * r * S(t, 4))]}
        p["LegFL"] = {"rot": [("x", 45 * paw * max(0.0, S(t, 3.5)) - 8 * w + 42 * g * S(tc, 2) + 22 * r)]}
        p["LegFR"] = {"rot": [("x", -8 * w + 42 * g * S(tc, 2, 0.5) + 22 * r)]}
        p["LegBL"] = {"rot": [("x", 12 * w + 40 * g * S(tc, 2, 1.6) - 18 * r)]}
        p["LegBR"] = {"rot": [("x", 12 * w + 40 * g * S(tc, 2, 2.1) - 18 * r)]}
    elif clip == "sleep":
        b = S(t)
        p["Root"] = {"loc": (0, 0, -0.3 + 0.006 * b), "rot": [("x", -2)]}
        p["Spine"] = {"rot": [("x", 1.2 * b)]}
        p["Neck"] = {"rot": [("x", -22), ("z", 18)]}
        p["Head"] = {"rot": [("x", -22 + 2 * b), ("z", 10)]}
        p["Jaw"] = {"rot": [("x", -3)]}
        p["Tail"] = {"rot": [("z", 35), ("x", 30)]}
        p["LegFL"] = {"rot": [("x", 85)]}
        p["LegFR"] = {"rot": [("x", 78)]}
        p["LegBL"] = {"rot": [("x", -80)]}
        p["LegBR"] = {"rot": [("x", -85)]}
    elif clip == "hit":
        k = rk.pulse(t, 0.0, 0.25, 1.0)
        p["Root"] = {"loc": (0, -0.1 * k, -0.02 * k), "rot": [("x", 8 * k)]}
        p["Spine"] = {"rot": [("z", 10 * k)]}
        p["Neck"] = {"rot": [("x", 12 * k)]}
        p["Head"] = {"rot": [("x", 18 * k), ("z", 18 * k)]}
        p["Jaw"] = {"rot": [("x", -18 * k)]}
        p["Tail"] = {"rot": [("z", 30 * k), ("x", 20 * k)]}
        p["LegFL"] = {"rot": [("x", -12 * k)]}
        p["LegFR"] = {"rot": [("x", -12 * k)]}
        p["LegBL"] = {"rot": [("x", 8 * k)]}
        p["LegBR"] = {"rot": [("x", 8 * k)]}
    elif clip == "death":
        d = rk.window(t, 0.0, 0.75)
        p["Root"] = {"loc": (0, -0.08 * d, -0.34 * d), "rot": [("y", 90 * d)]}
        p["Spine"] = {"rot": [("z", 10 * d)]}
        p["Neck"] = {"rot": [("x", 10 * d)]}
        p["Head"] = {"rot": [("x", -12 * d), ("z", 12 * d)]}
        p["Jaw"] = {"rot": [("x", -22 * d)]}
        p["Tail"] = {"rot": [("z", 25 * d)]}
        p["LegFL"] = {"rot": [("x", 35 * d)]}
        p["LegFR"] = {"rot": [("x", 55 * d)]}
        p["LegBL"] = {"rot": [("x", -30 * d)]}
        p["LegBR"] = {"rot": [("x", -45 * d)]}
    return p


CLIPS = (("Boar_Idle", "idle", 48), ("Boar_Walk", "walk", 24), ("Boar_Attack", "attack", 60), ("Boar_Sleep", "sleep", 72), ("Boar_Hit", "hit", 14), ("Boar_Death", "death", 36), ("Boar_Run", "run", RUN_FRAMES))
PEAK = {"idle": 0.25, "walk": 0.25, "run": 0.0, "attack": 0.46, "sleep": 0.25, "hit": 0.25, "death": 1.0}


def world_min_z(obj):
    dg = bpy.context.evaluated_depsgraph_get()
    ev = obj.evaluated_get(dg)
    return min((ev.matrix_world @ v.co).z for v in ev.data.vertices)


def main():
    out = common.out_dir()
    common.clear_scene()
    cam = cc.setup_render()
    obj = import_boar()
    make_material(obj, make_texture(out))
    arm = rk.make_armature("Rig", SPEC)
    rk.skin(obj, arm, SPEC)
    for name, clip, frames in CLIPS:
        act = fit_run(arm, obj) if clip == "run" else rk.pose_clip(arm, clip, frames, lambda t, c=clip: pose(c, t))
        act.name = name
    pts = [v.co for v in obj.data.vertices]
    print("FINAL_BOUNDS", [(round(min(p[i] for p in pts), 3), round(max(p[i] for p in pts), 3)) for i in range(3)])
    cam.data.ortho_scale = 2.6
    cam.location = Vector((0, 0, 0.5)) + Vector((10, 0, 0))
    cam.rotation_euler = (Vector((0, 0, 0.5)) - cam.location).to_track_quat("-Z", "Y").to_euler()
    for name, clip, _ in CLIPS:
        arm.animation_data.action = bpy.data.actions[name]
        act = bpy.data.actions[name]
        bpy.context.scene.frame_set(int(round(1 + PEAK[clip] * (act.frame_range[1] - 1))))
        bpy.context.scene.render.filepath = os.path.join(out, "Boar_%s.png" % clip)
        bpy.ops.render.render(write_still=True)
        if clip == "death":
            print("DEATH_MIN_Z", round(world_min_z(obj), 3))
    arm.animation_data.action = bpy.data.actions["Boar_Run"]
    for k in range(RUN_FRAMES):
        bpy.context.scene.frame_set(1 + k)
        print("RUN_MIN_Z", k, round(world_min_z(obj), 3))
        bpy.context.scene.render.filepath = os.path.join(out, "Boar_run_%d.png" % k)
        bpy.ops.render.render(write_still=True)
    bpy.context.scene.frame_set(1)
    arm.animation_data.action = None
    for pb in arm.pose.bones:
        pb.rotation_quaternion = (1, 0, 0, 0)
        pb.location = (0, 0, 0)
    arm.rotation_euler = (0, 0, math.pi)
    if obj.parent is not arm:
        obj.rotation_euler = (0, 0, math.pi)
    rk.export_rigged(os.path.join(out, "Ch1_Boar.fbx"), [arm, obj])


main()
