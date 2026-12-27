import numpy as np,sys,math
who=sys.argv[1]; fem=who=="alma"; FR=100
R="B:/Users/confo/nedo-vest-trial/"+("alma_game" if fem else "game2")+"/data/"
m=np.load(R+"motion.npz"); o=np.load(R+"mesh_outfit.npz"); PL=np.load(R+"played.npz")["positions"]; f0=np.load(R+"bonesfit_part0.npz")
sk=np.load(R+"skin.npz"); bn=[str(x) for x in np.load(R+"bones.npz")["names"]]; lab=m["labels"]
nv=int((o["comp"]==0).sum()); T=o["tris"].astype(int); V=m["vest"][FR]; rx=m["vest_rest"][:,0]
d=V[rx>.15].mean(0)-V[rx<-.15].mean(0); yaw=math.atan2(d[1],d[0]); C=V.mean(0)*[1,1,0]
c_,s_=math.cos(yaw),math.sin(yaw); Q=np.array([[c_,s_,0],[-s_,c_,0],[0,0,1.]])   # world -> local rows
loc=lambda P:(P-C)@Q.T; wor=lambda P:P@Q+C
def vnorm(P,F):
    n=np.cross(P[F[:,1]]-P[F[:,0]],P[F[:,2]]-P[F[:,0]]); N=np.stack([sum(np.bincount(F[:,k],n[:,a],len(P)) for k in range(3)) for a in range(3)],1); return N/np.maximum(np.linalg.norm(N,axis=1),1e-12)[:,None]
O=loc(PL[FR].astype(float)); ON=vnorm(O,T); TV,TN=O[:nv],ON[:nv]
if ((TV-TV.mean(0))*TN).sum(1).mean()<0: ON=-ON; TN=ON[:nv]; FL=-1
else: FL=1
body=loc(m["body"][FR].astype(float)); BF=m["body_tri"].astype(int); BN=vnorm(body,BF); bw=sk["body_weights"]
if ((body-body.mean(0))*BN).sum(1).mean()<0: BN=-BN
arm=np.array([any(k in n for k in("Arm","Hand","Head")) and "Shoulder" not in n for n in bn]); tor=(bw[:,arm].sum(1)<.35)&(body[:,2]>.8)
CV=np.r_[TV,body[tor]]; CN=np.r_[TN,BN[tor]]; TH=np.r_[np.full(nv,.0045),np.zeros(tor.sum())]
def near(P,k=1,V=CV):
    r=[]
    for p in np.atleast_2d(P): d2=((V-p)**2).sum(1); r.append(np.argpartition(d2,k)[:k])
    return np.array(r)
def smooth(A,n,closed):
    A=np.array(A,float)
    for _ in range(n):
        B=np.concatenate([A[-1:],A,A[:1]]) if closed else np.concatenate([A[:1],A,A[-1:]]); A=(B[:-2]+2*B[1:-1]+B[2:])/4
    return A
def resample(P,step,closed):
    P=np.r_[P,P[:1]] if closed else P; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; n=max(int(s[-1]/step),3); t=np.linspace(0,s[-1],n+1); t=t[:-1] if closed else t
    return np.stack([np.interp(t,s,P[:,k]) for k in range(3)],1)
def hull(p):
    p=p[np.lexsort((p[:,1],p[:,0]))]; H=[]
    for q in(p,p[::-1]):
        h=[]
        for x in q:
            while len(h)>1 and (h[-1][0]-h[-2][0])*(x[1]-h[-2][1])-(h[-1][1]-h[-2][1])*(x[0]-h[-2][0])<=0: h.pop()
            h.append(x)
        H+=h[:-1]
    return np.array(H)
def loop(p0,n,sel=None):
    n=n/np.linalg.norm(n); V=CV+CN*TH[:,None]; k=np.abs((V-p0)@n)<.006
    if sel is not None: k&=sel(V)
    e1=np.cross(n,[0,1,0.]); e1/=np.linalg.norm(e1); e2=np.cross(n,e1); q=V[k]-p0; h=hull(np.c_[q@e1,q@e2]); return smooth(resample(p0+h[:,:1]*e1+h[:,1:]*e2,.01,True),3,True)
def frames(P,closed):
    t=np.roll(P,-1,0)-np.roll(P,1,0)
    if not closed: t[0]=P[1]-P[0]; t[-1]=P[-1]-P[-2]
    t/=np.linalg.norm(t,axis=1)[:,None]; i=near(P,60); n=CN[i].mean(1); n=smooth(n,8,closed); n-=(n*t).sum(1)[:,None]*t; n/=np.linalg.norm(n,axis=1)[:,None]; return t,n,np.cross(t,n)
