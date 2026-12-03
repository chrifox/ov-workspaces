import glob
import os
import sys

import bmesh
import bpy

d = glob.glob("B:/Users/confo/ov-workspace/projects/lumb/refs/models/character_f/*.fbx")[0]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=d)
for o in [o for o in bpy.data.objects if o.type == "MESH"]:
    bm = bmesh.new()
    bm.from_mesh(o.data)
    comps = 0
    seen = set()
    for f in bm.faces:
        if f.index in seen:
            continue
        comps += 1
        st = [f]
        seen.add(f.index)
        while st:
            c = st.pop()
            for e in c.edges:
                for g in e.link_faces:
                    if g.index not in seen:
                        seen.add(g.index)
                        st.append(g)
    nm = sum(1 for e in bm.edges if len(e.link_faces) > 2)
    bm.free()
    bpy.context.view_layer.objects.active = o
    n0 = len(o.data.polygons)
    o.data.remesh_voxel_size = 0.0028
    bpy.ops.object.voxel_remesh()
    print("RP", o.name, "faces", n0, "islands", comps, "nonmanifold", nm, "remesh", len(o.data.polygons))
