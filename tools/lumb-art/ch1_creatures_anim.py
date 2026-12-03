import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bpy
import ch1_creatures as cc
import common
import rigkit as rk
from mathutils import Vector

TAU = math.tau
S = lambda t, c=1, ph=0.0: math.sin(TAU * (t * c) + ph)

SIDES = (("L", 1), ("R", -1))


def quad_spec(p):
    spec = {
        "Root": (None, (0, 0, p["z"]), (0, 0.1, p["z"])),
        "Spine": ("Root", p["spine"][0], p["spine"][1]),
        "Neck": ("Spine", p["neck"][0], p["neck"][1]),
        "Head": ("Neck", p["head"][0], p["head"][1]),
        "Tail": ("Spine", p["tail"][0], p["tail"][1]),
    }
    if "antler" in p:
        spec["Antlers"] = ("Head", p["antler"][0], p["antler"][1])
    for name, s in SIDES:
        for prefix, (h, f) in (("F", p["front"]), ("B", p["back"])):
            spec["Leg%s%s" % (prefix, name)] = ("Spine", (s * h[0], h[1], h[2]), (s * f[0], f[1], f[2]))
    return spec


CUR = dict(
    z=0.6, spine=((0, -0.4, 0.62), (0, 0.38, 0.66)), neck=((0, 0.38, 0.7), (0, 0.55, 0.86)),
    head=((0, 0.55, 0.86), (0, 0.85, 0.82)), tail=((0, -0.42, 0.6), (0, -0.72, 0.3)),
    front=((0.09, 0.25, 0.5), (0.09, 0.28, 0.04)), back=((0.09, -0.28, 0.55), (0.1, -0.36, 0.04)),
    swing=28, bob=0.03, lunge=0.5, strike=-28, crouch=-0.12,
)
STAG = dict(
    z=1.05, spine=((0, -0.6, 1.05), (0, 0.6, 1.1)), neck=((0, 0.6, 1.15), (0, 0.85, 1.65)),
    head=((0, 0.85, 1.65), (0, 1.19, 1.6)), tail=((0, -0.68, 1.1), (0, -0.74, 0.95)),
    antler=((0, 0.85, 1.85), (0, 0.8, 2.6)),
    front=((0.12, 0.4, 0.85), (0.12, 0.42, 0.05)), back=((0.13, -0.5, 0.9), (0.13, -0.55, 0.05)),
    swing=20, bob=0.04, lunge=0.7, strike=-35, crouch=-0.1,
)


def quad_pose(p, clip, t):
    pose = {}
    if clip == "idle":
        pose["Root"] = {"loc": (0, 0, 0.012 * S(t))}
        pose["Head"] = {"rot": [("x", 5 * S(t, 1, 1.0))]}
        pose["Tail"] = {"rot": [("z", 14 * S(t))]}
    elif clip == "walk":
        a = p["swing"]
        pose["Root"] = {"loc": (0, 0, p["bob"] * S(t, 2))}
        pose["Spine"] = {"rot": [("z", 3 * S(t))]}
        pose["Head"] = {"rot": [("x", 4 * S(t, 2))]}
        pose["Tail"] = {"rot": [("z", 12 * S(t))]}
        for side, ph in (("L", 0.0), ("R", math.pi)):
            pose["LegF" + side] = {"rot": [("x", a * S(t, 1, ph))]}
            pose["LegB" + side] = {"rot": [("x", a * S(t, 1, ph + math.pi))]}
    elif clip == "attack":
        w = rk.pulse(t, 0.0, 0.38, 0.45)
        s = rk.pulse(t, 0.38, 0.52, 0.8)
        pose["Root"] = {"loc": (0, p["lunge"] * s - 0.05 * w, p["crouch"] * w), "rot": [("x", 12 * w - 10 * s)]}
        pose["Neck"] = {"rot": [("x", 10 * w - 10 * s)]}
        pose["Head"] = {"rot": [("x", 15 * w + p["strike"] * s)]}
        pose["Tail"] = {"rot": [("z", 25 * w)]}
        for side in "LR":
            pose["LegF" + side] = {"rot": [("x", 30 * s - 10 * w)]}
            pose["LegB" + side] = {"rot": [("x", -20 * s)]}
    elif clip == "hit":
        k = rk.pulse(t, 0.0, 0.25, 1.0)
        pose["Root"] = {"loc": (0, -0.15 * k, 0), "rot": [("x", 10 * k)]}
        pose["Neck"] = {"rot": [("x", 12 * k)]}
        pose["Head"] = {"rot": [("x", 20 * k), ("z", 15 * k)]}
        pose["Tail"] = {"rot": [("z", 30 * k)]}
        pose["Spine"] = {"rot": [("z", 8 * k)]}
    elif clip == "death":
        d = rk.window(t, 0.0, 0.7)
        pose["Root"] = {"loc": (0, 0, -(p["z"] - 0.22) * d), "rot": [("y", 90 * d)]}
        pose["Head"] = {"rot": [("x", 15 * d)]}
        pose["Neck"] = {"rot": [("z", 25 * d)]}
        pose["Tail"] = {"rot": [("z", 20 * d)]}
        for side in "LR":
            pose["LegF" + side] = {"rot": [("x", 35 * d)]}
            pose["LegB" + side] = {"rot": [("x", -30 * d)]}
    return pose


