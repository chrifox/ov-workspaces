import sys
a_0=sys.argv[sys.argv.index("--")+1:]; who_,out_,want=a_0[0],a_0[1],[int(x) for x in a_0[2].split(",")] if "," in a_0[2] else None
zz_=(float(a_0[6]) if len(a_0)>6 else .24) if len(a_0)>5 else 0; xx_=float(a_0[7]) if len(a_0)>7 else 0; views=[(v.split(":")[0],float(v.split(":")[1])) for v in a_0[3].split(",")]; RX,RY,SMP=[int(x) for x in a_0[4].split("x")]
_src=open("B:/Users/confo/lumb-hair/dressed.py").read(); _src=_src.replace("def setco(","POSED={}\ndef setco(").replace("jobs.append((x,posed(x,W)))","jobs.append((x,posed(x,W))); RESTW[x.name]=W").replace("jobs.append((x,posed(x,np.array([x.matrix_world@v.co for v in x.data.vertices]))))","RESTW[x.name]=np.array([x.matrix_world@v.co for v in x.data.vertices]); jobs.append((x,posed(x,RESTW[x.name])))").replace("jobs=[]","jobs=[]; RESTW={}")
import re
_orig=open
_gv=open("B:/Users/confo/lumb-hair/gearview.py").read().replace('src=open("B:/Users/confo/lumb-hair/dressed.py").read()','src=_src').replace('"still" in sys.argv','False'); exec(_gv)
AN=np.load("B:/Users/confo/lumb-hair/gear/%s_anim.npy"%who_,mmap_mode="r"); BA=np.load("B:/Users/confo/lumb-hair/gear/%s_braidanim.npy"%who_,mmap_mode="r"); frs=np.load("B:/Users/confo/lumb-hair/gear/%s_frs.npy"%who_); MM=np.load(R+"skin.npz")["mats"]; PLA=np.load(R+"played.npz")["positions"]; BO=m["body"]; VR=m["vest"]
bpy.data.objects["br"].data.vertices.foreach_set("co",np.zeros(3*len(BA[0]),np.float32)) if False else None
cv_=set(np.load(R+"covered_safe.npz")["covered"].tolist()); bm=bmesh.new(); bm.from_mesh(bodyo.data); bmesh.ops.delete(bm,geom=[f for f in bm.faces if all(v.index in cv_ for v in f.verts)],context="FACES_ONLY"); bm.to_mesh(bodyo.data); bm.free()
sk_=[]
for x in list(objs)+[e[1] for e in extra]:
    if x is bodyo or x.hide_render: continue
    P=RESTW[x.name]*sc_+off; gi={g.index:g.name for g in x.vertex_groups}; Wm=np.zeros((len(P),len(names)),np.float32)
    nn=len(x.data.vertices)
    if nn!=len(P): KE=None; 
    for v in x.data.vertices:
        for g in v.groups:
            if gi[g.group] in names: Wm[v.index,names.index(gi[g.group])]+=g.weight
    if nn!=len(P): 
        continue
    us=np.where(Wm.any(0))[0]; Wm=Wm[:,us]/np.maximum(Wm.sum(1),1e-6)[:,None]; sk_.append((x,np.c_[P,np.ones(len(P))],Wm,us))
