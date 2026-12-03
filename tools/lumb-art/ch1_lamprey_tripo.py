import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bpy
import rigkit as rk

TAU = math.tau
S = lambda t, c=1, ph=0.0: math.sin(TAU * (t * c) + ph)

HEAD = ("tripo::Head_0", "tripo::Head_1", "tripo::Head_2", "tripo::Head_3")
TAIL = ("tripo::Tail_0", "tripo::Tail_1", "tripo::Tail_2")
FIN_R = ("tripo::Spine_0", "bone_13", "bone_14", "bone_15")
FIN_L = ("bone_16", "bone_17", "bone_18", "bone_19")
SPINE = TAIL + HEAD
CLIPS = (("idle", 48), ("walk", 24), ("attack", 30), ("hit", 14), ("death", 36))


def pose(clip, t):
    p = {}
    if clip in ("idle", "walk"):
        amp, cycles = (5, 1) if clip == "idle" else (16, 2)
        for i, n in enumerate(SPINE):
            p[n] = {"rot": [("y", amp * S(t, cycles, -i * 0.7))]}
        for i, n in enumerate(FIN_R + FIN_L):
            p[n] = {"rot": [("y", 6 * S(t, cycles * 2, i * 0.4))]}
    elif clip == "attack":
        w = rk.pulse(t, 0.0, 0.4, 0.5)
        s = rk.pulse(t, 0.45, 0.55, 0.85)
        p["tripo::Root"] = {"loc": (0, -0.3 * s, 0), "rot": [("x", -10 * w + 12 * s)]}
        for n in HEAD:
            p[n] = {"rot": [("x", -14 * w + 16 * s)]}
    elif clip == "hit":
        k = rk.pulse(t, 0.0, 0.25, 1.0)
        p["tripo::Root"] = {"rot": [("x", -14 * k)]}
        for i, n in enumerate(HEAD):
            p[n] = {"rot": [("x", -12 * k), ("y", 14 * k * (-1) ** i)]}
    elif clip == "death":
        d = rk.window(t, 0.0, 0.7)
        p["tripo::Root"] = {"rot": [("x", -85 * d)], "loc": (0, 0, -0.04 * d)}
        for i, n in enumerate(SPINE):
            p[n] = {"rot": [("y", 12 * (1 - d) * S(t, 3, -i * 0.7))]}
    return p


def main():
    src, dst = sys.argv[sys.argv.index("--") + 1:][:2]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=src)
    arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
    mesh = next(o for o in bpy.data.objects if o.type == "MESH")
    mesh.name = "Lamprey"
    for clip, frames in CLIPS:
        rk.pose_clip(arm, clip, frames, lambda t, c=clip: pose(c, t))
    arm.animation_data.action = None
    for pb in arm.pose.bones:
        pb.rotation_quaternion = (1, 0, 0, 0)
        pb.location = (0, 0, 0)
    bpy.ops.object.select_all(action="DESELECT")
    arm.select_set(True)
    mesh.select_set(True)
    bpy.ops.export_scene.fbx(
        filepath=dst, use_selection=True, object_types={"MESH", "ARMATURE"}, add_leaf_bones=False,
        bake_anim=True, bake_anim_use_all_actions=True, bake_anim_use_nla_strips=False,
        bake_anim_simplify_factor=0.0, bake_anim_step=1.0, mesh_smooth_type="FACE",
        path_mode="STRIP", embed_textures=False,
    )
    print("OK", [a.name for a in bpy.data.actions])


main()
