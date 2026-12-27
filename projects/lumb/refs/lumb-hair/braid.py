"""Clean three-strand braid along a centreline, with hair texture and normal map. Plain numpy."""
import numpy as np
from PIL import Image
def smooth(P,n):
    for _ in range(n): P=np.vstack([P[:1],(P[:-2]+2*P[1:-1]+P[2:])/4,P[-1:]])
    return P
def resample(P,n):
    s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; t=np.linspace(0,s[-1],n); return np.stack([np.interp(t,s,P[:,k]) for k in range(3)],1),t
def build(path,out,cols,period,a,b,rw,rd,tail=.026,step=.003,sides=10,seed=3,prof=None):
    kk=rw/.0056
    rng=np.random.default_rng(seed); path=np.array(path,float); L=np.linalg.norm(np.diff(path,axis=0),axis=1).sum(); full=L; Lb=L-tail
    fine,s=resample(path,400); A=np.gradient(fine,s,axis=0); A/=np.linalg.norm(A,axis=1,keepdims=True)
    X=np.cross(A,[0,1,0]); X/=np.linalg.norm(X,axis=1,keepdims=True); D=np.cross(X,A); D*=np.sign(D[:,1:2]); X=np.cross(D,A)
    at=lambda F,t:np.stack([np.interp(t,s,F[:,k]) for k in range(3)],-1)
    def scale(t): return np.interp(t/Lb,*prof)
    def centre(k,t):
        p=2*np.pi*(t/period+k/3); q=scale(t); return at(fine,t)+at(X,t)*(a*q*np.sin(p))[...,None]+at(D,t)*(b*q*np.sin(2*p))[...,None]
    V,F,UV,S=[],[],[],[]
    def tube(C,T,Dn,w,d,ts,u0,u1,v0,v1):
        n=len(C); W=np.cross(T,Dn); W/=np.linalg.norm(W,axis=1,keepdims=True); Dn=np.cross(W,T); base=sum(map(len,V)); th=np.linspace(0,2*np.pi,sides+1)
        G=C[:,None]+W[:,None]*(w[:,None]*np.cos(th))[...,None]+Dn[:,None]*(d[:,None]*np.sin(th))[...,None]
        V.append(G.reshape(-1,3)); UV.append(np.stack(np.broadcast_arrays(u0+(u1-u0)*(th/(2*np.pi))[None],(v0+(v1-v0)*np.linspace(0,1,n))[:,None]),-1).reshape(-1,2)); S.append(np.repeat(ts,sides+1))
        for i in range(n-1):
            for j in range(sides):
                q=base+i*(sides+1)+j; F.append((q,q+sides+1,q+sides+2)); F.append((q,q+sides+2,q+1))
    ts=np.linspace(0,Lb,int(Lb/step)+1)
    for k in range(3):
        C=centre(k,ts); T=np.gradient(C,ts,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); q=scale(ts)*(1+.05*np.sin(ts*310/kk+k*2)); tube(C,T,at(D,ts),rw*q,rd*q,ts,k*.25+.005,k*.25+.245,0,1)
    e=scale(np.array([Lb]))[0]; tt=np.linspace(-.0035,.0035,8)*kk; t0=Lb-.001*kk+tt; bulge=1+.12*np.abs(np.sin(tt/.0035/kk*np.pi*1.5)); r=.94*(a+rw)*e*.86*bulge; r[[0,-1]]*=.6
    tube(at(fine,t0),at(A,t0),at(D,t0),r,r*.85,t0,.76,.99,0,.09)
    for j in range(5):
        ang=j*2*np.pi/5+.4; tl=np.linspace(0,1,8); ln=tail*rng.uniform(.75,1); t1=Lb+tl*ln; off=.0028*kk*np.interp(tl,[0,.3,.7,1],[.7,1.15,.9,.35])
        C=at(fine,t1)+at(X,t1)*(off*np.cos(ang))[:,None]+at(D,t1)*(off*np.sin(ang))[:,None]; w=.0036*kk*np.interp(tl,[0,.35,.75,1],[.8,1,.65,.06]); T=np.gradient(C,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); tube(C,T,at(D,t1),w,w*.8,t1,.76+j*.046,.76+j*.046+.044,.12,1)
    V,UV,S=np.concatenate(V),np.concatenate(UV),np.concatenate(S); F=np.array(F)
    H,Wd=2048,1024; dark,mid,light=[np.array(c,float) for c in cols]; v=np.arange(H)/H; u=np.arange(Wd)/Wd
    n=np.zeros((H,Wd))
    for fr,am in((90,.5),(200,.32),(420,.2)):
        g=rng.normal(size=(18,fr)); uu=(u*fr)%fr; i=uu.astype(int); f=uu-i; row=g[:,i]*(1-f)+g[:,(i+1)%fr]*f; vv=v*17; k=vv.astype(int); h=(vv-k)[:,None]; h=h*h*(3-2*h); n+=am*(row[k]*(1-h)+row[np.minimum(k+1,17)]*h)
    shade=np.ones((H,Wd))
    for k in range(3):
        c0,c1=int(k*.25*Wd),int((k+1)*.25*Wd); th=2*np.pi*np.arange(c1-c0)/(c1-c0); t=v*Lb; C=centre(k,t); T=np.gradient(C,t,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); Dn=at(D,t); W=np.cross(T,Dn); W/=np.linalg.norm(W,axis=1,keepdims=True); Dn=np.cross(W,T); q=scale(t)
        G=C[:,None]+W[:,None]*(rw*q[:,None]*np.cos(th))[...,None]+Dn[:,None]*(rd*q[:,None]*np.sin(th))[...,None]
        near=np.full(G.shape[:2],1e9)
        for m in range(3):
            if m==k: continue
            for dt in np.linspace(-.006,.006,9)*kk:
                tc=np.clip(t+dt,0,Lb); O=centre(m,tc); dd=G-O[:,None]; near=np.minimum(near,np.sqrt(((dd@X[200])/rw)**2+((dd@D[200])/rd)**2))
        shade[:,c0:c1]=.56+.44*np.clip((near-.75)/.75,0,1)**.8
    shade[:,768:]*=np.interp(v,[0,.12,.2,1],[1,.5,.9,1])[:,None]
    m=np.clip(.5+.2*n,0,1)[...,None]; col=np.where(m<.5,dark+(mid-dark)*m*2,mid+(light-mid)*(m*2-1))
    tie=(slice(0,int(.1*H)),slice(768,1024)); col[tie]=np.array([74,50,33])*(1+.16*np.sin(v[:int(.1*H)]*900)[:,None,None]+.06*n[tie][...,None]); shade[tie]=1
    Image.fromarray(np.clip(col*shade[...,None],0,255).astype(np.uint8)).save(out+"_albedo.png")
    gx=np.gradient(n,axis=1)*2.2; gy=np.gradient(n,axis=0)*2.2; N=np.stack([-gx,gy,np.ones_like(n)],-1); N/=np.linalg.norm(N,axis=-1,keepdims=True); Image.fromarray(((N*.5+.5)*255).astype(np.uint8)).save(out+"_normal.png")
    return V,F,UV,S,full
