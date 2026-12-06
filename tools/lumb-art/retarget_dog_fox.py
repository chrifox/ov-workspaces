import math
import os
import sys

import bpy
from mathutils import Matrix, Quaternion, Vector

LAMPREY = dict(
    rotate_z=180,
    align=Quaternion((1, 0, 0), math.radians(-90)),
    scale=0.19,
    extra=lambda c, t: lamprey_extra(c, t),
    loc_src="pelvis",
    loc_dst="tripo::Root",
    clips={"idle": "Idle", "walk": "Swim_Horizontal", "attack": "Bite", "hit": "Hit", "death": "Dead_Floating"},
    map={
        "tripo::Root": "pelvis", "tripo::Head_0": "neck", "tripo::Head_1": "neck", "tripo::Head_2": "head", "tripo::Head_3": "head",
        "tripo::Tail_0": "tail_1", "tripo::Tail_1": "tail_3", "tripo::Tail_2": "tail_5",
        "tripo::Spine_0": "front_fin_0_l", "bone_13": "front_fin_1_l", "bone_14": "front_fin_2_l", "bone_15": "front_fin_tip_l",
        "bone_16": "front_fin_0_r", "bone_17": "front_fin_1_r", "bone_18": "front_fin_2_r", "bone_19": "front_fin_tip_r",
    },
)

DOG_MAP = {
    "tripo::Root": "hips", "tripo::Head_0": "spine_5", "bone_2": "head", "bone_3": "head", "bone_4": "head", "bone_4_end": "head",
    "tripo::Spine_0": "spine_3", "tripo::Spine_1": "spine_2", "tripo::Spine_2": "spine_1", "tripo::Spine_3": "hips", "tripo::Spine_4": "hips",
    "bone_9": "tail_1", "bone_10": "tail_2", "bone_11": "tail_3", "bone_12": "tail_4", "bone_12_end": "tail_4",
    "bone_23": "hips", "bone_23_end": "hips", "bone_24": "hips", "bone_24_end": "hips",
    "bone_25": "ear_1_l", "bone_25_end": "ear_2_l", "bone_26": "ear_1_r", "bone_26_end": "ear_2_r",
    "bone_35": "mouth", "bone_35_end": "mouth_tip", "bone_36": "head", "bone_36_end": "head", "bone_37": "head", "bone_37_end": "head",
    "bone_38": "head", "bone_38_end": "head",
}
for _side, _g in (("Right", "r"), ("Left", "l")):
    for _i, _n in enumerate(("upper", "lower", "ankle", "foot", "toe")):
        DOG_MAP["tripo::1_%s_Limb_%d" % (_side, _i)] = "back_leg_%s_%s" % (_n, _g)
    DOG_MAP["tripo::1_%s_Limb_4_end" % _side] = "back_leg_tip_%s" % _g
    DOG_MAP["tripo::1_%s_Limb_3_end" % _side] = "back_leg_tip_%s" % _g
    for _i, _n in enumerate(("upper", "lower", "ankle", "foot")):
        DOG_MAP["tripo::0_%s_Limb_%d" % (_side, _i)] = "front_leg_%s_%s" % (_n, _g)
    DOG_MAP["tripo::0_%s_Limb_3_end" % _side] = "front_leg_tip_%s" % _g

DOG = dict(
    rotate_z=0,
    align=Quaternion((0, 0, 1), math.pi),
    scale=0.48,
    loc_src="hips",
    loc_dst="tripo::Root",
    clips={"idle": "idle", "idle_alert": "idle-alert", "walk": "walk", "trot": "trot", "run": "run", "sneak": "sneak", "sit": "sit", "bark": "bark", "death": "death", "bite": "bite", "fall": "fall", "howl": "howl", "jump": "jump", "play_bow": "play-bow", "scratch_ear": "scratch-ear", "shake_off": "shake-off", "sleep": "sleep", "swim": "swim"},
    map=DOG_MAP,
)


def smooth(t):
    return t * t * (3 - 2 * t)


def window(t, a, b):
    return smooth(max(0.0, min(1.0, (t - a) / (b - a))))


def pulse(t, a, peak, b):
    return window(t, a, peak) * (1 - window(t, peak, b))


def rx(deg):
    return Quaternion((1, 0, 0), math.radians(deg))


def lamprey_extra(clip, t):
    if clip == "attack":
        return rx(-12 * pulse(t, 0.0, 0.4, 0.5) + 25 * pulse(t, 0.45, 0.55, 0.85))
    if clip == "hit":
        return rx(-14 * pulse(t, 0.0, 0.25, 1.0))
    if clip == "death":
        return rx(-85 * window(t, 0.0, 0.7))
    return Quaternion()


