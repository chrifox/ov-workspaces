import numpy as np
def ss(t): t=np.clip(t,0,1); return t*t*(3-2*t)
def loft(V, z0=0.770, z1=0.850, r1_scale=0.84, top=0.03, c=(-0.004,0.040), nb=36, rmax=0.095, shell=0.02, fade=0.012, front_fade=(-0.35,0.15), smooth=2, braid=None, keep=None, verbose=True):
    """V: (n,3) positions. Returns new positions: neck-surface verts between z0 and z1 move onto a radial loft between the outline at z0 and z1."""
    P=V.copy(); rel=P[:,:2]-np.array(c); r=np.hypot(rel[:,0],rel[:,1]); th=np.arctan2(rel[:,1],rel[:,0]); z=P[:,2]
    edges=np.linspace(-np.pi,np.pi,nb+1); cen=(edges[:-1]+edges[1:])/2
    def env(zc,hw=0.004):
        m=(np.abs(z-zc)<hw)&(r<rmax); R=np.full(nb,np.nan)
        for i in range(nb):
            s=m&(th>=edges[i])&(th<edges[i+1])
            if s.sum()>2: R[i]=np.percentile(r[s],90)
        ok=~np.isnan(R)
        R=np.interp(cen,cen[ok],R[ok],period=2*np.pi)
        for _ in range(smooth): R=(np.roll(R,1)+2*R+np.roll(R,-1))/4
        return R
    R0=env(z0); R1=env(z1)
    if verbose: print('R0',np.round(R0*100,1)); print('R1',np.round(R1*100,1))
    t=ss((z-z0)/(z1-z0)); t=np.where(z>z1,1.0,t)
    A0=np.interp(th,cen,R0,period=2*np.pi); A1=np.interp(th,cen,R1,period=2*np.pi)
    Rs=A0*(1-t)+A1*t                                    # the surface as it is now (shell reference)
    # target: same blend but the upper outline is slimmed at back and sides (the head bust's neck is far too thick)
    ydir=np.sin(th); wth=ss((ydir-front_fade[0])/(front_fade[1]-front_fade[0]))
    Rl=A0*(1-t)+(A1*(1-(1-r1_scale)*wth))*t
    d=r-Rs; wr=np.where(d<=shell, ss((d+0.6*Rs)/(0.2*Rs)), 1-ss((d-shell)/fade))
    inband=ss((z-(z0-0.004))/0.008)*(1-ss((z-z1)/top))
    w=wth*wr*inband
    if keep is not None: w=w*keep
    nb_=np.zeros(len(P),bool) if braid is None else braid
    w=np.where(nb_,0,w)
    rn=r+(Rl-r)*w; dr=rn-r
    # braid verts follow the neck surface underneath them
    if braid is not None:
        for i in np.where(braid&(z>z0)&(z<z1+top))[0]:
            s_=(~braid)&(np.abs(z-z[i])<0.005)&(P[:,1]>0.04)&(np.abs(P[:,0]-c[0])<0.05)&(w>0.05)
            if s_.sum()>3: dr[i]=np.median(dr[s_])*float(inband[i]>0)
    rn=r+dr
    f=np.where(r>1e-9,rn/np.maximum(r,1e-9),1.0)
    P[:,0]=c[0]+rel[:,0]*f; P[:,1]=c[1]+rel[:,1]*f
    if verbose: print('moved',int((w>0.05).sum()),'max shift mm',float(np.abs(r*f-r).max()*1000*1.96))
    return P
