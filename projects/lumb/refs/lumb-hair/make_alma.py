import bpy,sys,numpy as np
sys.path.insert(0,"B:/Users/confo/ov-workspace/projects/lumb/refs/lumb-hair"); sys.dont_write_bytecode=True
from mathutils import Vector
fbx=sys.argv[sys.argv.index("--")+1]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=fbx)
o=[x for x in bpy.data.objects if x.name.endswith("_Mesh")][0]; me=o.data; V=np.array([o.matrix_world@v.co for v in me.vertices]); hi=[i for i,m in enumerate(me.materials) if m.name.endswith("_Head")][0]
K={}; idx=[K.setdefault(tuple(np.round(v,5)),i) for i,v in enumerate(V)]; par=list(range(len(V)))
def f(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
F=[tuple(p.vertices) for p in me.polygons if p.material_index==hi]
for p in F:
    q=[idx[i] for i in p]
    for k in q[1:]: par[f(q[0])]=f(k)
C={}
for i in {i for p in F for i in p}: C.setdefault(f(idx[i]),[]).append(i)
br=sorted(i for c in C.values() if len(c)<3000 and V[c][:,1].min()>.04 and V[c][:,2].max()<.845 for i in c); P=V[br]
zs=np.arange(.834,.655,-.006); J=np.array([(P[np.abs(P[:,2]-z)<.009].min(0)+P[np.abs(P[:,2]-z)<.009].max(0))/2 for z in zs]); J[:,2]=zs
np.savez("B:/Users/confo/ov-workspace/projects/lumb/refs/lumb-hair/out/alma_src.npz",path=J,hide=br)
uv=me.uv_layers[0].data; B=set(br); U=np.array([tuple(uv[l].uv) for p in me.polygons if p.material_index==hi and p.vertices[0] in B for l in p.loop_indices]); np.save("B:/Users/confo/ov-workspace/projects/lumb/refs/lumb-hair/out/alma_uv.npy",U); print("INFO ok",len(br))