def flip_inverted(meshes):
    for o in meshes:
        me = o.data
        c = sum((v.co for v in me.vertices), Vector()) / len(me.vertices)
        s = sum(p.normal.dot(p.center - c) * p.area for p in me.polygons) / sum(p.area for p in me.polygons)
        if s < -0.02:
            bpy.context.view_layer.objects.active = o
            bpy.ops.object.select_all(action="DESELECT")
            o.select_set(True)
            bpy.ops.object.mode_set(mode="EDIT")
            bpy.ops.mesh.select_all(action="SELECT")
            bpy.ops.mesh.flip_normals()
            bpy.ops.object.mode_set(mode="OBJECT")


def crow_extra(clip, t):
    if clip == "attack":
        return rx(-25 * pulse(t, 0.3, 0.5, 0.8))
    if clip == "hit":
        return rx(18 * pulse(t, 0.0, 0.25, 1.0))
    return Quaternion()


def wq(obj, pb):
    return (obj.matrix_world @ pb.matrix).to_quaternion()


def wrest(obj, bone):
    return (obj.matrix_world @ bone.matrix_local).to_quaternion()


def depth(b):
    return 0 if b.parent is None else 1 + depth(b.parent)


CROW = dict(
    rotate_z=-90,
    align=Quaternion((0, 0, 1), math.pi),
    scale=1.0,
    ref_action="Idle",
    damp={"tripo::Head_0": 0.5, "tripo::Head_1": 0.5, "tripo::Head_2": 0.5, "bone_16": 0.5, "bone_17": 0.5, "tripo::Spine_4": 0.5, "tripo::Spine_5": 0.5},
    extra=lambda c, t: crow_extra(c, t),
    loc_src="hips",
    loc_dst="tripo::Root",
    clips={"idle": "Idle", "walk": "Walk", "hop": "Hop", "take_off": "Take_Off", "land": "Land", "death": "Death", "attack": "Hop", "hit": "Idle"},
    map={
        "tripo::Root": "hips", "tripo::Spine_0": "spine_0", "tripo::Spine_1": "spine_1", "tripo::Spine_2": "spine_2",
        "tripo::Spine_3": "spine_3", "tripo::Spine_4": "spine_3", "tripo::Spine_5": "spine_3",
        "tripo::Head_0": "head", "tripo::Head_1": "head", "tripo::Head_2": "mouth_upper", "bone_16": "mouth_lower", "bone_17": "mouth_lower",
        "tripo::0_Right_Limb_0": "tail_1", "tripo::0_Right_Limb_1": "tail_2", "tripo::Tail_0": "tail_3", "bone_21": "tail_3", "tripo::0_Right_Limb_2": "tail_tip",
        "tripo::0_Left_Limb_0": "UpperLeg_L", "tripo::0_Left_Limb_1": "LowerLeg_L", "tripo::0_Left_Limb_2": "Foot_L",
        "bone_1": "UpperLeg_R", "bone_2": "LowerLeg_R", "bone_3": "Foot_R",
    },
)


