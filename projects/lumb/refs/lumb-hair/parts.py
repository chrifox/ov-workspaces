import bpy,sys,numpy as np
from mathutils import Vector
fbx,name=sys.argv[sys.argv.index("--")+1:]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=fbx)
o=[x for x in bpy.data.objects if x.name.endswith("_Mesh")][0]; me=o.data; M=o.matrix_world; V=np.array([M@v.co for v in me.vertices])
hi=[i for i,m in enumerate(me.materials) if m.name.endswith("_Head")][0]; F=[tuple(p.vertices) for p in me.polygons if p.material_index==hi]
K={}; idx=[K.setdefault(tuple(np.round(v,5)),i) for i,v in enumerate(V)]
E={}
for f in F:
    q=[idx[i] for i in f]
    for a,b in zip(q,q[1:]+q[:1]): E.setdefault((min(a,b),max(a,b)),[]).append(f)
sel={k for k in E if (V[k[0]][1]>.045 and V[k[0]][2]<.9)}
print("INFO",name,"edges behind head",len(sel),"open edges",sum(len(E[k])==1 for k in sel),"shared by 3+",sum(len(E[k])>2 for k in sel))
uv=me.uv_layers[0].data; U=[]
for p in me.polygons:
    if p.material_index==hi and V[list(p.vertices)][:,1].min()>.045 and V[list(p.vertices)][:,2].max()<.8: U+= [tuple(uv[l].uv) for l in p.loop_indices]
U=np.array(U) if U else np.zeros((1,2)); print("INFO",name,"uv range of hanging part",U.min(0).round(3),U.max(0).round(3))
for z in np.arange(.94,.62,-.02):
    s=V[[i for i in {i for f in F for i in f} if abs(V[i][2]-z)<.01 and abs(V[i][0])<.02 and V[i][1]>.03]]
    if len(s): print("INFO",name,"z",round(z,2),"n",len(s),"y",s[:,1].min().round(3),s[:,1].max().round(3),"x",s[:,0].min().round(3),s[:,0].max().round(3))