def lift(P,w,clear,closed):
    for it in range(3):
        t,n,b=frames(P,closed); need=np.full(len(P),-1.)
        for i in range(len(P)):
            D=CV+CN*TH[:,None]-P[i]; a,s,h=D@t[i],D@b[i],D@n[i]; k=(np.abs(a)<.008)&(np.abs(s)<w/2+.003)&(np.abs(h)<.05); need[i]=h[k].max()+clear if k.any() else 0
        need=np.maximum(need,0); g=smooth(np.maximum.reduce([np.roll(need,1),need,np.roll(need,-1)]),2,closed); P=P+n*g[:,None]
    t,n,b=frames(P,closed); return P,t,n,b
def noise(P,f=40,s=0): P=P*f+s; return (np.sin(P[:,0]+1.7*np.sin(P[:,1]*.7))*np.sin(P[:,1]*1.1+P[:,2]*.6)*np.sin(P[:,2]*.9+1.3))
parts=[]
def add(P,F,UV,mat,col,bone="strap",w=None): parts.append(dict(V=np.asarray(P,float),F=F,UV=np.asarray(UV,float),mat=mat,col=np.asarray(col,float)*np.ones((len(P),1)) if np.ndim(col)==1 else np.asarray(col,float),bone=bone))
def grid(nu,nv_,cu=False,cv=False,off=0):
    F=[]
    for i in range(nu if cu else nu-1):
        for j in range(nv_ if cv else nv_-1): a,b=(i+1)%nu,(j+1)%nv_; F.append((off+i*nv_+j,off+a*nv_+j,off+a*nv_+b,off+i*nv_+b))
    return F
def band(P,n,b,w,t,mat,tint,closed=False,bone="strap",rag=0,z0=0,edge=.62):
    w=np.broadcast_to(np.asarray(w,float),(len(P),)); prof=[(-.5,0,edge),(-.5,.6,edge*1.1),(-.44,1,1.18),(-.2,1.04,1),(0,1.05,1),(.2,1.04,1),(.44,1,1.18),(.5,.6,edge*1.1),(.5,0,edge)]; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]
    X=[];U=[];K=[]
    for j,(a,h,c) in enumerate(prof):
        ww=w*(1+rag*np.sin(s*900*(1+.3*np.sign(a))+3*a)*np.sin(s*370+a)); X.append(P+b*(a*ww)[:,None]+n*(z0+h*t)); U.append(np.c_[np.full(len(P),(a+.5)*w.mean()),s]); K.append(c)
    k=len(prof); X=np.stack(X,1).reshape(-1,3); U=np.stack(U,1).reshape(-1,2); col=np.tile(np.array(K)[:,None]*np.array(tint)[None],(len(P),1))*(1+.16*noise(X,55))[:,None]
    F=grid(len(P),k,closed,True)
    if not closed: F+=[tuple(range(k))[::-1],tuple((len(P)-1)*k+q for q in range(k))]
    add(X,F,U,mat,col,bone)
def tube(P,r,mat,tint,bone="strap",closed=False,k=7,twist=0):
    P=np.asarray(P,float); t=np.roll(P,-1,0)-np.roll(P,1,0)
    if not closed: t[0]=P[1]-P[0]; t[-1]=P[-1]-P[-2]
    t/=np.linalg.norm(t,axis=1)[:,None]; u=np.cross(t[0],[.31,.2,.93]); u/=np.linalg.norm(u); X=[];U=[];s=0; r=np.broadcast_to(r,(len(P),))
    for i in range(len(P)):
        u=u-(u@t[i])*t[i]; u/=np.linalg.norm(u); v=np.cross(t[i],u); s+=np.linalg.norm(P[i]-P[i-1]) if i else 0
        for j in range(k): a=2*math.pi*j/k+twist*s; X.append(P[i]+r[i]*(math.cos(a)*u+math.sin(a)*v)); U.append((j/k*.03,s))
    X=np.array(X); col=np.array(tint)[None]*(1+.18*noise(X,90))[:,None]
    if twist: col=col*np.tile(.72+.45*(np.arange(k)%3>0),len(P))[:,None]
    F=grid(len(P),k,closed,True)
    if not closed: F+=[tuple(range(k))[::-1],tuple((len(P)-1)*k+q for q in range(k))]
    add(X,F,U,mat,col,bone)
