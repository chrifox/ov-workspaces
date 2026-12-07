import bpy, sys
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=sys.argv[-1])
arm=next(o for o in bpy.data.objects if o.type=='ARMATURE')
print("V armscale",tuple(round(x,3) for x in arm.scale),"rot",tuple(round(x,2) for x in arm.rotation_euler))
acts=[a.name for a in bpy.data.actions]; print("V actions",acts)
def bb():
    dg=bpy.context.evaluated_depsgraph_get(); lo=Vector((1e9,)*3); hi=Vector((-1e9,)*3)
    for o in bpy.data.objects:
        if o.type=='MESH':
            e=o.evaluated_get(dg); me=e.to_mesh()
            for v in me.vertices:
                w=o.matrix_world@v.co
                for i in range(3): lo[i]=min(lo[i],w[i]); hi[i]=max(hi[i],w[i])
    return [round(x,2) for x in lo],[round(x,2) for x in hi]
for n in ['Idle','Walk','Gallop','Death']:
    a=next((a for a in bpy.data.actions if a.name.endswith(n)),None)
    if not a: continue
    arm.animation_data_create().action=a
    for fr in (int(a.frame_range[0]),int(a.frame_range[1])):
        bpy.context.scene.frame_set(fr); print("V",n,fr,bb())