CROW_SPEC = {
    "Root": (None, (0, 0, 0.2), (0, 0.1, 0.2)),
    "Head": ("Root", (0, 0.12, 0.3), (0, 0.3, 0.31)),
    "Tail": ("Root", (0, -0.15, 0.18), (0, -0.4, 0.17)),
}
for _n, _s in SIDES:
    CROW_SPEC["Wing" + _n] = ("Root", (_s * 0.04, 0.0, 0.26), (_s * 0.2, 0.0, 0.26))
    CROW_SPEC["Leg" + _n] = ("Root", (_s * 0.03, 0.02, 0.16), (_s * 0.03, 0.03, 0.0))


def crow_pose(clip, t):
    pose = {}
    if clip == "idle":
        peck = rk.pulse(t, 0.3, 0.38, 0.5) + rk.pulse(t, 0.6, 0.68, 0.78)
        pose["Root"] = {"rot": [("x", -10 * peck)], "loc": (0, 0.01 * peck, 0)}
        pose["Head"] = {"rot": [("x", -30 * peck + 6 * S(t, 2))]}
        pose["Tail"] = {"rot": [("x", 6 * S(t))]}
    elif clip == "walk":
        pose["Root"] = {"loc": (0, 0, 0.035 * abs(S(t, 1)))}
        pose["Head"] = {"rot": [("x", 8 * S(t, 2))]}
        pose["Tail"] = {"rot": [("x", 10 * S(t, 2))]}
        pose["LegL"] = {"rot": [("x", 35 * S(t))]}
        pose["LegR"] = {"rot": [("x", -35 * S(t))]}
    elif clip == "attack":
        w = rk.pulse(t, 0.0, 0.35, 0.45)
        s = rk.pulse(t, 0.4, 0.55, 0.85)
        pose["Root"] = {"rot": [("x", 20 * w - 40 * s)], "loc": (0, 0.4 * s, 0.05 * w - 0.12 * s)}
        pose["Head"] = {"rot": [("x", -15 * s)]}
        pose["Tail"] = {"rot": [("x", 20 * s)]}
        pose["WingL"] = {"rot": [("y", -55 * w - 25 * s)]}
        pose["WingR"] = {"rot": [("y", 55 * w + 25 * s)]}
        pose["LegL"] = {"rot": [("x", 40 * s)]}
        pose["LegR"] = {"rot": [("x", 40 * s)]}
    elif clip == "hit":
        k = rk.pulse(t, 0.0, 0.25, 1.0)
        pose["Root"] = {"rot": [("x", 25 * k)], "loc": (0, -0.1 * k, 0.03 * k)}
        pose["Head"] = {"rot": [("x", 20 * k)]}
        pose["WingL"] = {"rot": [("y", -45 * k)]}
        pose["WingR"] = {"rot": [("y", 45 * k)]}
        pose["Tail"] = {"rot": [("x", -25 * k)]}
    elif clip == "death":
        d = rk.window(t, 0.0, 0.65)
        pose["Root"] = {"rot": [("y", 95 * d)], "loc": (0, 0, -0.16 * d)}
        pose["Head"] = {"rot": [("x", 20 * d)]}
        pose["WingL"] = {"rot": [("y", -35 * d), ("z", -30 * d)]}
        pose["WingR"] = {"rot": [("y", 35 * d), ("z", 30 * d)]}
        pose["LegL"] = {"rot": [("x", 50 * d)]}
        pose["LegR"] = {"rot": [("x", 35 * d)]}
    return pose