def sheet(G,t,mat,tint,bone):   # G nu x nv x 3 grid, thickened outward
    nu,nw=G.shape[:2]; du=np.gradient(G,axis=0); dv=np.gradient(G,axis=1); n=np.cross(du,dv); n/=np.maximum(np.linalg.norm(n,axis=2),1e-9)[...,None]; A=G.reshape(-1,3); B=(G+n*t).reshape(-1,3); k=nu*nw
    F=[f[::-1] for f in grid(nu,nw)]+grid(nu,nw,off=k); e=[(i*nw,(i+1)*nw) for i in range(nu-1)][::-1]
    rim=[i*nw for i in range(nu)]+[(nu-1)*nw+j for j in range(1,nw)]+[i*nw+nw-1 for i in range(nu-2,-1,-1)]+[j for j in range(nw-2,0,-1)]
    F+=[(rim[i],rim[(i+1)%len(rim)],rim[(i+1)%len(rim)]+k,rim[i]+k) for i in range(len(rim))]; X=np.r_[A,B]; ed=np.ones(k); ed[rim]=1.25
    uv=np.stack(np.meshgrid(np.arange(nu)*np.linalg.norm(du,axis=2).mean(),np.arange(nw)*np.linalg.norm(dv,axis=2).mean(),indexing="ij"),2).reshape(-1,2); add(X,F,np.r_[uv,uv],mat,np.r_[ed*.6,ed][:,None]*np.array(tint)*(1+.17*noise(X,45))[:,None],bone)
LE=np.array([.105,.052,.027]); LD=LE*.75; ACC=np.array([.022,.105,.175]) if fem else np.array([.21,.050,.021]); ROPE=np.array([.24,.17,.095]); WOOL=np.array([.105,.085,.063]) if fem else np.array([.118,.088,.060]); WOOD=np.array([.30,.18,.085])
piv={}
def item(name,P,n,Pb=None):
    n=n*[1,1,0]; n/=np.linalg.norm(n); M=np.stack([np.cross(n,[0,0,1.]),n,[0,0,1.]],1); piv[name]=(np.array(P,float),M); return lambda X:np.asarray(X)@M.T+P
def at(P,x,front=True): k=P[:,1]<CY if front else P[:,1]>CY; q=np.where(k)[0]; return q[np.abs(P[q,0]-x).argmin()]
CY=TV[(TV[:,2]>1.0)&(TV[:,2]<1.2),1].mean(); sg=1 if fem else -1
# main strap
A0=np.array([sg*(.112 if fem else .140),CY,1.45 if fem else 1.50]); B0=np.array([-sg*.19,CY,1.00 if fem else 1.03]); dd=B0-A0; n0=np.cross(dd,[0,1,0.])
W=.042 if fem else .056; S,t,n,b=lift(loop(A0,n0),W,.004,True); i0=at(S,-.010 if fem else .035)
S=np.roll(S,-i0,0); S,t,n,b=lift(S,W,.004,True); L=len(S); gap=0 if fem else 2; idx=np.arange(gap,L-gap); band(S[idx],n[idx],b[idx],W,.0045,"leather",LE,closed=fem)
top=S[:,2].argmax(); up=1 if S[4,2]>S[0,2] else -1; seq=[(k*up)%L for k in range(5,L)]; ti=seq.index(top); e_=next((k for k in range(ti,len(seq)) if S[seq[k],2]<1.17),len(seq)); order=np.array(seq[:e_]); sB=S[order]
band(sB,n[order],b[order],W*.60,.0022,"wrap",ACC,rag=.10,z0=.0046,edge=.85)
for q in range(1,len(order)-1):     # big hand stitches
    i=order[q]
    if q%2==0:
        for e in(-1,1): c=S[i]+b[i]*e*W*.30; tube([c-b[i]*.0055*e+n[i]*.0062,c+n[i]*.0085,c+b[i]*.0055*e+n[i]*.0058],.0011,"rope",ROPE*1.1,k=4)
