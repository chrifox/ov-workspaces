import os,numpy as np,sys,pickle,math
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter1d as G1,maximum_filter1d as MX
who=sys.argv[1]; fem=who=="alma"; FR=100; R="B:/Users/confo/nedo-vest-trial/"+("alma_game" if fem else "game2")+"/data/"
g=pickle.load(open("gear/%s%s_parts.pkl"%(who,os.environ.get("TAG","")),"rb")); PL=np.load(R+"played.npz")["positions"]; m=np.load(R+"motion.npz"); lab=m["labels"]; K_=np.load(R+"skin.npz"); sk=K_["body_weights"]; mats=K_["mats"]; bn=[str(x) for x in np.load(R+"bones.npz")["names"]]
o=np.load(R+"mesh_outfit.npz"); T=o["tris"].astype(int); nv=int((o["comp"]==0).sum()); BT=m["body_tri"].astype(int); Q=g["Q"]; wor=lambda P:P@Q+g["C"]; A=wor(g["AV"]); bone=g["bone"]
def vn(P,F): n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); N=np.stack([sum(np.bincount(F[:,k],n[:,a],len(P)) for k in range(3)) for a in range(3)],1); return N/np.maximum(np.linalg.norm(N,axis=1),1e-12)[:,None]
clips=[k for k in dict.fromkeys(lab.tolist()) if k!="tpose"]; frs=np.concatenate([np.where(lab==c)[0][:(100 if i==0 else 150)] for i,c in enumerate(clips)]); nf=len(frs); L_=lab[frs]; ref=int(np.where(frs==FR)[0][0]); B=m["body"][frs].astype(float); tu=PL[frs].astype(float); del PL
bs=1 if ((B[ref]-B[ref].mean(0))*vn(B[ref],BT)).sum(1).mean()>0 else -1
def seg(fn): return np.concatenate([fn(L_==c) for c in clips])
sm=lambda X,s:seg(lambda k:G1(X[k],s,axis=0,mode="nearest"))
bd=np.where(g["bd"])[0]; isb=g["bd"].copy()
use=(tu[ref][:,2]>.45); keep=np.where(use)[0]; pts=[];nrm=[];trees=[]
for i in range(nf): N=(vn(tu[i],T)*g["FL"])[keep]; pts.append(tu[i][keep]+N*.0045); nrm.append(N); trees.append(cKDTree(pts[-1]))
kb=isb[keep]
def depth(i,Y,mx=.05):
    d,j=trees[i].query(Y,distance_upper_bound=mx); k=np.isfinite(d); k[k]&=~kb[j[k]]; h=np.full(len(Y),1.); h[k]=((Y[k]-pts[i][j[k]])*nrm[i][j[k]]).sum(1); return h
def ortho(M): u,_,v=np.linalg.svd(M); D=np.linalg.det(u@v); u=u.copy(); u[...,:,2]*=D[...,None]; return u@v
def wrap(M,s): return G1(M,s,axis=1,mode="wrap")
tv0=tu[ref][:nv]
def track(P0,k=140):      # rigid motion of the tunic patch under each point
    j=cKDTree(tv0).query(P0,k=k)[1]; a=tv0[j]; am=a.mean(1); X=tu[:,:nv][:,j]; Xm=X.mean(2); H=np.einsum("nki,fnkj->fnji",a-am[:,None],X-Xm[:,:,None]); return ortho(H),am,Xm
class Loop:
    def __init__(s,C,n,w):
        s.C=wor(C); s.n=n@Q; s.w=w; Rm,am,Xm=track(s.C); Rm=ortho(sm(wrap(Rm,4),.8)); s.R=Rm; s.p=sm(wrap(Xm+np.einsum("fnij,nj->fni",Rm,s.C-am),3),.8)
        c0=wrap(np.repeat(s.C[None],1,0),3); s.p+=np.einsum("fnij,nj->fni",Rm,(s.C-c0[0])); t=np.roll(s.C,-1,0)-np.roll(s.C,1,0); t/=np.linalg.norm(t,axis=1)[:,None]; b=np.cross(t,s.n); s.lift=np.zeros((nf,len(C)))
        for it in range(2):
            lf=np.zeros((nf,len(C)))
            for i in range(nf):
                Y=np.concatenate([s.p[i]+np.einsum("nij,nj->ni",s.R[i],b*e*w) for e in(-.48,-.24,0,.24,.48)]); lf[i]=np.maximum(0,.0012-depth(i,Y,.03)).reshape(5,-1).max(0)
            lf=seg(lambda k:G1(MX(lf[k],3,axis=0,mode="nearest"),1.2,axis=0,mode="nearest")); lf=wrap(MX(lf,5,axis=1,mode="wrap"),1.5); s.lift+=lf; s.p+=np.einsum("fnij,nj->fni",s.R,s.n)*lf[...,None]
    def move(s,X):
        d,j=cKDTree(s.C).query(X,k=3); w=1/(d+.002)**2; w/=w.sum(1)[:,None]; return np.einsum("nk,fnki->fni",w,s.p[:,j]+np.einsum("fnkij,nkj->fnki",s.R[:,j],X[:,None]-s.C[j]))
    def length(s): return np.linalg.norm(np.roll(s.p,-1,1)-s.p,axis=2).sum(1)
