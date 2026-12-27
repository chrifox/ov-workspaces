import numpy as np,math
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter1d as G1
for who,s in(("elias",1.9212783163439777),("alma",1.8356301638986765)):
    z=np.load(f"gear/wrap_{who}.npz"); V=z["V"]*s; W=z["W"]; fem=who=="alma"; ACC=np.array([.022,.105,.175]) if fem else np.array([.21,.050,.021]); ROPE=np.array([.24,.17,.095])
    out={k:dict(V=[],F=[],UV=[],col=[]) for k in("wrap","rope")}
    def add(mat,G,uv,col):      # closed ring x profile grid
        o=out[mat]; k=sum(len(q) for q in o["V"]); n,m=G.shape[:2]; o["F"]+=[(k+i*m+j,k+((i+1)%n)*m+j,k+((i+1)%n)*m+(j+1)%m,k+i*m+(j+1)%m) for i in range(n) for j in range(m if mat=="rope" else m-1)]; o["V"].append(G.reshape(-1,3)); o["UV"].append(uv.reshape(-1,2)); o["col"].append(col.reshape(-1,3))
    def cord(P,r,k=6,closed=False):
        P=np.asarray(P); t=np.gradient(P,axis=0); t/=np.linalg.norm(t,axis=1)[:,None]; u=np.cross(t[0],[.3,.2,.93]); G=[]
        for i in range(len(P)): u=u-(u@t[i])*t[i]; u/=np.linalg.norm(u); v=np.cross(t[i],u); a=np.arange(k)/k*2*np.pi; G.append(P[i]+r*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*v))
        G=np.array(G); o=out["rope"]; b=sum(len(q) for q in o["V"]); n=len(P); o["F"]+=[(b+i*k+j,b+(i+1)*k+j,b+(i+1)*k+(j+1)%k,b+i*k+(j+1)%k) for i in range(n-1) for j in range(k)]+[tuple(b+j for j in range(k))[::-1],tuple(b+(n-1)*k+j for j in range(k))]; o["V"].append(G.reshape(-1,3)); o["UV"].append(np.stack(np.meshgrid(np.arange(n)*.004,np.arange(k)*.002,indexing="ij"),2).reshape(-1,2)); o["col"].append(np.tile(ROPE,(n*k,1))*(1+.25*np.sin(np.arange(n*k)*1.3))[:,None])
    for side in(1,-1):
        A=V[V[:,0]*side>0]; c=A.mean(0); ax=np.linalg.svd(A-c,full_matrices=False)[2][0]; ax*=np.sign(ax[0]*side); e1=np.cross(ax,[0,0,1.]); e1/=np.linalg.norm(e1); e2=np.cross(e1,ax); t=(A-c)@ax; ang=np.arctan2((A-c)@e2,(A-c)@e1); r=np.hypot((A-c)@e2,(A-c)@e1); n=56; th=np.arange(n)/n*2*np.pi-np.pi
        for end in(1,-1):
            rim=(t*end).max()+.0015; dt=np.array([.0045,.0,-.0015,.0005,.006,.0125,.019,.0245,.0265,.0262]); dr=np.array([-.0075,-.005,-.001,.0026,.0040,.0030,.0040,.0032,.0008,-.003]); R=np.zeros((n,len(dt)))
            for i in range(n):
                da=np.abs((ang-th[i]+np.pi)%(2*np.pi)-np.pi)<.20
                for j,q in enumerate(dt):
                    d=np.abs(t*end-(rim-q)); m_=da&(d<max(.005,d[da].min()+.004)); R[i,j]=r[m_].max()
            R=G1(np.maximum(R,G1(R,1,axis=0,mode="wrap")),2.2,axis=0,mode="wrap"); R[:,:]=G1(R,1.2,axis=1,mode="nearest"); rag=.0011*np.sin(th*7+end)+.0007*np.sin(th*17)
            P=lambda q,rr,a:c+ax*end*(rim-q)+rr*(np.cos(a)*e1+np.sin(a)*e2); G=np.array([[P(dt[j]+(rag[i] if j>6 else 0),R[i,j]+dr[j]+.0004*math.sin(th[i]*23+j),th[i]) for j in range(len(dt))] for i in range(n)])
            uv=np.stack(np.meshgrid(np.r_[th]*.04,np.cumsum(np.r_[0,np.hypot(np.diff(dt),np.diff(dr))]),indexing="ij"),2); sh=np.array([.45,.6,.9,1.12,1.05,.72,1.05,1.15,.95,.5]); col=np.tile((sh[:,None]*ACC*np.array([.80,.92,.95]))[None],(n,1,1))*(1+.12*np.sin(th*5+1))[:,None,None]
            add("wrap",G if end*side>0 else G[:,:],uv,col)
            jr=lambda q:np.array([np.interp(q,dt[2:9],R[i,2:9]+dr[2:9]) for i in range(n)])
            tw=np.linspace(0,2*np.pi*2.0,int(n*2.0)); ta=-np.pi+tw; kn=1.2 if side>0 else np.pi-1.2; q_=.0095+.0056*(tw/tw[-1]); rr=np.array([np.interp(((a-kn*0+kn+np.pi)%(2*np.pi)),np.r_[th+np.pi,2*np.pi],np.r_[jr(q),jr(q)[0]]) for a,q in zip(tw,q_)])
            cord([P(q,x+.0010,a+kn) for a,q,x in zip(tw,q_,rr)],.0019)
            kr=rr[0]+.0030; cord([P(.0125+.0034*math.cos(x),kr+.0012*math.sin(2*x),kn+.075*math.sin(x)) for x in np.linspace(0,5.9,14)],.0021)
            for e in(-1,1): z_=np.linspace(0,1,8); cord([P(.0125+.022*x,np.interp((kn+e*(.05+.16*x)+np.pi)%(2*np.pi),th+np.pi,jr(min(.0125+.022*x,.0245)))+.0024+(.0018*math.sin(x*3)) ,kn+e*(.05+.16*x)) for x in z_],.0017)
    sv={}
    tr=cKDTree(V)
    for k,o in out.items():
        X=np.concatenate(o["V"]); d,j=tr.query(X,k=5); w=1/(d+.002)[...,None]; ww=(W[j]*w).sum(1); ww/=ww.sum(1)[:,None]; sv.update({k+"_V":X,k+"_W":ww,k+"_UV":np.concatenate(o["UV"]),k+"_col":np.concatenate(o["col"])}); sv[k+"_F"]=np.array([list(f)+[-1]*(6-len(f)) for f in o["F"]])
    np.savez(f"gear/hems_{who}.npz",names=z["names"],**sv); print(who,"added triangles",sum(len(f)-2 for o in out.values() for f in o["F"]))