F0,t0,b0,nn=S[0],t[0]*up,b[0],n[0]
if not fem:
    a=np.linspace(0,2*math.pi,22,endpoint=False); tube(F0+nn*.009+(np.cos(a)[:,None]*b0+np.sin(a)[:,None]*t0)*.031,.0048,"iron",np.array([.07,.07,.075]),closed=True,k=8)
    for e in(1,-1): q=np.linspace(-1,1,9); c=F0+t0*e*.031; band(np.array([c+t0*e*.012*math.cos(x*1.5)*-1*0+t0*e*(.016*abs(x)-.004)+nn*(.009+.0085*(1 if x>0 else -1)*math.sqrt(max(0,1-abs(x)**3))) for x in q]),np.array([nn]*9),np.array([b0]*9),W*.8,.003,"leather",LE)
else:
    ax=b0*.93+t0*.36; ax/=np.linalg.norm(ax); q=np.linspace(-.034,.040,10); tube([F0+nn*.017+ax*x-t0*.004*(x/.04)**2 for x in q],[.0052,.0072,.0074,.0070,.0066,.006,.005,.0038,.0024,.0008],"plain",np.array([.42,.35,.23]),k=9)
    tube([F0+nn*(.017+.0105*math.cos(x))+t0*.0105*math.sin(x) for x in np.linspace(0,2*math.pi,14,endpoint=False)],.0032,"leather",LE*1.1,closed=True,k=6)
# keeper + hanging tail
kp=F0-t0*.045; j=(-up*4)%L; q=np.linspace(-1,1,11); band(np.array([S[j]+b[j]*x*(W/2+.004)+n[j]*(.004+.006*math.sqrt(1-abs(x)**6)) for x in q]),np.array([n[j]*(1-abs(x)*.6)+b[j]*x*.6 for x in q]),np.array([t[j]]*11),.016,.003,"leather",LD)
tp=S[j]+n[j]*.012; f=item("tail",tp,n[j]); tl=.085 if fem else .15; z=np.linspace(.01,-tl,14); tw=(W*.62)*np.where(z<-tl+.02,(z+tl)/.02*.8+.2,1); X=np.c_[.004*np.sin(z*30),.003+.004*np.sin(z*22),z]; band(f(X),np.tile(piv["tail"][1][:,1],(14,1)),np.tile(piv["tail"][1][:,0],(14,1)),tw,.0032,"leather",LE*1.05,bone="tail")
# hip strap
if fem: H,ht,hn,hb=S,t,n,b
else:
    HW=.034; nh=np.array([-.13,.10,1.]); H,ht,hn,hb=lift(loop(np.array([0,CY,1.085]),nh,lambda V:(V[:,2]>.98)&(V[:,2]<1.2)),HW,.004,True); band(H,hn,hb,HW,.004,"leather",LD,closed=True,bone="belt")
hw=W if fem else HW
def loops(f,xs,h0,bone,w=.016):
    for x in xs:
        p=np.array([(x,.011+.002,-h0-.022),(x,.0115,-h0),(x,.0105,-hw*.3),(x,.0095,hw*.35),(x,.006,hw/2+.0035),(x,.0,hw/2+.0055),(x,-.0035,hw/2+.002)]); M=piv[bone][1]; nr=np.array([(0,1,0)]*4+[(0,.6,.8),(0,0,1),(0,-.7,.7)])@M.T; band(f(p),nr,np.tile(M[:,0],(7,1)),w,.0028,"leather",LE*.95,bone=bone); tube(f([(x,.0135,-h0-.012),(x,.0172,-h0-.012)]),.0035,"iron",np.array([.2,.19,.18]),bone=bone,k=6)
