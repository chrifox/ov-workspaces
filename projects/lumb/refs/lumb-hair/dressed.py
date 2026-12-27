import bpy,sys,math,numpy as np
from mathutils import Vector
who,out=sys.argv[sys.argv.index("--")+1:][:2]; fr=100
R="B:/Users/confo/nedo-vest-trial/"+dict(elias="game2",alma="alma_game")[who]+"/data/"; A="B:/Users/confo/repos/lumb/Assets/"; fem=who=="alma"
m=np.load(R+"motion.npz"); o=np.load(R+"mesh_outfit.npz"); pl=np.load(R+"played.npz")["positions"][fr]; sk=np.load(R+"skin.npz")["mats"][fr].astype(float); names=[str(x) for x in np.load(R+"bones.npz")["names"]]; sc_=float(m["scale"]); rest=m["body_rest"]
bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
bpy.ops.import_scene.fbx(filepath=A+"Art/Player/Player%s.fbx"%("Female" if fem else "Male")); objs=[x for x in bpy.data.objects if x.type=="MESH"]; bodyo=[x for x in objs if x.name.endswith("_Mesh")][0]
W0=np.array([bodyo.matrix_world@v.co for v in bodyo.data.vertices]); off=(rest-W0*sc_).mean(0); print("INFO rest fit err",np.abs(W0*sc_+off-rest).max().round(5),"offset",off.round(4))
def posed(o_,W):
    P=W*sc_+off; Y=np.zeros_like(P); tw=np.zeros(len(P)); gi={g.index:g.name for g in o_.vertex_groups}; lost=set()
    for v in o_.data.vertices:
        for g in v.groups:
            n=gi[g.group]
            if g.weight<=0: continue
            if n not in names: lost.add(n); continue
            M=sk[names.index(n)]; Y[v.index]+=g.weight*(M[:,:3]@P[v.index]+M[:,3]); tw[v.index]+=g.weight
    if lost: print("INFO bones not on rig",o_.name,list(lost)[:5])
    return Y/np.maximum(tw,1e-6)[:,None]
def setco(o_,Y):
    if o_.data.shape_keys: o_.shape_key_clear()
    o_.modifiers.clear(); o_.parent=None; o_.matrix_world.identity(); o_.data.vertices.foreach_set("co",np.ascontiguousarray(Y,np.float32).ravel()); o_.data.update()
extra=[]
for g in("StarterWraps","StarterBoots"):
    before=set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=A+"Resources/Clothing/%s%s.fbx"%(g,"_Female" if fem else "")); extra+=[(g,x) for x in bpy.data.objects if x not in before and x.type=="MESH"]
jobs=[]
for x in objs:
    if x is bodyo: jobs.append((x,m["body"][fr])); continue
    jobs.append((x,posed(x,np.array([x.matrix_world@v.co for v in x.data.vertices]))))
for g,x in extra:
    W=np.array([x.matrix_world@v.co for v in x.data.vertices]); h=np.ptp(W[:,0]); print("INFO",g,x.name,len(W),W.min(0).round(3),W.max(0).round(3),[q.name for q in x.data.materials]); jobs.append((x,posed(x,W)))
hd=sk[names.index("mixamorig:Head")]; b=np.load("B:/Users/confo/lumb-hair/out/%s_braid.npz"%who); BV=b["V"]*sc_+off; HV=BV@hd[:,:3].T+hd[:,3]

for g,x in extra:
    if g=="StarterBoots":
        import bmesh; bm=bmesh.new(); bm.from_mesh(x.data); top=.232*1.88/sc_*1.0; mw=x.matrix_world.copy(); bmesh.ops.delete(bm,geom=[f for f in bm.faces if (mw@f.calc_center_median()).z>top],context="FACES_ONLY"); bm.to_mesh(x.data); bm.free()
