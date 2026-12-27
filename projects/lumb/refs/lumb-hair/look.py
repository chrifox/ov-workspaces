import bpy,sys,math
from mathutils import Vector
a=sys.argv[sys.argv.index("--")+1:]; fbx,tex,out=a[:3]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=fbx)
for o in bpy.data.objects:
    print("INFO",o.type,o.name,[round(v,3) for v in o.dimensions],[m.name for m in getattr(o.data,"materials",[]) if m] if o.type=="MESH" else "",len(o.data.vertices) if o.type=="MESH" else "")
arm=[o for o in bpy.data.objects if o.type=="ARMATURE"][0]
for b in arm.data.bones:
    if any(k in b.name for k in("Head","Neck","Spine2")): print("INFO bone",b.name,[round(v,3) for v in arm.matrix_world@b.head_local],[round(v,3) for v in arm.matrix_world@b.tail_local])
for m in bpy.data.materials: 
    print("INFO mat",m.name)
    m.use_nodes=True; n=m.node_tree; p=[x for x in n.nodes if x.type=="BSDF_PRINCIPLED"]
    if not p: continue
    p=p[0]; k="head_albedo" if "ead" in m.name else "albedo" if "ody" in m.name else None
    if k:
        i=n.nodes.new("ShaderNodeTexImage"); i.image=bpy.data.images.load(tex+k+".png"); n.links.new(i.outputs[0],p.inputs["Base Color"]); p.inputs["Roughness"].default_value=.7
h=arm.matrix_world@[b for b in arm.data.bones if b.name.endswith("Head")][0].head_local
s=bpy.context.scene; w=bpy.data.worlds.new("w"); s.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.35,.37,.4,1)
def sun(r,e):
    l=bpy.data.lights.new("s","SUN"); l.energy=e; o=bpy.data.objects.new("s",l); o.rotation_euler=[math.radians(x) for x in r]; s.collection.objects.link(o)
sun((50,0,30),3); sun((55,0,200),2)
c=bpy.data.cameras.new("c"); c.type="ORTHO"; c.ortho_scale=.5; co=bpy.data.objects.new("c",c); s.collection.objects.link(co); s.camera=co
s.render.engine="CYCLES"; s.cycles.samples=16; s.cycles.use_denoising=False; s.render.resolution_x=s.render.resolution_y=640; s.view_settings.view_transform="Standard"
T=h+Vector((0,0,.05))
for n,d in(("front",(0,-1,0)),("side",(1,0,0)),("back",(0,1,0))):
    d=Vector(d); co.location=T+d*2; co.rotation_euler=(-d).to_track_quat("-Z","Y").to_euler(); s.render.filepath=out+n+".png"; bpy.ops.render.render(write_still=True)
