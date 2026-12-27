import bpy,sys,numpy as np
fbx,name=sys.argv[sys.argv.index("--")+1:]
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=fbx)
o=[x for x in bpy.data.objects if x.name.endswith("_Mesh")][0]; me=o.data; me.calc_loop_triangles(); hi=[i for i,m in enumerate(me.materials) if m.name.endswith("_Head")][0]; uv=me.uv_layers[0].data
T=[t for t in me.loop_triangles if t.material_index==hi]
np.savez("B:/Users/confo/lumb-hair/out/%s_head.npz"%name,V=np.array([o.matrix_world@v.co for v in me.vertices]),F=np.array([t.vertices for t in T]),UV=np.array([[tuple(uv[l].uv) for l in t.loops] for t in T])); print("INFO ok",name)