sp=sk[names.index("mixamorig:Spine2")]
for x,Y in jobs: setco(x,Y)
import bmesh
hs=set(b["hide"].tolist())|set(np.setdiff1d(np.arange(len(rest)),[]).tolist()[:0]); bm=bmesh.new(); bm.from_mesh(bodyo.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if all(v.index in hs for v in f.verts)],context="FACES_ONLY"); bm.to_mesh(bodyo.data); bm.free()
def mat(n,col=None,img=None,rough=.8,alpha=1):
    a=bpy.data.materials.new(n); a.use_nodes=True; t=a.node_tree; p=t.nodes["Principled BSDF"]; p.inputs["Roughness"].default_value=rough
    if col: p.inputs["Base Color"].default_value=(*col,1)
    if img: i=t.nodes.new("ShaderNodeTexImage"); i.image=bpy.data.images.load(img); t.links.new(i.outputs[0],p.inputs["Base Color"])
    p.inputs["Alpha"].default_value=alpha; return a
T=A+"Art/Player/%s"%("Female/female_" if fem else "Male/male_")
for x in objs:
    for k,mm in enumerate(x.data.materials):
        n=mm.name
        x.data.materials[k]=mat(n,img=T+"head_albedo.png" if n.endswith("_Head") else T+"albedo.png") if n.startswith("Player") else mat(n,(.05,.04,.03)) if "Lash" in n else mat(n,img=T+"eye.png",rough=.3) if "Iris" in n else mat(n,(1,1,1),alpha=0) if "Cornea" in n else mat(n,(.35,.22,.16)) if "Lid" in n else mm
    if "Cornea" in x.name: x.hide_render=True
F=A+"Resources/Clothing/Fabrics/"
def fabric(n,f,tint):
    a=mat(n,img=F+f+"_albedo.png",rough=.95); t=a.node_tree; p=t.nodes["Principled BSDF"]; i=[q for q in t.nodes if q.type=="TEX_IMAGE"][0]; mx=t.nodes.new("ShaderNodeMix"); mx.data_type="RGBA"; mx.blend_type="MULTIPLY"; mx.inputs[0].default_value=1; mx.inputs[7].default_value=(*[c**2.2 for c in tint],1); t.links.new(i.outputs[0],mx.inputs[6]); t.links.new(mx.outputs[2],p.inputs["Base Color"])
    nm=t.nodes.new("ShaderNodeNormalMap"); ni=t.nodes.new("ShaderNodeTexImage"); ni.image=bpy.data.images.load(F+f+"_normal.png"); ni.image.colorspace_settings.name="Non-Color"; t.links.new(ni.outputs[0],nm.inputs["Color"]); t.links.new(nm.outputs[0],p.inputs["Normal"]); return a
look=dict(StarterWraps=[("wrap",(.55,.48,.34))],StarterBoots=[("leather",(.3,.22,.16)),("rope",(.55,.44,.3)),("wrap",(.62,.55,.4))])
for g,x in extra:
    for k in range(len(x.data.materials)): f,t=look[g][min(k,len(look[g])-1)]; x.data.materials[k]=fabric(g+str(k),f,t)
sys.path.insert(0,"B:/Users/confo/lumb-hair"); src=open("B:/Users/confo/nedo-vest-trial/scripts/render_fit.py").read(); sc=s; TEX=F+"linen_albedo.png"; exec(src[src.index("def linen("):src.index("def mesh(")]); exec(src[src.index("def mesh("):src.index("body = np.load")])
nv=int((o["comp"]==0).sum()); c0=o["comp"][o["tris"][:,0]]
for n,co,fs,rs,col in(("Vest",pl[:nv],o["tris"][c0==0],o["rest"][:nv],((.050,.031,.018),(.20,.135,.085))),("Trousers",pl[nv:],o["tris"][c0==1]-nv,o["rest"][nv:],((.022,.015,.010),(.095,.066,.045)))):
    ob=mesh(n,co,fs,linen(n,*col)); ob.data.attributes.new("rest","FLOAT_VECTOR","POINT").data.foreach_set("vector",np.ascontiguousarray(rs,np.float32).ravel()); q=ob.modifiers.new("T","SOLIDIFY"); q.thickness,q.offset=.004,1.
