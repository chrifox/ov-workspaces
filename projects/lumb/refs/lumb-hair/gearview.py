import sys,pickle,numpy as np
src=open("B:/Users/confo/lumb-hair/dressed.py").read(); GP=pickle.load(open("B:/Users/confo/lumb-hair/gear/%s_parts.pkl"%sys.argv[sys.argv.index("--")+1],"rb"))
gw=lambda P:P@GP["Q"]+GP["C"]
src=src.replace("tu=BVHTree.FromPolygons([Vector(q) for q in pl[:nv].astype(float)],[tuple(map(int,f)) for f in o[\"tris\"][c0==0]])","""_v=[Vector(q) for q in pl[:nv].astype(float)]; _f=[tuple(map(int,f)) for f in o["tris"][c0==0]]
for p_ in GP["parts"]:
    if p_["bone"]=="strap": k_=len(_v); _v+=[Vector(q) for q in gw(p_["V"])]; _f+=[tuple(i+k_ for i in f) for f in p_["F"]]
tu=BVHTree.FromPolygons(_v,_f)""")
a_=(.42,.13,.055) if "elias" in sys.argv else (.055,.19,.29)
cut=src.index("w=bpy.data.worlds"); head,tail=src[:cut],src[cut:]
exec(head)
def gmat(k):
    a=bpy.data.materials.new("g_"+k); a.use_nodes=True; t=a.node_tree; p=t.nodes["Principled BSDF"]; vc=t.nodes.new("ShaderNodeVertexColor"); vc.layer_name="Col"; tex=dict(leather="leather",wrap="wrap",rope="rope",wool="linen").get(k); p.inputs["Roughness"].default_value=dict(leather=.62,iron=.42,plain=.5).get(k,.92)
    if k=="iron": p.inputs["Metallic"].default_value=.7
    if not tex: t.links.new(vc.outputs[0],p.inputs["Base Color"]); return a
    uv=t.nodes.new("ShaderNodeUVMap"); mp=t.nodes.new("ShaderNodeMapping"); q=dict(leather=4,wrap=9,rope=12,wool=9)[k]; mp.inputs["Scale"].default_value=(q,q,q); t.links.new(uv.outputs[0],mp.inputs[0])
    i=t.nodes.new("ShaderNodeTexImage"); i.image=bpy.data.images.load(F+tex+"_albedo.png"); im=np.array(i.image.pixels[:4*200000]).reshape(-1,4)[:,:3].mean(); t.links.new(mp.outputs[0],i.inputs[0]); bw=t.nodes.new("ShaderNodeRGBToBW"); t.links.new(i.outputs[0],bw.inputs[0]); mu=t.nodes.new("ShaderNodeMath"); mu.operation="DIVIDE"; mu.inputs[1].default_value=max(float(im**2.2),.01); t.links.new(bw.outputs[0],mu.inputs[0]); mc=t.nodes.new("ShaderNodeMath"); mc.operation="POWER"; mc.inputs[1].default_value=.7; t.links.new(mu.outputs[0],mc.inputs[0])
    vm=t.nodes.new("ShaderNodeVectorMath"); vm.operation="SCALE"; t.links.new(vc.outputs[0],vm.inputs[0]); t.links.new(mc.outputs[0],vm.inputs["Scale"]); t.links.new(vm.outputs[0],p.inputs["Base Color"])
    ni=t.nodes.new("ShaderNodeTexImage"); ni.image=bpy.data.images.load(F+tex+"_normal.png"); ni.image.colorspace_settings.name="Non-Color"; t.links.new(mp.outputs[0],ni.inputs[0]); nm=t.nodes.new("ShaderNodeNormalMap"); t.links.new(ni.outputs[0],nm.inputs["Color"]); t.links.new(nm.outputs[0],p.inputs["Normal"]); return a
gobs={}
for k in sorted({p["mat"] for p in GP["parts"]}):
    vs=[];fs=[];uv=[];col=[];ix=[]
    for j,p in enumerate(GP["parts"]):
        if p["mat"]!=k: continue
        fs+=[tuple(i+len(vs) for i in f) for f in p["F"]]; vs+=gw(p["V"]).tolist(); uv+=p["UV"].tolist(); col+=np.clip(p["col"],0,1).tolist(); ix+=range(GP["off"][j],GP["off"][j+1])
    me=bpy.data.meshes.new(k); me.from_pydata(vs,[],fs); ul=me.uv_layers.new(); li=np.zeros(len(me.loops),int); me.loops.foreach_get("vertex_index",li); ul.data.foreach_set("uv",np.array(uv)[li].astype(np.float32).ravel()); ca=me.color_attributes.new("Col","FLOAT_COLOR","POINT"); ca.data.foreach_set("color",np.c_[np.array(col),np.ones(len(col))].astype(np.float32).ravel())
    import bmesh as bz; q=bz.new(); q.from_mesh(me); 
    if k!="leather" or 1: bz.ops.recalc_face_normals(q,faces=q.faces)
    q.to_mesh(me); q.free(); me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(55)); me.materials.append(gmat(k)); ob=bpy.data.objects.new("g_"+k,me); s.collection.objects.link(ob); gobs[k]=(ob,np.array(ix))
for x in extra:       # wraps take the accent colour
    if x[0]=="StarterWraps":
        for k in range(len(x[1].data.materials)): x[1].data.materials[k]=fabric("acc%d"%k,"wrap",[min(1,(c*1.7)**(1/2.2)) for c in a_])
if "still" in sys.argv: exec(tail)