def flat(P,n,w,h,dp,seed):
    f=item("satchel",P,n); h0=hw/2+.012; nu,nw=26,20; vs=np.linspace(0,1,nw); G=np.zeros((nu,nw,3))
    def end(v): return np.sqrt(np.maximum(0,1-np.maximum(0,(v-.70)/.30)**2.6))
    def surf(a,v):
        e=end(v); hx=w/2*(.86+.16*v)*np.maximum(e,.02); dy=dp*(.42+.58*np.sin(np.pi*np.minimum(.18+v*.72,1)))*np.maximum(e**.6,.05); ca,sa=np.cos(a),np.sin(a); x=hx*np.sign(ca)*np.abs(ca)**.62; y=np.where(sa>0,dy*np.abs(sa)**.72,-dy*.10*np.abs(sa)**.72)
        return np.stack([x,.004+dp*.10+y+.002*np.sin(x*90+v*7+seed),-h0-h*v-.004*np.sin(np.pi*v)*np.cos(x*30+seed)],-1)
    a=np.linspace(0,2*np.pi,nu,endpoint=False); G=surf(a[:,None],vs[None]); X=G.reshape(-1,3); F=[q[::-1] for q in grid(nu,nw,True)]+[tuple(i*nw for i in range(nu))]
    uv=np.stack([np.broadcast_to(a[:,None]/(2*np.pi)*2*(w+dp),(nu,nw)),np.broadcast_to(vs[None]*h,(nu,nw))],2).reshape(-1,2); dark=1-.38*np.exp(-((np.abs(np.sin(a))[:,None]-.0)/.25)**2)-.2*vs[None]**3; add(f(X),F,uv,"leather",(dark.reshape(-1,1)*LE*1.12)*(1+.2*noise(X,38,seed))[:,None],"satchel")
    ga=np.linspace(np.pi*.985,np.pi*.015,17); u=np.linspace(-1,1,17); gv=np.linspace(0,1,12); fl=.50
    fr_=np.stack([surf(ga,np.full(17,max(0,(g-.12)/.88)*fl*1.0)*(1-.16*np.abs(u)**4*g)+.012*np.sin(u*7+seed)*g**3) for g in gv],1)
    ny=np.array([0,1.,0]); fr_[...,1]+=.0035; fr_[...,0]*=1.035; bk=fr_[:,0].copy(); bk[:,1]=.002; bk[:,2]+=.005; md=(bk+fr_[:,0])/2; md[:,2]=-h0+.010; G2=np.stack([bk,md]+[fr_[:,i] for i in range(12)],1); sheet(f(G2.reshape(-1,3)).reshape(G2.shape),.0035,"leather",LE*.98,"satchel")
    s0=surf(np.array([np.pi/2]),np.array([fl]))[0]+[0,.008,0]
    if fem:
        band(f(np.array([s0+[0,.003,.035],s0+[0,.004,.01],s0+[0,.003,-.012],s0+[0,.001,-.04]])),np.tile(piv["satchel"][1][:,1],(4,1)),np.tile(piv["satchel"][1][:,0],(4,1)),.014,.003,"leather",LD,bone="satchel"); tube(f([s0+[-.02,.008,-.004],s0+[0,.010,-.002],s0+[.02,.008,-.004]]),.0042,"leather",LE*1.2,bone="satchel")
    else:
        tube(f([s0+[.011*math.cos(x),.004,.009*math.sin(x)] for x in np.linspace(0,6.28,10,endpoint=False)]),.0026,"rope",ROPE,bone="satchel",closed=True,k=5)
        for e in(-1,1): tube(f([s0+[0,.005,0],s0+[e*.008,.008,-.018],s0+[e*.011,.004,-.045]]),.0022,"rope",ROPE*.95,bone="satchel",k=5)
    pa=np.array([[surf(np.array([math.pi/2-.62*sg*-1*0-.42+.0+.36*x]),np.array([.74+.13*y]))[0]+[0,.0022,0] for y in np.linspace(-1,1,6)] for x in np.linspace(1,-1,6)]); sheet(f(pa.reshape(-1,3)).reshape(6,6,3),.0016,"wrap",ACC*.7+.02,"satchel")
    k=np.linspace(math.pi*1.0,0,2)
    vv=np.linspace(.06,.97,20); 
    for e in(math.pi*.80,math.pi*.20):
        for v0 in vv[8:18]: 
            p0,p1=surf(np.array([e]),np.array([v0]))[0],surf(np.array([e]),np.array([v0+.026]))[0]; tube(f([p0+[0,.0022,0],(p0+p1)/2+[0,.0036,0],p1+[0,.0022,0]]),.0011,"rope",ROPE,bone="satchel",k=4)
    loops(f,(-w*.27,w*.27),h0,"satchel")
