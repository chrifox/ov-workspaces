import bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath="Assets/Art/Player/Mesh2MotionAnimations.fbx")
a = [o for o in bpy.data.objects if o.type == "ARMATURE"]
print("ARMS", [(o.name, len(o.data.bones), o.data.bones[0].name) for o in a])
print("ACTIONS", [(x.name, tuple(round(v) for v in x.frame_range)) for x in bpy.data.actions])
