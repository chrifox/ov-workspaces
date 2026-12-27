import bpy,sys,math,numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
a=sys.argv[sys.argv.index("--")+1:]; out,lo,hi_f=a[2],int(a[3]),int(a[4])
src=open("B:/Users/confo/lumb-hair/look.py").read(); exec(src[:src.index("T=h+Vector")])
o=[x for x in bpy.data.objects if x.name.endswith("_Mesh")][0]; me=o.data; M=o.matrix_world; Mi=M.inverted()
V=np.array([M@v.co for v in me.vertices]); hi=[i for i,m in enumerate(me.materials) if m.name.endswith("_Head")][0]
K={}; idx=[K.setdefault(tuple(np.round(v,5)),i) for i,v in enumerate(V)]; par=list(range(len(V)))
def f(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
F=[p for p in me.polygons if p.material_index==hi]
for p in F:
    q=[idx[i] for i in p.vertices]
    for k in q[1:]: par[f(q[0])]=f(k)
C={}
for i in {i for p in F for i in p.vertices}: C.setdefault(f(idx[i]),[]).append(i)
br=sorted(i for c in C.values() if len(c)<3000 and V[c][:,1].min()>.04 and V[c][:,2].max()<.845 for i in c)
B=set(br); tris=sum(len(p.vertices)-2 for p in F if p.vertices[0] in B); P=V[br]
print("INFO braid verts",len(br),"tris",tris,"z",P[:,2].min().round(3),P[:,2].max().round(3))
N=7; zs=np.linspace(P[:,2].max()-.008,P[:,2].min()+.004,N); J=np.array([P[np.abs(P[:,2]-z)<.012].mean(0) for z in zs]); J[:,2]=zs
L=np.linalg.norm(np.diff(J,axis=0),axis=1)
body=[tuple(p.vertices) for p in me.polygons if p.vertices[0] not in B]; G=BVHTree.FromPolygons([Vector(v) for v in V],body)
R=.011; keep=[max(0,min(R,(Vector(j)-G.find_nearest(Vector(j))[0]).length)) for j in J]
fps=30; sub=16; dt=1/fps/sub; g=np.array([0,0,-5.2]); X,O=J.copy(),J.copy(); tr=[]
def acc(t):
    return 1.9/.2 if .2<=t<.4 else -1.9/.15 if 1.1<=t<1.25 else 0
for fr in range(75):
    for k in range(sub):
        t=(fr+k/sub)/fps; v=(X-O)*(1-5*dt); O=X.copy(); X=X+v+(g+np.array([-acc(t),0,0]))*dt*dt+(J-X)*np.linspace(90,28,N)[:,None]*dt*dt; X[0]=J[0]
        for _ in range(6):
            for i in range(N-1):
                d=X[i+1]-X[i]; l=np.linalg.norm(d); e=d*(1-L[i]/l)
                if i==0: X[1]-=e
                else: X[i]+=e/2; X[i+1]-=e/2
            for i in range(1,N):
                if i<2: u=(J[1]-J[0])/L[0]
                else: u=(X[i-1]-X[i-2]); u=u/np.linalg.norm(u)
                q0=(J[i]-J[i-1])/L[i-1]; w0=(J[i-1]-J[i-2])/L[i-2] if i>1 else q0; u=np.array(Vector(w0).rotation_difference(Vector(u)).to_matrix())@q0
                v_=X[i]-X[i-1]; v_/=np.linalg.norm(v_); an=math.acos(max(-1,min(1,float(u@v_)))); mx=math.radians(22)
                if an>mx: v_=np.array(Vector(u).slerp(Vector(v_),mx/an)); X[i]=X[i-1]+v_*L[i-1]
                p,n,_,q=G.find_nearest(Vector(X[i])); w=Vector(X[i])-p; s_=-1 if w.dot(n)<0 else 1
                if s_*w.length<keep[i]: X[i]=np.array(p+n*keep[i])
    tr.append(X.copy())
tr=np.array(tr); bn=np.degrees(np.arccos(np.clip(((np.diff(tr,axis=1)[:,1:]*np.diff(tr,axis=1)[:,:-1]).sum(-1)/(L[1:]*L[:-1])),-1,1))); print("INFO swing max bend deg",bn.max().round(1)); print("INFO swing cm at tip (real size)",(np.ptp(tr[:,-1],axis=0)*188).round(1),"stretch max %",round(float((np.linalg.norm(np.diff(tr,axis=1),axis=2)/L-1).max()*100),2))
def frames(X):
    R_=[]
    for i in range(N-1): R_.append(np.array(Vector(J[i+1]-J[i]).rotation_difference(Vector(X[i+1]-X[i])).to_matrix()))
    return R_
mid=(zs[:-1]+zs[1:])/2; W=np.zeros((len(P),N-1))
for k,z in enumerate(P[:,2]):
    u=np.interp(-z,-mid,np.arange(N-1)); i=int(min(u,N-3)); W[k,i]=1-(u-i); W[k,i+1]=u-i
s.render.engine="BLENDER_EEVEE"; s.render.resolution_x=560; s.render.resolution_y=700; c.ortho_scale=.38
d=Vector((.55,1,.12)).normalized(); co.location=h+Vector((0,.02,-.045))+d*2; co.rotation_euler=(-d).to_track_quat("-Z","Y").to_euler()
o.modifiers.clear()
if o.data.shape_keys: o.shape_key_clear()
for fr in range(lo,hi_f):
    r=frames(tr[fr]); Y=sum(W[:,i:i+1]*((P-J[i])@r[i].T+tr[fr][i]) for i in range(N-1))
    for i,y in zip(br,Y): me.vertices[i].co=Mi@Vector(y)
    me.update(); s.render.filepath=out+"%03d.png"%fr; bpy.ops.render.render(write_still=True)
