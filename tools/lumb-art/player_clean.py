import sys

import bmesh
import bpy
from mathutils import kdtree

blend, out = sys.argv[sys.argv.index("--") + 1:][:2]
MIN_FACES = 100
bpy.ops.wm.open_mainfile(filepath=blend)
pieces = [o for o in bpy.data.objects if o.type == "MESH"]
bm = bmesh.new()
for o in pieces:
    bm.from_mesh(o.data)
bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
bm.faces.ensure_lookup_table()
seen = set()
tiny = set()
for f in bm.faces:
    if f in seen:
        continue
    stack = [f]
    seen.add(f)
    comp = []
    while stack:
        x = stack.pop()
        comp.append(x)
        for e in x.edges:
            for g in e.link_faces:
                if g not in seen:
                    seen.add(g)
                    stack.append(g)
    if len(comp) < MIN_FACES:
        for x in comp:
            tiny.update(v.index for v in x.verts)
tree = kdtree.KDTree(len(bm.verts))
for v in bm.verts:
    tree.insert(v.co, v.index)
tree.balance()
removed = 0
for o in pieces:
    pm = bmesh.new()
    pm.from_mesh(o.data)
    drop = []
    for f in pm.faces:
        if all(tree.find(v.co)[1] in tiny for v in f.verts):
            drop.append(f)
    bmesh.ops.delete(pm, geom=drop, context="FACES")
    bmesh.ops.delete(pm, geom=[v for v in pm.verts if not v.link_faces], context="VERTS")
    removed += len(drop)
    pm.to_mesh(o.data)
    pm.free()
print("CLEAN removed faces", removed)
bpy.ops.wm.save_as_mainfile(filepath=out)
