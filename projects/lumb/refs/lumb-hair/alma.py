import numpy as np
from PIL import Image
import braid
s=np.load("out/alma_src.npz"); im=np.asarray(Image.open("B:/Users/confo/repos/lumb/Assets/Art/Player/Female/female_head_albedo.png").convert("RGB")); U=np.load("out/alma_uv.npy"); h,w=im.shape[:2]
c=im[np.clip(((1-U[:,1])*h).astype(int),0,h-1),np.clip((U[:,0]*w).astype(int),0,w-1)].astype(float); c=c[np.argsort(c.sum(1))]; n=len(c); cols=[c[int(n*q)-200:int(n*q)+200].mean(0) for q in(.55,.86,.985)]; print(np.round(cols))
p=s['path']; p=np.vstack([p[0]+(p[0]-p[2])/np.linalg.norm(p[0]-p[2])*np.array([.009]),p]); path=braid.smooth(p,6)
V,F,UV,S,L=braid.build(path,"out/alma_braid",cols,.0537,.0050,-.0032,.0056,.0050)
J,_=braid.resample(path,9); np.savez("out/alma_braid.npz",V=V,F=F,UV=UV,S=S,J=J,hide=s["hide"]); print("tris",len(F),"verts",len(V),"width",np.ptp(V[S<.05][:,0]).round(4))
