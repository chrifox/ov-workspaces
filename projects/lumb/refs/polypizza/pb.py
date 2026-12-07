import bpy,sys
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
p=sys.argv[-1]
bpy.ops.import_scene.gltf(filepath=p) if p.endswith('glb') else bpy.ops.import_scene.fbx(filepath=p)
for o in bpy.data.objects:
    print("O",o.name,o.type,tuple(round(x,2) for x in o.dimensions),tuple(round(x,2) for x in o.scale))
    if o.type=='MESH':
        print("M",len(o.data.polygons),[m.name if m else None for m in o.data.materials],[ (m.diffuse_color[:]) for m in o.data.materials if m], [a.name for a in o.data.attributes], len(o.data.uv_layers))
for a in bpy.data.actions: print("A",a.name,[round(x) for x in a.frame_range])
ar=[o for o in bpy.data.objects if o.type=='ARMATURE']
if ar: print("BONES",[b.name for b in ar[0].data.bones][:40])
