import math

import bpy
from mathutils import Matrix, Quaternion, Vector

AXES = {"x": Vector((1, 0, 0)), "y": Vector((0, 1, 0)), "z": Vector((0, 0, 1))}


def make_armature(name, spec):
    arm = bpy.data.armatures.new(name)
    obj = bpy.data.objects.new(name, arm)
    bpy.context.scene.collection.objects.link(obj)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.object.mode_set(mode="EDIT")
    for n, (_, head, tail) in spec.items():
        b = arm.edit_bones.new(n)
        b.head = head
        b.tail = tail
    for n, (parent, _, _) in spec.items():
        if parent:
            arm.edit_bones[n].parent = arm.edit_bones[parent]
    bpy.ops.object.mode_set(mode="OBJECT")
    return obj


def seg_dist(p, a, b):
    ab = b - a
    t = max(0.0, min(1.0, (p - a).dot(ab) / max(ab.length_squared, 1e-9)))
    return (p - (a + ab * t)).length


def skin(obj, arm, spec):
    keys = obj.data.shape_keys
    pts = [k.co.copy() for k in keys.key_blocks["Basis"].data] if keys else [v.co.copy() for v in obj.data.vertices]
    segs = {n: (Vector(h), Vector(t)) for n, (_, h, t) in spec.items()}
    groups = {n: obj.vertex_groups.new(name=n) for n in spec}
    for i, p in enumerate(pts):
        near = sorted((seg_dist(p, a, b), n) for n, (a, b) in segs.items())[:2]
        ws = [1.0 / (d + 0.02) ** 3 for d, _ in near]
        total = sum(ws)
        for (_, n), w in zip(near, ws):
            groups[n].add([i], w / total, "REPLACE")
    obj.parent = arm
    mod = obj.modifiers.new("Armature", "ARMATURE")
    mod.object = arm


def world_quat(rots):
    q = Quaternion()
    for axis, deg in rots:
        q = Quaternion(AXES[axis], math.radians(deg)) @ q
    return q


def pose_clip(arm, name, frames, fn):
    act = bpy.data.actions.new(name)
    act.use_fake_user = True
    arm.animation_data_create().action = act
    for pb in arm.pose.bones:
        pb.rotation_mode = "QUATERNION"
    for f in range(frames + 1):
        pose = fn(f / frames)
        for pb in arm.pose.bones:
            m = pb.bone.matrix_local.to_3x3()
            spec = pose.get(pb.name, {})
            q = world_quat(spec.get("rot", ()))
            pb.rotation_quaternion = (m.inverted() @ q.to_matrix() @ m).to_quaternion()
            pb.location = m.inverted() @ Vector(spec.get("loc", (0, 0, 0)))
            pb.keyframe_insert("rotation_quaternion", frame=1 + f)
            pb.keyframe_insert("location", frame=1 + f)
    bpy.context.scene.frame_start = 1
    bpy.context.scene.frame_end = 1 + frames
    return act


def pose_at(arm, name, t):
    act = bpy.data.actions[name]
    arm.animation_data.action = act
    bpy.context.scene.frame_set(int(round(1 + t * (act.frame_range[1] - 1))))


def smooth(t):
    return t * t * (3 - 2 * t)


def window(t, a, b):
    return smooth(max(0.0, min(1.0, (t - a) / (b - a))))


def pulse(t, a, peak, b):
    return window(t, a, peak) * (1 - window(t, peak, b))


def export_rigged(path, objs):
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        o.select_set(True)
    bpy.ops.export_scene.fbx(
        filepath=path,
        use_selection=True,
        object_types={"MESH", "ARMATURE"},
        add_leaf_bones=False,
        bake_anim=True,
        bake_anim_use_all_actions=True,
        bake_anim_use_nla_strips=False,
        bake_anim_simplify_factor=0.0,
        bake_anim_step=1.0,
        mesh_smooth_type="FACE",
        path_mode="STRIP",
    )