def main():
    kind, tgt_path, src_path, dst = sys.argv[sys.argv.index("--") + 1:][:4]
    cfg = {"lamprey": LAMPREY, "dog": DOG, "crow": CROW}[kind]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=tgt_path)
    tgt = next(o for o in bpy.data.objects if o.type == "ARMATURE")
    tmeshes = [o for o in bpy.data.objects if o.type == "MESH"]
    flip_inverted(tmeshes)
    for a in list(bpy.data.actions):
        bpy.data.actions.remove(a)
    before = set(bpy.data.objects)
    found = {}
    for fn in sorted(os.listdir(src_path)):
        if not fn.endswith(".glb"):
            continue
        n0 = set(bpy.data.actions)
        o0 = set(bpy.data.objects)
        bpy.ops.import_scene.gltf(filepath=os.path.join(src_path, fn))
        new_arm = next(o for o in set(bpy.data.objects) - o0 if o.type == "ARMATURE")
        for a in set(bpy.data.actions) - n0:
            found[fn[:-4]] = (new_arm, a)
            a.name = "src_" + fn[:-4]
    first_src = next(o for o in bpy.data.objects if o.type == "ARMATURE" and o not in before)
    src = first_src
    print("SRC", sorted(found), src.name, flush=True)
    for m in tmeshes:
        m.hide_viewport = True
    if cfg["rotate_z"]:
        rot = Matrix.Rotation(math.radians(cfg["rotate_z"]), 4, "Z")
        for o in tmeshes:
            o.data.transform(rot)
        bpy.context.view_layer.objects.active = tgt
        bpy.ops.object.mode_set(mode="EDIT")
        for eb in tgt.data.edit_bones:
            eb.transform(rot.to_3x3())
        bpy.ops.object.mode_set(mode="OBJECT")
    bpy.context.view_layer.update()
    qa = cfg["align"]
    tw = tgt.matrix_world.to_quaternion()
    order = sorted(tgt.pose.bones, key=lambda pb: depth(pb.bone))
    for pb in order:
        pb.rotation_mode = "QUATERNION"
    src_rest = {b.name: wrest(src, b) for b in src.data.bones}
    if "ref_action" in cfg:
        ref = bpy.data.actions[cfg["ref_action"]]
        src.animation_data_create().action = ref
        bpy.context.scene.frame_set(int(ref.frame_range[0]))
        src_rest = {pb.name: wq(src, pb) for pb in src.pose.bones}
    tgt_rest = {pb.name: wrest(tgt, pb.bone) for pb in order}
    loc_rest = src.matrix_world @ src.data.bones[cfg["loc_src"]].head_local
    for clip, action_name in cfg["clips"].items():
        src, act = found[action_name]
        f0, f1 = int(act.frame_range[0]), int(act.frame_range[1])
        out = bpy.data.actions.new(clip)
        out.use_fake_user = True
        tgt.animation_data_create().action = None
        recorded = []
        for f in range(f0, f1 + 1):
            bpy.context.scene.frame_set(f)
            delta = {}
            for pb in order:
                s = cfg["map"].get(pb.name)
                if s is not None:
                    qd = wq(src, src.pose.bones[s]) @ src_rest[s].inverted()
                    qd = qa @ qd @ qa.inverted()
                    qd = Quaternion().slerp(qd, cfg.get("damp", {}).get(pb.name, 1.0))
                    if "extra" in cfg:
                        qd = cfg["extra"](clip, (f - f0) / max(1, f1 - f0)) @ qd
                else:
                    qd = delta[pb.parent.name] if pb.parent else Quaternion()
                delta[pb.name] = qd
                want = tw.inverted() @ (qd @ tgt_rest[pb.name])
                if pb.parent:
                    pm = pb.parent.matrix
                    head = pm @ (pb.parent.bone.matrix_local.inverted() @ pb.bone.head_local)
                else:
                    head = pb.bone.head_local.copy()
                    if pb.name == cfg["loc_dst"]:
                        moved = src.matrix_world @ src.pose.bones[cfg["loc_src"]].head - loc_rest
                        head = head + tgt.matrix_world.inverted().to_3x3() @ (qa @ moved) * cfg["scale"]
                        head.z = max(head.z, 0.0)
                pb.matrix = Matrix.LocRotScale(head, want, None)
                bpy.context.view_layer.update()
                recorded.append((f - f0 + 1, pb.name, pb.rotation_quaternion.copy(), pb.location.copy()))
        tgt.animation_data.action = out
        for fr, nm, q, loc in recorded:
            pbk = tgt.pose.bones[nm]
            pbk.rotation_quaternion = q
            pbk.location = loc
            pbk.keyframe_insert("rotation_quaternion", frame=fr)
            pbk.keyframe_insert("location", frame=fr)
        tgt.animation_data.action = None
    tgt.animation_data.action = None
    for a in list(bpy.data.actions):
        if a.name not in cfg["clips"]:
            bpy.data.actions.remove(a)
    for m in tmeshes:
        m.hide_viewport = False
    for pb in tgt.pose.bones:
        pb.rotation_quaternion = (1, 0, 0, 0)
        pb.location = (0, 0, 0)
    for o in list(bpy.data.objects):
        if o not in [tgt] + tmeshes:
            bpy.data.objects.remove(o)
    bpy.ops.object.select_all(action="DESELECT")
    for o in [tgt] + tmeshes:
        o.select_set(True)
    bpy.ops.export_scene.fbx(
        filepath=dst, use_selection=True, object_types={"MESH", "ARMATURE"}, add_leaf_bones=False,
        bake_anim=True, bake_anim_use_all_actions=True, bake_anim_use_nla_strips=False,
        bake_anim_simplify_factor=0.0, mesh_smooth_type="FACE", path_mode="STRIP", embed_textures=False,
    )
    print("OK", [a.name for a in bpy.data.actions])


main()