cov=set(np.load(R+"body_under.npz")["covered"].tolist()); un=np.load(R+"body_under.npz")["body"][fr]
bodyo.data.vertices.foreach_set("co",np.ascontiguousarray(un,np.float32).ravel()) if len(un)==len(bodyo.data.vertices) else print("INFO body count changed",len(un),len(bodyo.data.vertices)); bodyo.data.update()
from mathutils.bvhtree import BVHTree
tu=BVHTree.FromPolygons([Vector(q) for q in pl[:nv].astype(float)],[tuple(map(int,f)) for f in o["tris"][c0==0]])
v_=m["vest"][fr]; rx_=m["vest_rest"][:,0]; d_=v_[rx_>.15].mean(0)-v_[rx_<-.15].mean(0); y_=math.atan2(d_[1],d_[0]); bk=np.array([-math.sin(y_),math.cos(y_),0.])
zb=np.linspace(HV[:,2].max(),HV[:,2].min(),60); need=np.zeros(60)
for i_,z_ in enumerate(zb):
    k_=np.abs(HV[:,2]-z_)<.012
    if not k_.any(): continue
    c_=HV[k_].mean(0); r_=tu.ray_cast(Vector(c_+bk*.4),Vector(-bk))[0]
    if r_: need[i_]=max(0,(np.array(r_)-c_)@bk+.004+.019)
print("INFO braid must move out by cm, by height",[(round(z_,2),round(n_*100,1)) for z_,n_ in zip(zb,need)][::8])
need=np.maximum.accumulate(need); n0=int(np.argmax(need>0)) if need.max()>0 else 0; pre=np.zeros(60); 
if need.max()>0: ramp=np.interp(np.arange(60),[max(n0-14,0),n0+4],[0,1]); need=np.maximum(need,need.max()*ramp); need[:max(n0-14,0)]=0
for _ in range(20): need=np.convolve(np.pad(need,1,mode="edge"),[.25,.5,.25],"valid")
HV=HV+np.interp(-HV[:,2],-zb,need)[:,None]*bk
me=bpy.data.meshes.new("br"); me.from_pydata(HV.tolist(),[],b["F"].tolist()); ul=me.uv_layers.new(); 
for l in me.loops: u,v=b["UV"][l.vertex_index]; ul.data[l.index].uv=(u,1-v)
me.shade_smooth(); me.materials.append(mat("br",img="B:/Users/confo/lumb-hair/out/%s_braid_albedo.png"%who)); s.collection.objects.link(bpy.data.objects.new("br",me))
for x in bpy.data.objects:
    if x.type=="ARMATURE": x.hide_render=True
v=m["vest"][fr]; rx=m["vest_rest"][:,0]; d=v[rx>.15].mean(0)-v[rx<-.15].mean(0); yaw=math.atan2(d[1],d[0]); c=v.mean(0); print("INFO yaw",round(math.degrees(yaw),1),"braid tip",HV[HV[:,2].argmin()].round(3))
w=bpy.data.worlds.new("w"); s.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.42,.42,.42,1); w.node_tree.nodes["Background"].inputs[1].default_value=.9
rig=bpy.data.objects.new("rig",None); s.collection.objects.link(rig); rig.location=(c[0],c[1],0)
def aim(ob,loc,to): ob.location=loc; ob.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); ob.parent=rig; s.collection.objects.link(ob)
for loc,e,z in(((-2,-2.4,2.6),110,2),((2.2,-1.8,1.6),60,2),((0,2.4,2.4),70,2)): l=bpy.data.lights.new("L","AREA"); l.energy,l.size=e,z; aim(bpy.data.objects.new("L",l),loc,(0,0,1))
cd=bpy.data.cameras.new("c"); cd.type="ORTHO"; cd.ortho_scale=1.98; co=bpy.data.objects.new("c",cd); aim(co,(0,-5,.92),(0,0,.92)); s.camera=co
s.render.engine="BLENDER_EEVEE"; s.eevee.taa_render_samples=48; s.view_settings.view_transform="Standard"; s.render.resolution_x=800; s.render.resolution_y=1400; s.render.film_transparent=False; cd.sensor_fit="VERTICAL"
for n,a in(("front",0),("right",-90),("back",180)):
    rig.rotation_euler=(0,0,yaw+math.radians(a)); s.render.filepath=out+who+"_"+n+".png"; bpy.ops.render.render(write_still=True)
