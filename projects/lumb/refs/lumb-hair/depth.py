import numpy as np
from PIL import Image,ImageDraw
# back view: outermost depth and albedo, 10 px per mm-model
for n,g,zr in(("alma","Female/female",(.82,.95)),("elias","Male/male",(.79,.945))):
    d=np.load("out/%s_head.npz"%n); V,F,UV=d["V"],d["F"],d["UV"]; im=np.asarray(Image.open("B:/Users/confo/repos/lumb/Assets/Art/Player/%s_head_albedo.png"%g).convert("RGB")); h,w=im.shape[:2]
    R=8000; X0=.04; W=int(2*X0*R); H=int((zr[1]-zr[0])*R); Z=np.full((H,W),-1.); C=np.zeros((H,W,3),np.uint8)
    for f,uv in zip(F,UV):
        p=V[f]
        if p[:,1].max()<.02: continue
        q=np.stack([(X0-p[:,0])*R,(zr[1]-p[:,2])*R],1); a=np.maximum(np.floor(q.min(0)).astype(int),0); b=np.minimum(np.ceil(q.max(0)).astype(int)+1,[W,H])
        if (b<=a).any(): continue
        gx,gy=np.meshgrid(np.arange(a[0],b[0]),np.arange(a[1],b[1])); (x0,y0),(x1,y1),(x2,y2)=q; D=(y1-y2)*(x0-x2)+(x2-x1)*(y0-y2)
        if abs(D)<1e-9: continue
        l0=((y1-y2)*(gx-x2)+(x2-x1)*(gy-y2))/D; l1=((y2-y0)*(gx-x2)+(x0-x2)*(gy-y2))/D; l2=1-l0-l1; y=l0*p[0,1]+l1*p[1,1]+l2*p[2,1]
        ok=(l0>=-.001)&(l1>=-.001)&(l2>=-.001)&(y>Z[gy,gx]); u=(l0[...,None]*uv[0]+l1[...,None]*uv[1]+l2[...,None]*uv[2]); c=im[np.clip(((1-u[...,1])*h).astype(int),0,h-1),np.clip((u[...,0]*w).astype(int),0,w-1)]
        Z[gy[ok],gx[ok]]=y[ok]; C[gy[ok],gx[ok]]=c[ok]
    np.savez("out/%s_depth.npz"%n,Z=Z,C=C,R=R,X0=X0,z1=zr[1])
    s=np.clip((Z-.03)/.055,0,1)*255; S=Image.fromarray(np.hstack([C,np.repeat(s[...,None],3,2).astype(np.uint8)])); dr=ImageDraw.Draw(S)
    for z in np.arange(np.ceil(zr[0]*100)/100,zr[1],.01): yy=(zr[1]-z)*R; dr.line((0,yy,2*W,yy),fill=(255,60,60)); dr.text((3,yy+1),"%.2f"%z,fill=(255,255,0))
    for x in(-.02,-.01,0,.01,.02):
        for k in(0,W): dr.line((k+(X0-x)*R,0,k+(X0-x)*R,H),fill=(60,160,255))
    S.save("renders/depth_%s.png"%n)