def roundp(P,n,r):
    f=item("herbs",P,n); h0=hw/2+.020; pr=[(.0,.62),(.006,.66),(.014,.50),(.020,.36),(.026,.38),(.036,.60),(.052,.86),(.070,.99),(.086,1.0),(.100,.90),(.112,.66),(.119,.36),(.121,.04)]; sc=r/.036; na=28; a=np.linspace(0,2*np.pi,na,endpoint=False); X=[]
    for j,(z,q) in enumerate(pr): ru=(.20 if z<.018 else .09*max(0,1-(z-.018)/.05)); rr=r*q*(1+ru*np.cos(a*9)); X.append(np.c_[rr*np.cos(a),r*.92+.004+rr*np.sin(a)*.92,np.full(na,-h0-z*sc)-(.003*np.cos(a*9+1) if z<.01 else 0)])
    X=np.stack(X,1); k=len(pr); cl=np.tile([.7,1.1,.85,.5,.6,.95,1.05,1.1,1.05,.95,.8,.7,.65],na); add(f(X.reshape(-1,3)),[q[::-1] for q in grid(na,k,True)],np.stack([np.broadcast_to(a[:,None]*r,(na,k)),np.broadcast_to(np.array([p[0] for p in pr])[None]*sc,(na,k))],2).reshape(-1,2),"leather",(cl[:,None]*LE*1.1)*(1+.2*noise(X.reshape(-1,3),50))[:,None],"herbs")
    c=np.array([0,r*.92+.004,-h0-.021*sc]); tube(f([c+[r*.43*math.cos(x),r*.42*math.sin(x),0] for x in np.linspace(0,6.28,16,endpoint=False)]),.0026,"rope",ROPE,bone="herbs",closed=True,k=5)
    for e in(-1,1): tube(f([c+[0,r*.42,0],c+[e*.007,r*.62,-.012],c+[e*.013,r*.98,-.035],c+[e*.013,r*1.05,-.052]]),.002,"rope",ROPE*.95,bone="herbs",k=5)
    p=np.array([(0,.012,-h0-.012),(0,.0125,-hw*.4),(0,.010,hw*.3),(0,.006,hw/2+.0035),(0,0,hw/2+.0055),(0,-.0035,hw/2+.002)]); M=piv["herbs"][1]; band(f(p),np.array([(0,1,0)]*3+[(0,.6,.8),(0,0,1),(0,-.7,.7)])@M.T,np.tile(M[:,0],(6,1)),.013,.0028,"leather",LE*.95,bone="herbs")
i2=at(H,-.062 if fem else -.030); st=1 if H[(i2+3)%len(H),0]<H[i2,0] else -1; i1=(i2+st*(11 if fem else 13))%len(H); flat(H[i1]+hn[i1]*.005,hn[i1],.145 if fem else .165,.165 if fem else .185,.034 if fem else .055,1.); roundp(H[i2]+hn[i2]*.005,hn[i2],.036 if fem else .042)
# bedroll
import os; r=.085 if fem else .090; Lh=.230 if fem else .250; zb=float(os.environ.get("ZB",0.95 if fem else 0.98)); k=(np.abs(CV[:,0])<Lh*.8)&(np.abs(CV[:,2]-zb)<r)&(CV[:,1]>CY); yb=max((CV[k,1]).max()+.0045,H[at(H,0,False)][1]+.006 if abs(H[at(H,0,False)][2]-zb)<r else 0)+.003
f=item("bedroll",np.array([0,yb+r,zb]),np.array([0,1.,0])); na,nx=44,40; xs=np.linspace(-1,1,nx); a=np.linspace(0,2*np.pi,na,endpoint=False); cx=(-.56,.56)
def rad(x,a): 
    p=1-.17*sum(np.exp(-((x-c)/.075)**2) for c in cx); puff=.035*np.cos(x*math.pi/.56*1.0+math.pi)*0+.03*np.sin(x*5+1)*np.sin(a*2+.6)+.018*np.sin(a*5+x*9); lipa=.10*np.exp(-(((a-4.4+np.pi)%(2*np.pi)-np.pi)/.16)**2); return r*(p+puff+lipa*(1-.0*x))
X=np.array([[(-Lh*x*(1+.012*math.sin(3*q)),rad(x,q)*math.sin(q),rad(x,q)*math.cos(q)) for q in a] for x in xs]); sh=np.array([[1-.35*sum(math.exp(-((x-c)/.06)**2) for c in cx)-.3*math.exp(-((q-4.15)/.10)**2) for q in a] for x in xs]); X_=X.reshape(-1,3)
add(f(X_),grid(nx,na,False,True),np.stack(np.meshgrid(xs*Lh,a*r,indexing="ij"),2).reshape(-1,2),"wool",(sh.reshape(-1,1)*WOOL)*(1+.13*noise(X_,120))[:,None],"bedroll")
for e in(1,-1):   # spiral ends
    nr=22; q=np.linspace(1,.0,nr); G=[];K=[]
    for x in q:
        ph=(x*4.0+e*a/(2*np.pi))%1; gr=np.exp(-((ph-.5)/.15)**2); rr=rad(e*-1.0*-1*(-1 if e<0 else 1),a)*x*(1 if x<1 else 1); G.append(np.c_[-e*(Lh*(1+.012*np.sin(3*a)*x)+.010*(1-x**6)-.013*gr*(x<.97)*(x>.06)),rr*np.sin(a),rr*np.cos(a)]); K.append(1.05-.72*gr*(x<.97)*(x>.06))
    G=np.array(G); F=grid(nr,na,False,True); F=F if e>0 else [z[::-1] for z in F]; F=[z[::-1] for z in F]; X_=G.reshape(-1,3); add(f(X_),F,X_[:,1:],"wool",(np.array(K).reshape(-1,1)*WOOL)*(1+.13*noise(X_,120))[:,None],"bedroll")
