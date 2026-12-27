import bpy,sys,numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=sys.argv[-1])
o=[x for x in bpy.data.objects if x.name.endswith("_Mesh")][0]; h=set(np.load("B:/Users/confo/lumb-hair/out/alma_braid.npz")["hide"].tolist())
G=BVHTree.FromPolygons([o.matrix_world@v.co for v in o.data.vertices],[tuple(p.vertices) for p in o.data.polygons if not all(v in h for v in p.vertices)])
zs=np.arange(.64,.90,.005); H=[]
for z in zs:
    q=[G.ray_cast(Vector((x,.3,z)),Vector((0,-1,0)))[0] for x in np.linspace(-.009,.007,9)]; H.append(max([p.y for p in q if p] or [0]))
np.savez("B:/Users/confo/lumb-hair/out/alma_back.npz",z=zs,h=H); print("INFO",[(round(z,3),round(y,4)) for z,y in zip(zs,H)][::2])