LAMPREY_SPEC = {"Root": (None, (0, 0, 0.07), (0, 0.05, 0.07))}
for _i in range(6):
    LAMPREY_SPEC["B%d" % _i] = ("Root" if _i == 0 else "B%d" % (_i - 1), (0, -0.7 + _i * 0.2333, 0.07), (0, -0.7 + (_i + 1) * 0.2333, 0.07))


def lamprey_pose(clip, t):
    pose = {}
    if clip in ("idle", "walk"):
        amp, cycles = (6, 1) if clip == "idle" else (22, 2)
        for i in range(6):
            pose["B%d" % i] = {"rot": [("z", amp * S(t, cycles, -i * 0.8))]}
    elif clip == "attack":
        w = rk.pulse(t, 0.0, 0.4, 0.5)
        s = rk.pulse(t, 0.45, 0.55, 0.85)
        pose["Root"] = {"loc": (0, 0.35 * s, 0.03 * s)}
        for i in range(6):
            pose["B%d" % i] = {"rot": [("z", 28 * w * (1 if i else 0.5) - 10 * s * math.sin(i)), ("x", -8 * s)]}
    elif clip == "hit":
        k = rk.pulse(t, 0.0, 0.25, 1.0)
        for i in range(6):
            pose["B%d" % i] = {"rot": [("z", 32 * k * (-1) ** i)]}
    elif clip == "death":
        d = rk.window(t, 0.0, 0.7)
        pose["Root"] = {"rot": [("y", 180 * d)]}
        for i in range(6):
            pose["B%d" % i] = {"rot": [("z", 14 * (1 - d) * S(t, 3, -i * 0.8))]}
    return pose


CLIPS = (("idle", 48), ("walk", 24), ("attack", 30), ("hit", 14), ("death", 36))
PEAK = {"idle": 0.37, "walk": 0.25, "attack": 0.52, "hit": 0.25, "death": 1.0}


def build(name, fn, spec, pose_fn):
    common.clear_scene()
    cam = cc.setup_render()
    obj = fn()
    cc.set_state(obj, "balanced")
    arm = rk.make_armature("Rig", spec)
    rk.skin(obj, arm, spec)
    for clip, frames in CLIPS:
        rk.pose_clip(arm, clip, frames, lambda t, c=clip: pose_fn(c, t))
    return obj, arm, cam


def preview(obj, arm, cam, out, name):
    pts = [v.co for v in obj.data.vertices]
    ys = [p.y for p in pts]
    zs = [p.z for p in pts]
    span = max(max(ys) - min(ys), max(zs) - min(zs)) * 1.8
    cam.data.ortho_scale = span
    top = name == "Lamprey"
    center = Vector((0, (max(ys) + min(ys)) / 2, 0.5 * (max(zs) + min(zs)) + (0 if top else span * 0.05)))
    cam.location = center + Vector((0, 0, 10) if top else (10, 0, 0))
    cam.rotation_euler = (center - cam.location).to_track_quat("-Z", "Y").to_euler()
    for clip, _ in CLIPS:
        rk.pose_at(arm, clip, PEAK[clip])
        bpy.context.scene.render.filepath = os.path.join(out, "%s_%s.png" % (name, clip))
        bpy.ops.render.render(write_still=True)


def main():
    out = common.out_dir()
    jobs = (
        ("Crow", cc.crow, CROW_SPEC, crow_pose),
        ("Cur", cc.cur, quad_spec(CUR), lambda c, t: quad_pose(CUR, c, t)),
        ("Lamprey", cc.lamprey, LAMPREY_SPEC, lamprey_pose),
        ("Stag", cc.stag, quad_spec(STAG), lambda c, t: quad_pose(STAG, c, t)),
    )
    for name, fn, spec, pose_fn in jobs:
        obj, arm, cam = build(name, fn, spec, pose_fn)
        preview(obj, arm, cam, out, name)
        arm.animation_data.action = None
        for pb in arm.pose.bones:
            pb.rotation_quaternion = (1, 0, 0, 0)
            pb.location = (0, 0, 0)
        rk.export_rigged(os.path.join(out, "Ch1_%s.fbx" % name), [arm, obj])


main()