for c in cx:
    for o_ in(-.0068,.0068): tube(f([(-(Lh*c)+o_,(rad(c,q)+.0040)*math.sin(q),(rad(c,q)+.0040)*math.cos(q)) for q in a[::2]]),.0066,"rope",ROPE,bone="bedroll",closed=True,twist=110)
    for e,ln in((-1,.10),(1,.13)): z=np.linspace(0,1,9); tube(f(np.c_[-(Lh*c)+e*.014*np.sin(z*2.2),np.full(9,r*.52)+.012*np.sin(z*3),-r*.70-ln*z]),np.r_[[.0056]*8,.0074],"rope",ROPE*.95,bone="bedroll",twist=110)
    # hanger from strap
    xw=(piv["bedroll"][1]@[-(Lh*c),0,0])[0]; js=at(S,xw,False); top_=S[js]+n[js]*.009; e_=np.array([xw,yb+r,zb+rad(c,0)])
    if top_[2]>e_[2]+.02:
        z=np.linspace(0,1,16)[:,None]; hp=top_*(1-z)+e_*z
        for _ in range(40):
            q=near(hp,3); dd=np.array([((hp[u]-CV[q[u]]-CN[q[u]]*TH[q[u]][:,None])*CN[q[u]]).sum(1).min() for u in range(16)]); mv=np.maximum(.009-dd,0); mv[[0,-1]]=0; hp=hp+CN[q[:,0]]*mv[:,None]; hp[1:-1]=.5*hp[1:-1]+.25*(hp[2:]+hp[:-2])
        tube(resample(hp,.006,False),.0062,"rope",ROPE,bone="hang",twist=110)
        tube([S[js]+b[js]*(W/2+.006)*math.sin(q)+n[js]*(.004+.0105*math.cos(q)) for q in np.linspace(0,6.28,14,endpoint=False)],.0058,"rope",ROPE,closed=True)
# neck cord + stick
kb=np.abs(body[:,0])<.02; ch=1.385 if fem else 1.425; a=np.linspace(0,2*np.pi,40,endpoint=False); nz=1.485 if fem else 1.535
hz=(np.abs(body[:,2]-nz)<.02)&(bw[:,arm].sum(1)<.9)&(np.abs(body[:,0])<.12); nc=body[hz].mean(0); rr=np.abs(body[hz,0]).max()+.03; P=np.c_[nc[0]+rr*np.sin(a),nc[1]+rr*np.cos(a)*1.1,nz+.0-.06*(1-np.cos(a))/2]
nb=(body[:,2]>1.2)&(np.abs(body[:,0])<.2)&(bw[:,[i for i,x in enumerate(bn) if ("Arm" in x and "Shoulder" not in x) or "Hand" in x]].sum(1)<.4); BV=body[nb]; BNn=BN[nb]; bt=np.zeros(nb.sum())
pin=np.array([nc[0],0,ch]); q=body[nb&(np.abs(body[:,2]-ch)<.01)&(np.abs(body[:,0]-nc[0])<.02)]; pin[1]=q[:,1].min()-.003
for it in range(1500):
    P=.5*P+.25*(np.roll(P,1,0)+np.roll(P,-1,0)); P[:,2]-=.0002; P[20]=pin
    i=near(P,1,BV)[:,0]; dd=((P-BV[i])*BNn[i]).sum(1)-bt[i]-.0050; P+=BNn[i]*np.maximum(-dd,0)[:,None]
P=resample(P,.006,True)
for it in range(60):
    i=near(P,8,BV); w_=1/(((P[:,None]-BV[i])**2).sum(2)+1e-5); w_/=w_.sum(1)[:,None]; nn_=(BNn[i]*w_[...,None]).sum(1); nn_=smooth(nn_,10,True); nn_/=np.linalg.norm(nn_,axis=1)[:,None]; c0=(BV[i]*w_[...,None]).sum(1); dd=((P-c0)*nn_).sum(1); P=P+nn_*smooth(.0045-dd,8,True)[:,None]*.5; P=smooth(P,6,True)