SL=Loop(g["S"],g["nS"],g["W"]); HL=SL if fem else Loop(g["H"],g["nH"],g["hw"])
P=np.zeros((nf,len(A),3)); 
for n,l in(("strap",SL),("belt",HL),("hang",SL)):
    ix=np.where(bone==n)[0]
    if len(ix): P[:,ix]=l.move(A[ix])
def skel(X):     # follows the skeleton like the skin does
    d,j=cKDTree(B[ref]).query(X,k=6); w=(1/(d+.003)[...,None]**2*sk[j]).sum(1); w/=w.sum(1)[:,None]; M=np.einsum("nb,bij->nij",w,mats[FR].astype(float)); r=np.linalg.solve(M[:,:,:3],(X-M[:,:,3])[...,None])[...,0]; return np.einsum("fnij,nj->fni",np.einsum("nb,fbij->fnij",w,mats[frs].astype(float),optimize=True),np.c_[r,np.ones(len(r))])
ix=np.where(bone=="neck")[0]; P[:,ix]=skel(A[ix])
names=["tail","satchel","herbs","stick","bedroll"]
if "TAG" in os.environ: names=["bedroll"]
arm=np.array([any(k in n for k in("Arm","Hand")) and "Shoulder" not in n for n in bn]); av=np.where(sk[:,arm].sum(1)>.6)[0]
def turn(X,t,p): x=X[:,0]*math.cos(p)-X[:,2]*math.sin(p); h=X[:,0]*math.sin(p)+X[:,2]*math.cos(p); return np.c_[x,X[:,1]*math.cos(t)-h*math.sin(t),X[:,1]*math.sin(t)+h*math.cos(t)]
rep=lambda v:" | ".join("%s %d..%d"%(c.split("_")[0],*np.degrees([v[L_==c].min(),v[L_==c].max()])) for c in clips)
for n in names:
    P0,M0=g["piv"][n]; P0=wor(P0); M0=Q.T@M0; ix=np.where(bone==n)[0]; X=(A[ix]-P0)@M0
    pv=(skel(P0[None]) if n=="stick" else (SL if n=="tail" else HL).move(P0[None]) if n!="bedroll" else None); 
    Rm,am,Xm=track(P0[None],500 if n=="bedroll" else 300); Ms=Rm[:,0]@M0
    if pv is None: pv=Xm+np.einsum("fnij,nj->fni",Rm,P0[None]-am)
    pv=sm(pv[:,0],.6 if n!="bedroll" else 1.2)
    if n=="bedroll": ax=sm(Ms[:,:,0],3); ax/=np.linalg.norm(ax,axis=1)[:,None]; y=sm(Ms[:,:,1],3); y[:,2]*=.4; y-=(y*ax).sum(1)[:,None]*ax; y/=np.linalg.norm(y,axis=1)[:,None]; M=np.stack([ax,y,np.cross(ax,y)],2)
    else: y=sm(Ms[:,:,1],2.5); y[:,2]=0; y/=np.linalg.norm(y,axis=1)[:,None]; zz=np.tile([0,0,1.],(nf,1)); M=np.stack([np.cross(y,zz),y,zz],2)
    acc=np.clip(seg(lambda k:np.gradient(np.gradient(G1(pv[k],1.,axis=0,mode="nearest"),axis=0),axis=0))*900,-14,14); rng=np.random.default_rng(1); low=np.where(X[:,2]<(-.035 if n!="bedroll" else 9))[0]; q=X[rng.choice(low,min(220,len(low)),replace=False)]
    if n!="bedroll":
        L=abs(X[:,2].min())*.65; w0=math.sqrt(9.8/L); z=.35; phi=np.zeros(nf); dyn=np.zeros(nf); fl=np.zeros(nf); a1=(acc*M[:,:,0]).sum(1); a2=(acc*M[:,:,1]).sum(1)
        for c in clips:
            v=[0,0];x=[0,0]
            for i in np.where(L_==c)[0]:
                for _ in range(10):
                    for k,a in((0,a1[i]),(1,-a2[i])): v[k]+=(-w0*w0*math.sin(x[k])-2*z*w0*v[k]+a*.5/L)/300; x[k]+=v[k]/300
                phi[i],dyn[i]=.6*math.tanh(x[0]/.6),.6*math.tanh(x[1]/.6)
        ex=.0085 if n in("stick","tail") else .001; th=np.radians(np.arange(0,66,2.))
        for i in range(nf):
            if n=='stick': bv=np.where(np.linalg.norm(B[i]-pv[i],axis=1)<.25)[0]; bnv=vn(B[i],BT)[bv]*bs; bt=cKDTree(B[i][bv])
            for t in th:
                Y=turn(q,t,phi[i])@M[i].T+pv[i]
                sk_in=0
                if n=='stick': jb=bt.query(Y)[1]; sk_in=(((Y-B[i][bv][jb])*bnv[jb]).sum(1)<.0005).mean()
                if (depth(i,Y)<ex).mean()<.02 and sk_in<.02: break
            fl[i]=t
        fl=seg(lambda k:G1(MX(fl[k],3,mode="nearest"),1.5,mode="nearest")); tt=np.maximum(fl,0)+.5*((dyn-fl)+np.sqrt((dyn-fl)**2+.0009))
        for i in range(nf): P[i][ix]=turn(X,tt[i],phi[i])@M[i].T+pv[i]
        print("%-8s outward deg: %s   sideways deg: %s"%(n,rep(tt),rep(phi)))
    else:
        push=np.zeros(nf)
        for i in range(nf):
            Y=q@M[i].T+pv[i]
            for e in np.arange(0,.10,.004):
                if (depth(i,Y+M[i][:,1]*e,.06)<0).mean()<.01: break
            push[i]=e
        push=seg(lambda k:G1(MX(push[k],5,mode="nearest"),2.,mode="nearest"))
        for i in range(nf): P[i][ix]=(X+[0,push[i],0])@M[i].T+pv[i]
        print("bedroll pushed back cm",{c:round(float(push[L_==c].max()*100),1) for c in clips})
        for p,k in zip(g["parts"],g["off"]):
            if p["bone"]!="hang": continue
            h=np.arange(k,k+len(p["V"])); Xh=(A[h]-P0)@M0; zz=A[h,2]; u=np.clip((zz-zz.min())/np.ptp(zz),0,1)[:,None]
            for i in range(nf): P[i][h]=u*P[i][h]+(1-u)*((Xh+[0,push[i],0])@M[i].T+pv[i])
            if len(h)>7*25:      # the long cord lies on top of the cloth in every frame
                nr=len(h)//7; mv=np.zeros((nf,nr))
                for i in range(nf):
                    c=P[i][h].reshape(nr,7,3).mean(1); todo=np.ones(nr,bool)
                    for e in np.arange(0,.08,.004):
                        bad=(depth(i,c+M[i][:,1]*e,.06)<.009)&todo; mv[i][bad]=e+.004; todo=bad
                        if not bad.any(): break
                mv[:,:3]=mv[:,-3:]=0; mv=G1(MX(mv,5,axis=1),3,axis=1); mv=seg(lambda k:G1(MX(mv[k],3,axis=0,mode="nearest"),1.5,axis=0,mode="nearest"))
                for i in range(nf): P[i][h]+=np.repeat(mv[i],7)[:,None]*M[i][:,1]
