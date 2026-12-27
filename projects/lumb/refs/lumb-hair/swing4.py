import bpy,sys,math,time,numpy as np
sys.path.insert(0,"B:/Users/confo/lumb-hair"); sys.dont_write_bytecode=True
from mathutils import Vector
from mathutils.bvhtree import BVHTree
a=sys.argv[sys.argv.index("--")+1:]; geo,out,lo,hi_f=a[2],a[3],int(a[4]),int(a[5])
src=open("B:/Users/confo/lumb-hair/look.py").read(); exec(src[:src.index("T=h+Vector")]); geo,out=a[2],a[3]
g_=np.load(geo); P,Fc,UV,S,J,hide=[g_[k] for k in("V","F","UV","S","J","hide")]; N=len(J); L=np.linalg.norm(np.diff(J,axis=0),axis=1); cum=np.r_[0,np.cumsum(L)]
o=[x for x in bpy.data.objects if x.name.endswith("_Mesh")][0]; o.modifiers.clear()
if o.data.shape_keys: o.shape_key_clear()
import bmesh
bm=bmesh.new(); bm.from_mesh(o.data); bm.verts.ensure_lookup_table(); hs=set(hide.tolist()); bmesh.ops.delete(bm,geom=[f for f in bm.faces if all(v.index in hs for v in f.verts)],context="FACES"); bm.to_mesh(o.data); bm.free()
VV=[o.matrix_world@v.co for v in o.data.vertices]; G=BVHTree.FromPolygons(VV,[tuple(p.vertices) for p in o.data.polygons])
def side(p):
    q,n,_,d=G.find_nearest(Vector(p)); w=Vector(p)-q; return q,n,(d if w.dot(n)>=0 else -d)
zz_=np.linspace(.60,.90,76); xx_=np.linspace(-.11,.11,56); HH=np.zeros((76,56))
for i_,z_ in enumerate(zz_):
    for j_,x_ in enumerate(xx_):
        r_=G.ray_cast(Vector((x_,.3,z_)),Vector((0,-1,0)))[0]; HH[i_,j_]=r_.y if r_ and r_.y>-.02 else -.02
def blur(H,n):
    for _ in range(n):
        Q=np.pad(H,1,mode="edge"); H=(Q[:-2,1:-1]+Q[2:,1:-1]+Q[1:-1,:-2]+Q[1:-1,2:]+4*Q[1:-1,1:-1])/8
    return H
B_=blur(HH,40)
def side(p):
    a=min(max((p[2]-.60)/.004,0),74.999); b=min(max((p[0]+.11)/.004,0),54.999); i,j=int(a),int(b); u,v=a-i,b-j
    h_=(B_[i,j]*(1-v)+B_[i,j+1]*v)*(1-u)+(B_[i+1,j]*(1-v)+B_[i+1,j+1]*v)*u; gz=((B_[i+1,j]-B_[i,j])*(1-v)+(B_[i+1,j+1]-B_[i,j+1])*v)/.004; gx=((B_[i,j+1]-B_[i,j])*(1-u)+(B_[i+1,j+1]-B_[i+1,j])*u)/.004
    n=np.array([-gx,1,-gz]); l=np.linalg.norm(n); n/=l; d=(p[1]-h_)/l; return np.array(p)-n*d,n,d
keep=[min(float(g_['rad']),max(.002,side(j)[2]-.0005)) for j in J]
fps=30; sub=20; dt=1/fps/sub; g=np.array([0,0,-5.2]); X=J.copy(); Vl=np.zeros_like(X); tr=[]
def sm(x): x=min(max(x,0),1); return 30*x*x*(1-x)**2
def acc(t): return 1.6*(sm((t-.2)/.4)/.4-sm((t-1.3)/.35)/.35)
restd=np.diff(J,axis=0)/L[:,None]
import os
E_=lambda k,d: float(os.environ.get(k,d))
K=E_('K',25); DAMP=E_('DAMP',4.5); MX=E_('MX',30); P0=E_('P0',60); P1=E_('P1',24)
def project(X):
    for it in range(12):
        for i in range(2,N):
            u= (X[i-1]-X[i-2])/np.linalg.norm(X[i-1]-X[i-2]); w0=restd[max(i-2,0)]; u=np.array(Vector(w0).rotation_difference(Vector(u))@Vector(restd[i-1])); d=X[i]-X[i-1]; d/=np.linalg.norm(d); an=math.acos(max(-1,min(1,float(u@d)))); mx=math.radians(MX); lim=min(an*(math.exp(-K*dt) if it==0 else 1),mx)
            if an>1e-4 and lim<an: d=np.array(Vector(u).slerp(Vector(d),lim/an))
            X[i]=X[i-1]+d*L[i-1]
        hit=False
        for i in range(2,N):
            q,n,sd=side(X[i])
            if sd<keep[i]-1e-5: X[i]=np.array(q+n*keep[i]); hit=True
        if not hit: break
    return X