print("neck cord closest mm",round(float((((P[:,None]-BV[near(P,4,BV)])*BNn[near(P,4,BV)]).sum(2)-bt[near(P,4,BV)]).min()*1000-2.2),1)); tube(P,.0022,"rope",ROPE*.8,bone="neck",closed=True,k=6); pin=P[P[:,1]<P[:,1].mean()]; pin=pin[pin[:,2].argmin()]; f=item("stick",pin+np.array([0,-.004,0]),np.array([0,-1.,0])); sl,sr=(.098,.0100) if fem else (.108,.0112)
for e in(-1,1): tube(f([(0,0,.004),(e*.006,.003,-.012),(e*(sr+.001),.004,-.032),(e*sr*.6,.004+sr,-.036)]),.002,"rope",ROPE*.8,bone="stick",k=5)
z=np.linspace(0,1,44); na=12; a=np.linspace(0,2*np.pi,na,endpoint=False); X=[];K=[]
for z_ in z:
    e=min(1,.72+z_*9,.72+(1-z_)*9); nt=sum(math.exp(-((z_-c)/.018)**2) for c in(.50,.60,.70,.80)); rr=sr*e*(1+.07*np.sin(3*a+z_*9)+.05*math.sin(z_*13)); cut=nt*np.maximum(0,np.sin(a+.5))**2*.42; rr=rr*(1-cut); X.append(np.c_[rr*np.cos(a)+.0025*math.sin(z_*5),.004+rr*np.sin(a),np.full(na,-.028-sl*z_)]); K.append((1-.0*cut)*(1.0-.55*cut/.42)*(.8 if min(z_,1-z_)<.02 else 1))
X=np.array(X).reshape(-1,3); add(f(X),[q[::-1] for q in grid(44,na,False,True)]+[tuple(range(na)),tuple(43*na+q for q in range(na))[::-1]],np.stack(np.meshgrid(z*sl,a*sr,indexing="ij"),2).reshape(-1,2),"wood",np.array(K).reshape(-1,1)*WOOD*(1+.2*noise(X*[1,1,.15],260))[:,None],"stick")
# ---- weights from the tunic's own bones, 4 per vertex
off=np.cumsum([0]+[len(p["V"]) for p in parts]); AV=np.concatenate([p["V"] for p in parts]); bone=np.concatenate([[p["bone"]]*len(p["V"]) for p in parts])
Wt=f0["weights"].astype(float)
def tw(P,rad=.030):
    o_=np.zeros((len(P),Wt.shape[1]))
    for i,p in enumerate(P):
        d2=((TV-p)**2).sum(1); k=np.argpartition(d2,150)[:150]; g=np.exp(-d2[k]/(2*rad**2)-(-d2[k]/(2*rad**2)).max()); o_[i]=g@Wt[k]/g.sum()
    q=np.argsort(-o_,1)[:,4:]; np.put_along_axis(o_,q,0,1); return o_/o_.sum(1)[:,None]
def rk(f_): return f0["rot"][f_].astype(float),f0["pos"][f_].astype(float)
R0,p0=rk(FR); AW=wor(AV); chk=np.einsum("vb,bij,vj->vi",Wt,R0,f0["rest"])+Wt@p0; sgm="x" if np.abs(chk-PL[FR][:nv]).max()<.002 else "?"; print("tunic bones reproduce the game's tunic, mm error",round(float(np.abs(chk-PL[FR][:nv]).max()*1000),2))
e_=lambda F:np.sort(np.r_[F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]],1); ue,ct=np.unique(e_(T),axis=0,return_counts=True); bd=np.zeros(len(O),bool); bd[ue[ct==1].ravel()]=True
import pickle; pickle.dump(dict(parts=parts,piv=piv,AV=AV,bone=bone,off=off,yaw=yaw,C=C,Q=Q,S=S,H=H,nS=n,nH=hn,W=W,hw=hw,FL=FL,bd=bd),open("gear/%s%s_parts.pkl"%(who,os.environ.get("TAG","")),"wb"))
print("vertices",len(AV),"triangles",sum(len(q)-2 for p in parts for q in p["F"]),"pivots",{k:v[0].round(3).tolist() for k,v in piv.items()})
