import bpy,sys,math,numpy as np
from mathutils import Vector
src=open("B:/Users/confo/lumb-hair/look.py").read(); a=sys.argv[sys.argv.index("--")+1:]; out=a[2]
exec(src[:src.index("T=h+Vector")])
o=[x for x in bpy.data.objects if x.name.endswith("_Mesh")][0]; me=o.data; M=o.matrix_world
V=np.array([M@v.co for v in me.vertices]); hi=[i for i,m in enumerate(me.materials) if m.name.endswith("_Head")][0]
F=[tuple(p.vertices) for p in me.polygons if p.material_index==hi]
K={}; idx=[K.setdefault(tuple(np.round(v,5)),i) for i,v in enumerate(V)]
par=list(range(len(V)))
def f(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
for p in F:
    q=[idx[i] for i in p]
    for k in q[1:]: par[f(q[0])]=f(k)
used={i for p in F for i in p}; C={}
for i in used: C.setdefault(f(idx[i]),[]).append(i)
print("INFO head tris",sum(len(p)-2 for p in F),"parts",len(C))
for c in sorted(C.values(),key=len,reverse=True)[:12]: print("INFO part",len(c),V[c].min(0).round(3),V[c].max(0).round(3))
gn={g.index:g.name for g in o.vertex_groups}; W={}
for i in used:
    v=me.vertices[i]
    if V[i][1]>h[1]+.05:
        for g in v.groups: W[gn[g.group]]=W.get(gn[g.group],0)+g.weight
print("INFO weights behind head",sorted(W.items(),key=lambda x:-x[1])[:6])
s.render.resolution_x=s.render.resolution_y=900; c=[x for x in bpy.data.cameras if x.name=="c"][0]
def shot(n,d,T,sc):
    c.ortho_scale=sc; d=Vector(d).normalized(); co.location=Vector(T)+d*2; co.rotation_euler=(-d).to_track_quat("-Z","Y").to_euler(); s.render.filepath=out+n+".png"; bpy.ops.render.render(write_still=True)
T=h+Vector((0,.02,.03)); shot("c_side",(1,.15,.1),T,.2); shot("c_back",(.35,1,.15),T,.2); shot("c_front",(.4,-1,.1),T,.2)
for m in bpy.data.materials:
    for l in list(m.node_tree.links):
        if l.to_socket.name=="Base Color": m.node_tree.links.remove(l)
shot("g_side",(1,.15,.1),T,.2); shot("g_back",(.35,1,.15),T,.2); shot("g_front",(.4,-1,.1),T,.2)