pull=np.linspace(P0,P1,N)[:,None]
for fr in range(90):
    for k in range(sub):
        t=(fr+k/sub)/fps; Fo=g+np.array([-acc(t),0,0])-g+(J-X)*pull; Vl=(Vl+Fo*dt)*math.exp(-DAMP*dt); Y=X+Vl*dt; Y[:2]=J[:2]; Y=project(Y); nv=(Y-X)/dt; a_=np.linalg.norm(nv,axis=1); b_=np.linalg.norm(Vl,axis=1); Vl=nv*np.minimum(1,(b_+1e-9)/(a_+1e-9))[:,None]; X=Y
    tr.append(X.copy())
tr=np.array(tr); sp=np.diff(tr[:,-1],axis=0); rev=int(((sp[1:,0]*sp[:-1,0]<0)&(np.abs(sp[1:,0])>.0005)).sum()); jerk=np.linalg.norm(np.diff(tr[:,-1],n=2,axis=0),axis=1).max()*188
inside=min(side(p)[2]-keep[i] for x in tr for i,p in enumerate(x) if i>1)
print("INFO tip range cm",(np.ptp(tr[:,-1],axis=0)*188).round(1),"direction changes",rev,"largest speed change cm/frame",round(jerk,2),"deepest into body mm",round(-inside*1880,2),"stretch %",round(float((np.linalg.norm(np.diff(tr,axis=1),axis=2)/L-1).max()*100),2))
j3=np.linalg.norm(np.diff(tr,n=3,axis=0),axis=2)*1880; w=np.unravel_index(j3.argmax(),j3.shape); bd=np.degrees(np.arccos(np.clip((np.diff(tr,axis=1)[:,1:]*np.diff(tr,axis=1)[:,:-1]).sum(-1)/(L[1:]*L[:-1]),-1,1))).max().round(1); print("INFO twitch K",K,"D",DAMP,"P",P0,P1,"bend",bd,"max",j3.max().round(2),"at frame",w[0],"joint",w[1],"rms",np.sqrt((j3**2).mean()).round(2),"worst frames",np.argsort(-j3.max(1))[:8])
me=bpy.data.meshes.new("b"); me.from_pydata(P.tolist(),[],Fc.tolist()); ul=me.uv_layers.new()
for l in me.loops: u,v=UV[l.vertex_index]; ul.data[l.index].uv=(u,1-v)
for p in me.polygons: p.use_smooth=True
if 1: print('INFO pinned to',J[1].round(3))
bo=bpy.data.objects.new("b",me); s.collection.objects.link(bo); m=bpy.data.materials.new("b"); m.use_nodes=True; nt=m.node_tree; p=nt.nodes["Principled BSDF"]; p.inputs["Roughness"].default_value=.7
i=nt.nodes.new("ShaderNodeTexImage"); i.image=bpy.data.images.load(geo[:-4]+"_albedo.png"); nt.links.new(i.outputs[0],p.inputs["Base Color"]); i=nt.nodes.new("ShaderNodeTexImage"); i.image=bpy.data.images.load(geo[:-4]+"_normal.png"); i.image.colorspace_settings.name="Non-Color"; nm=nt.nodes.new("ShaderNodeNormalMap"); nm.inputs[0].default_value=.7; nt.links.new(i.outputs[0],nm.inputs["Color"]); nt.links.new(nm.outputs[0],p.inputs["Normal"]); me.materials.append(m)
mid=(cum[:-1]+cum[1:])/2; u=np.interp(S,mid,np.arange(N-1)); W=np.maximum(0,1-np.abs(u[:,None]-np.arange(N-1)[None]))
s.render.engine="BLENDER_EEVEE"; s.render.resolution_x=560; s.render.resolution_y=700; zt=float(a[6]); c.ortho_scale=float(a[7]); dx=float(a[8]) if len(a)>8 else .55
d=Vector((dx,1,.12)).normalized(); co.location=Vector((0,.04,zt))+d*2; co.rotation_euler=(-d).to_track_quat("-Z","Y").to_euler()
for fr in range(lo,hi_f):
    x=tr[fr]; Y=np.zeros_like(P); R=np.eye(3)
    for i in range(N-1):
        c0=Vector(R@restd[i]); R=np.array(c0.rotation_difference(Vector((x[i+1]-x[i])/L[i])).to_matrix())@R; Y+=W[:,i:i+1]*((P-J[i])@R.T+x[i])
    me.vertices.foreach_set("co",Y.ravel()); me.update(); s.render.filepath=out+"%03d.png"%fr; bpy.ops.render.render(write_still=True)
