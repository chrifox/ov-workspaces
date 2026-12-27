import bpy,sys,numpy as np
for w,sf in(("elias",""),("alma","_Female")):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath="B:/Users/confo/repos/lumb/Assets/Resources/Clothing/StarterWraps%s.fbx"%sf); x=[q for q in bpy.data.objects if q.type=="MESH"][0]
    V=np.array([x.matrix_world@v.co for v in x.data.vertices]); gn=[g.name for g in x.vertex_groups]; W=np.zeros((len(V),len(gn)))
    for v in x.data.vertices:
        for g in v.groups: W[v.index,g.group]=g.weight
    F=[tuple(p.vertices) for p in x.data.polygons]; T=[(f[0],f[i],f[i+1]) for f in F for i in range(1,len(f)-1)]
    np.savez("B:/Users/confo/lumb-hair/gear/wrap_%s.npz"%w,V=V,W=W,names=np.array(gn),T=np.array(T))