hid={n:np.zeros(nf) for n in names+["strap","belt"]}; cl={n:np.zeros(nf) for n in names}
for i in range(nf):
    for n in hid:
        Y=P[i][bone==n]; 
        if len(Y): hid[n][i]=-min(0,depth(i,Y,.03).min())*1000
    t2=cKDTree(B[i][av]); bnn=vn(B[i],BT)[av]*bs
    for n in names: Y=P[i][bone==n]; d,j=t2.query(Y,distance_upper_bound=.05); k=np.isfinite(d); cl[n][i]=max(0,-((Y[k]-B[i][av][j[k]])*bnn[j[k]]).sum(1).min())*100 if k.any() else 0
print("deepest point below the cloth surface, mm:",{n:{c.split("_")[0]:round(float(v[L_==c].max()),1) for c in clips} for n,v in hid.items() if v.any()})
print("arms/hands into gear, cm (share of frames over 3 mm):",{n:{c.split("_")[0]:(round(float(v[L_==c].max()),1),"%d%%"%(100*(v[L_==c]>.3).mean())) for c in clips if v[L_==c].max()>.3} for n,v in cl.items() if v.max()>.3})
if "TAG" in os.environ: sys.exit()
for nm,l in(("strap",SL),("belt",HL)): e=l.length(); print(nm,"length change %",round(float((e.min()/e[ref]-1)*100),1),round(float((e.max()/e[ref]-1)*100),1),"lift max mm",round(float(l.lift.max()*1000),1))
j3=np.concatenate([np.linalg.norm(np.diff(P[L_==c],n=3,axis=0),axis=2).max(0)[None] for c in clips]); base=max(np.linalg.norm(np.diff(tu[L_==c][:,:nv:7],n=3,axis=0),axis=2).max() for c in clips); print("twitch cm/frame3 (tunic itself %.1f)"%(base*100),{n:[round(float(v*100),1) for v in j3[:,bone==n].max(1)] for n in names+["strap"]})
np.save("gear/%s_anim.npy"%who,P.astype(np.float32)); np.save("gear/%s_frs.npy"%who,frs)
# braid: root follows the head, the length hangs with the upper back, pushed clear of tunic and strap
b=np.load("out/%s_braid.npz"%who); BV=b["V"]*float(m["scale"]); hd=mats[frs][:,bn.index("mixamorig:Head")].astype(float); sp=mats[frs][:,bn.index("mixamorig:Spine2")].astype(float); root=BV[BV[:,2]>BV[:,2].max()-.03].mean(0)
r1=np.einsum("fij,j->fi",hd[:,:,:3],root)+hd[:,:,3]; H0=hd[ref][:,:3]; X0=(BV-root)@H0.T; Rh=np.einsum("fij,kj->fik",hd[:,:,:3],H0); Rs=np.einsum("fij,kj->fik",sp[:,:,:3],sp[ref][:,:3]); Rs=ortho(sm(ortho(.5*Rs+.5*np.eye(3)),2)); u=np.clip((X0[:,2].max()-X0[:,2])/.16,0,1); u=(u*u*(3-2*u))[None,:,None]
BA=r1[:,None]+(1-u)*np.einsum("fij,vj->fvi",Rh,X0)+u*np.einsum("fij,vj->fvi",Rs,X0); nb=30; z=X0[:,2]; bi=np.clip(((z.max()-z)/np.ptp(z)*nb).astype(int),0,nb-1); bk=np.einsum("fij,j->fi",Rs,Q.T@[0,1.,0]); need=np.zeros((nf,nb)); sel=np.random.default_rng(2).choice(len(z),900,replace=False)
for i in range(nf):
    Y=BA[i][sel]; todo=np.ones(nb,bool)
    for e in np.arange(0,.10,.005):
        h=depth(i,Y+bk[i]*e,.05)<.008; bad=np.bincount(bi[sel],h,nb)>0; need[i][bad&todo]=e+.005; todo&=bad
        if not todo.any(): break
need=np.maximum.accumulate(need,1); need=np.maximum.reduce([np.roll(np.c_[need,np.repeat(need[:,-1:],8,1)],-k,1)[:,:nb]*(1-k/8) for k in range(8)]); need=seg(lambda k:G1(MX(need[k],3,axis=0,mode="nearest"),1.5,axis=0,mode="nearest")); need=G1(need,2,axis=1,mode="nearest"); t_=(z.max()-z)/np.ptp(z)*nb-.5
for i in range(nf): BA[i]+=np.interp(t_,np.arange(nb),need[i])[:,None]*bk[i]
print("braid moved out cm",{c.split("_")[0]:round(float(need[L_==c].max()*100),1) for c in clips}); np.save("gear/%s_braidanim.npy"%who,BA.astype(np.float32))