HM=np.load("B:/Users/confo/lumb-hair/gear/hems_%s.npz"%who_)
for k in("wrap","rope"):
    HV_=HM[k+"_V"]; me=bpy.data.meshes.new("hem"+k); me.from_pydata(HV_.tolist(),[],[tuple(int(i) for i in f if i>=0) for f in HM[k+"_F"]]); ul=me.uv_layers.new(); li=np.zeros(len(me.loops),int); me.loops.foreach_get("vertex_index",li); ul.data.foreach_set("uv",HM[k+"_UV"][li].astype(np.float32).ravel()); ca=me.color_attributes.new("Col","FLOAT_COLOR","POINT"); ca.data.foreach_set("color",np.c_[np.clip(HM[k+"_col"],0,1),np.ones(len(HV_))].astype(np.float32).ravel())
    q=bmesh.new(); q.from_mesh(me); bmesh.ops.recalc_face_normals(q,faces=q.faces); q.to_mesh(me); q.free(); me.shade_smooth(); me.materials.append(gmat(k)); ob=bpy.data.objects.new("hem"+k,me); s.collection.objects.link(ob); wi=[names.index(str(n)) for n in HM["names"]]; sk_.append((ob,np.c_[HV_,np.ones(len(HV_))],HM[k+"_W"].astype(np.float32),np.array(wi)))
print("INFO skinned parts",len(sk_),"of",len(objs)+len(extra)-1,"frames",len(frs))
w=bpy.data.worlds.new("w"); s.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.36,.36,.36,1); w.node_tree.nodes["Background"].inputs[1].default_value=.75
rig=bpy.data.objects.new("rig",None); s.collection.objects.link(rig); cam=bpy.data.objects.new("cr",None); s.collection.objects.link(cam)
def aim(ob,loc,to,p): ob.location=loc; ob.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat("-Z","Y").to_euler(); ob.parent=p; s.collection.objects.link(ob)
for loc,e,z in(((-2,-2.4,2.6),120,1.6),((2.2,-1.8,1.6),45,2),((0,2.4,2.4),80,2)): l=bpy.data.lights.new("L","AREA"); l.energy,l.size=e,z; aim(bpy.data.objects.new("L",l),loc,(0,0,1),cam)
cd=bpy.data.cameras.new("c"); cd.type="ORTHO"; cd.sensor_fit="VERTICAL"; cd.ortho_scale=float(a_0[5]) if len(a_0)>5 else 1.95; co=bpy.data.objects.new("c",cd); aim(co,(xx_,-5,1.15+zz_),(xx_,0,.93+zz_),cam); s.camera=co
s.render.engine="BLENDER_EEVEE"; s.eevee.taa_render_samples=SMP; s.view_settings.view_transform="Standard"; s.render.resolution_x=RX; s.render.resolution_y=RY; s.render.image_settings.file_format="JPEG"; s.render.image_settings.quality=93
def sc_co(ob,Y): ob.data.vertices.foreach_set("co",np.ascontiguousarray(Y,np.float32).ravel()); ob.data.update()
rx=m["vest_rest"][:,0]; idx=want or range(*[int(q) for q in a_0[2].split(":")]); yaw0=None; ts=[o_ for o_ in s.objects if o_.name.startswith(("Vest","Trousers"))]
import time; t0=time.time()
for i in idx:
    fr=int(frs[i]); sc_co(bodyo,BO[fr]) if len(BO[fr])==len(bodyo.data.vertices) else None
    for x,P,Wm,us in sk_: sc_co(x,np.einsum("vb,bij,vj->vi",Wm,MM[fr][us],P,optimize=True))
    pl_=PLA[fr]; sc_co([q for q in ts if q.name.startswith("Vest")][0],pl_[:nv]); sc_co([q for q in ts if q.name.startswith("Tr")][0],pl_[nv:]); sc_co(bpy.data.objects["br"],BA[i])
    for ob,ix in gobs.values(): sc_co(ob,AN[i][ix])
    c=GP["C"]; ctr=pl_[:nv].mean(0)
    cam.location=(ctr[0],ctr[1],0)
    for n,a in views: cam.rotation_euler=(0,0,GP["yaw"]*(1 if lab_[fr]=="x" else 0)+math.radians(a)) if False else (0,0,math.radians(a)); s.render.filepath=out_+"%s_%s_%03d.jpg"%(who_,n,i); bpy.ops.render.render(write_still=True)
print("INFO sec per picture",round((time.time()-t0)/len(list(idx))/len(views),2))
