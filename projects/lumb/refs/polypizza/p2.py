import bpy,sys
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=sys.argv[-1])
for o in bpy.data.objects:
    if o.type=='MESH': print("H",o.name,o.parent_type,o.parent_bone,[m.type for m in o.modifiers],len(o.vertex_groups),tuple(round(x,3) for x in o.scale))
