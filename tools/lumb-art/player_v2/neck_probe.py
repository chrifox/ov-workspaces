"""Neck-to-head lean probe. Usage: blender -b --python neck_probe.py -- <fbx> [action-substring ...]
Lean = atan2(head.z-neck.z, head.y-neck.y) mirrored from NeckPosture: forward angle of neck->head from vertical, in the armature's own frame (forward = -Y in Blender after FBX import is checked by printing both)."""
import sys, math, bpy
args = sys.argv[sys.argv.index("--") + 1:]
fbx = args[0]; subs = [s.lower() for s in args[1:]]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=fbx)
arms = [o for o in bpy.data.objects if o.type == "ARMATURE"]
for arm in arms:
    names = [b.name for b in arm.data.bones]
    nk = next((n for n in names if n.endswith("Neck")), None); hd = next((n for n in names if n.endswith("Head")), None)
    print("ARM", arm.name, len(names), "neck", nk, "head", hd)
    if not nk or not hd: continue
    inv = arm.matrix_world.inverted()

    def lean():
        n = inv @ (arm.matrix_world @ arm.pose.bones[nk].head)
        h = inv @ (arm.matrix_world @ arm.pose.bones[hd].head)
        d = h - n
        return d, math.degrees(math.atan2(d.y, d.z)), math.degrees(math.atan2(-d.y, d.z))

    arm.animation_data_create()
    arm.animation_data.action = None
    bpy.context.view_layer.update()
    for pb in arm.pose.bones: pb.location = (0, 0, 0); pb.rotation_quaternion = (1, 0, 0, 0); pb.rotation_euler = (0, 0, 0)
    bpy.context.view_layer.update()
    d, a, b = lean()
    print("REST", arm.name, "d=(%.3f %.3f %.3f)" % tuple(d), "lean(+y fwd) %.1f lean(-y fwd) %.1f" % (a, b))
    for act in bpy.data.actions:
        if subs and not any(s in act.name.lower() for s in subs): continue
        arm.animation_data.action = act
        f0, f1 = int(act.frame_range[0]), int(act.frame_range[1])
        vals = []
        for f in range(f0, f1 + 1, max(1, (f1 - f0) // 12)):
            bpy.context.scene.frame_set(f); bpy.context.view_layer.update()
            vals.append(lean()[2])
        print("CLIP", act.name, f0, f1, "lean(-y fwd) min %.1f max %.1f mean %.1f" % (min(vals), max(vals), sum(vals) / len(vals)))
