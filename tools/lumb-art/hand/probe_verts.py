import bpy, sys, json
from mathutils import kdtree

args = sys.argv[sys.argv.index("--") + 1:]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=args[0])
ids = [int(x) for x in args[1].split(",")]
mesh = [o for o in bpy.data.objects if o.type == "MESH"][0]
me = mesh.data
tree = kdtree.KDTree(len(me.vertices))
for v in me.vertices:
    tree.insert(v.co, v.index)
tree.balance()
adj = {}
for e in me.edges:
    a, b = e.vertices
    adj.setdefault(a, set()).add(b)
    adj.setdefault(b, set()).add(a)
comp = {}
label = 0
for v in me.vertices:
    if v.index in comp:
        continue
    stack = [v.index]
    comp[v.index] = label
    while stack:
        x = stack.pop()
        for y in adj.get(x, ()):
            if y not in comp:
                comp[y] = label
                stack.append(y)
    label += 1
sizes = {}
for c in comp.values():
    sizes[c] = sizes.get(c, 0) + 1
names = {g.index: g.name for g in mesh.vertex_groups}
mats = {}
for p in me.polygons:
    for vi in p.vertices:
        mats.setdefault(vi, set()).add(mesh.material_slots[p.material_index].material.name if mesh.material_slots else "")
uv = me.uv_layers.active.data if me.uv_layers else None
for i in ids:
    v = me.vertices[i]
    near = [(j, round(d * 1000, 2)) for (_, j, d) in tree.find_range(v.co, 0.003) if j != i and comp[j] != comp[i]]
    w = sorted(((names[g.group], round(g.weight, 2)) for g in v.groups), key=lambda x: -x[1])[:3]
    print("V", i, "comp", comp[i], "size", sizes[comp[i]], "other-comp within 3mm", near[:3], "weights", w, "mats", sorted(mats.get(i, [])), "edges", len(adj.get(i, ())))
print("COMPONENTS", len(sizes), sorted(sizes.values(), reverse=True)[:8])
