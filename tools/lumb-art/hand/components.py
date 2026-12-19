import bpy, sys, json
from collections import Counter

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=sys.argv[sys.argv.index("--") + 1])
mesh = [o for o in bpy.data.objects if o.type == "MESH"][0]
names = {g.index: g.name for g in mesh.vertex_groups}
dom = {}
for v in mesh.data.vertices:
    if v.groups:
        dom[v.index] = names[max(v.groups, key=lambda g: g.weight).group]
adj = {}
for e in mesh.data.edges:
    a, b = e.vertices
    adj.setdefault(a, []).append(b)
    adj.setdefault(b, []).append(a)
for side in ("Left", "Right"):
    def finger(n):
        for f in ("Thumb", "Index", "Middle", "Ring", "Pinky"):
            if n.startswith("mixamorig:%sHand%s" % (side, f)):
                return f
    ids = {i for i, n in dom.items() if finger(n)}
    seen, comps = set(), []
    for s in ids:
        if s in seen:
            continue
        stack, comp = [s], []
        seen.add(s)
        while stack:
            x = stack.pop()
            comp.append(x)
            for y in adj.get(x, []):
                if y in ids and y not in seen:
                    seen.add(y)
                    stack.append(y)
        comps.append(comp)
    out = [dict(Counter(finger(dom[i]) for i in c)) for c in sorted(comps, key=len, reverse=True)[:8]]
    print("COMPONENTS", side, len(comps), json.dumps(out))
