import bpy
src = "B:/Users/confo/ov-workspace/projects/lumb/refs/polypizza/torch_wall/torch_wall.glb"
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=src)
o = [x for x in bpy.data.objects if x.type == 'MESH'][0]
print("MW", [list(r) for r in o.matrix_world])
for idx in range(len(o.data.materials)):
    vs = set()
    for p in o.data.polygons:
        if p.material_index == idx:
            for v in p.vertices: vs.add(v)
    pts = [o.matrix_world @ o.data.vertices[v].co for v in vs]
    print("BB", o.data.materials[idx].name, [(round(min(p[i] for p in pts), 3), round(max(p[i] for p in pts), 3)) for i in range(3)])
