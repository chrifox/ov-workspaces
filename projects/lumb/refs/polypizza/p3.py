import bpy,sys
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=sys.argv[-1])
o=[o for o in bpy.data.objects if o.type=='MESH'][0]
a=[o for o in bpy.data.objects if o.type=='ARMATURE'][0]
h=a.data.bones['Head']; print("R head_head_world",tuple(round(x,2) for x in (a.matrix_world@h.head_local)), "arm rot",tuple(round(x,2) for x in a.rotation_euler))
