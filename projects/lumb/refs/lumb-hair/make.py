import sys,numpy as np, braid
who=sys.argv[1]; h=np.load("out/%s_head.npz"%who); d=np.load("out/%s_depth.npz"%who); V,F=h["V"],h["F"]; Z,C,R,X0,z1=d["Z"],d["C"],float(d["R"]),float(d["X0"]),float(d["z1"])
cfg=dict(alma=dict(z=[.899,.89,.88,.87,.86,.85,.84,.83],x=[-.0012,-.0015,-.001,-.0004,-.0002,-.0003,-.0008,-.001],w=[.029,.033,.029,.0272,.0232,.0205,.0195,.019],pin=.848,period=.040,a=.0050,b=-.0032,rw=.0056,rd=.0050,tail=.026,n=8,cut=.889,rad=.0095,step=.0026),
 elias=dict(z=[.893,.885,.88,.87,.86,.85,.84,.83],x=[-.0045,-.0045,-.004,-.0042,-.0038,-.004,-.0036,-.0034],w=[.018,.019,.0162,.0138,.0118,.0112,.0108,.0105],pin=.850,period=.0275,a=.0029,b=-.0019,rw=.0033,rd=.0029,tail=.015,n=5,cut=.884,rad=.0055,step=.0017))[who]
z,x,w=[np.array(cfg[k]) for k in"zxw"]; base=2*(cfg["a"]+cfg["rw"]); dep=abs(cfg["b"])+cfg["rd"]
out=[]
for zz,xx,ww in zip(z,x,w):
    r=int((z1-zz)*R); c0,c1=int((X0-xx-ww*.35)*R),int((X0-xx+ww*.35)*R); out.append(np.percentile(Z[r-12:r+12,c0:c1],80))
y=np.array(out)-dep*np.minimum(w/base,1.25)*.8; P=np.stack([x,y,z],1)
if who=="alma":
    s=np.load("out/alma_src.npz")["path"]; s=s[s[:,2]<.822]; s[:,0]=P[-1,0]; s[:,1]=np.maximum.accumulate(s[:,1]); P=np.vstack([P,s]); lowr=P[:,2]<.85; P[lowr]=np.c_[np.full(lowr.sum(),-.0008),braid.smooth(P[lowr],10)[:,1:]]; hide=set(np.load("out/alma_src.npz")["hide"].tolist())
else:
    k=P[:,2]>.846; e=P[k]; zz=np.arange(.838,.788,-.008); P=np.vstack([e,np.stack([np.full(len(zz),-.0036),np.interp(zz,[.79,.82,.846],[.0695,.0690,e[-1,1]]),zz],1)]); hide=set()

if who=="alma":
    k=P[:,2]<.875; P[k,0]=-.0008; P[k,1]=np.interp(P[k,2],[.845,.875],[.0682,np.interp(.875,P[::-1,2],P[::-1,1])]); hide|=set(np.flatnonzero((V[:,2]>.8)&(V[:,2]<.848)&(np.abs(V[:,0])<.016)&(V[:,1]>.055)).tolist())
P=braid.smooth(P,2); Pp,t=braid.resample(P,300); L=t[-1]; Lb=L-cfg["tail"]
pr=np.interp(Pp[:,2],z[::-1],w[::-1])/base*1.05; pr=np.where(Pp[:,2]<.835,pr*np.interp(t/Lb,[.45,1],[1,.75]),pr); pr[t<.004]*=np.interp(t[t<.004],[0,.004],[.8,1])
xs=np.interp(V[:,2],z[::-1],x[::-1]); ws=np.interp(V[:,2],z[::-1],w[::-1]); yo=np.interp(V[:,2],z[::-1],np.array(out)[::-1]); lo=.80 if who=="elias" else .82; dd=.0062 if who=="elias" else .0125
m=(V[:,2]<cfg["cut"])&(V[:,2]>lo)&(np.abs(V[:,0]-xs)<ws*.5)&(V[:,1]>yo-dd)
if who=="elias": m&=(V[:,2]>.846)|(V[:,1]>.0655)
hide|=set(np.flatnonzero(m).tolist()); used=set(F.ravel().tolist()); hide=np.array(sorted(hide&used))
r0,r1=int((z1-.888)*R),int((z1-.85)*R); q=[]
for r in range(r0,r1,4):
    zz=z1-r/R; xx=np.interp(zz,z[::-1],x[::-1]); ww=np.interp(zz,z[::-1],w[::-1])*.42; q.append(C[r,int((X0-xx-ww)*R):int((X0-xx+ww)*R)])
c=np.concatenate(q).astype(float); c=c[np.argsort(c.sum(1))]; n=len(c); cols=[c[int(n*f)-60:int(n*f)+60].mean(0) for f in(.4,.75,.96)]
Vb,Fb,UV,S,_=braid.build(P,"out/%s_braid"%who,cols,cfg["period"],cfg["a"],cfg["b"],cfg["rw"],cfg["rd"],tail=cfg["tail"],step=cfg["step"],prof=(t/Lb,pr))
fi,s=braid.resample(P,400); sp=np.interp(-cfg["pin"],-fi[:,2],s); at=np.r_[0,np.linspace(sp,s[-1],cfg["n"])]; J=np.stack([np.interp(at,s,fi[:,k]) for k in range(3)],1)
np.savez("out/%s_braid.npz"%who,V=Vb,F=Fb,UV=UV,S=S,J=J,hide=hide,rad=cfg["rad"]); print(who,"tris",len(Fb),"bones",len(J)-1,"hidden verts",len(hide),"colours",np.round(cols).tolist())
