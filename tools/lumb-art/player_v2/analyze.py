"""Print silhouette landmarks of a character FBX (old Unity rig or a new Tripo body). Usage: blender -b --python analyze.py -- file.fbx"""
import sys, numpy as np, bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=sys.argv[-1])
V=[]
for o in bpy.data.objects:
    if o.type=='MESH':
        M=np.array(o.matrix_world); co=np.array([v.co[:] for v in o.data.vertices]); V.append(co@M[:3,:3].T+M[:3,3])
V=np.concatenate(V); mn,mx=V.min(0),V.max(0); H=mx[2]-mn[2]
print("BBOX min",mn.round(3),"max",mx.round(3),"H",round(H,3),"span",round(mx[0]-mn[0],3))
# feet: lowest 4% -> toe direction
f=V[V[:,2]<mn[2]+0.04*H]; print("feet y range",f[:,1].min().round(3),f[:,1].max().round(3),"mean y",f[:,1].mean().round(3),"center y of body",V[:,1].mean().round(3))
# widths per height band (for crotch / shoulder detection)
for z in np.linspace(0.0,1.0,21):
    band=V[(V[:,2]>mn[2]+(z-0.01)*H)&(V[:,2]<mn[2]+(z+0.01)*H)]
    if len(band)==0: continue
    xs=band[:,0]; gap=0
    s=np.sort(xs); d=np.diff(s); gap=d.max() if len(d) else 0
    print("z%.2f"%z,"n",len(band),"xmin %.3f xmax %.3f maxgap %.3f depth %.3f"%(xs.min(),xs.max(),gap,band[:,1].max()-band[:,1].min()))
