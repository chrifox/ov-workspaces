import bpy, sys

args = sys.argv[sys.argv.index("--") + 1:]


def load(path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=path)
    mesh = [o for o in bpy.data.objects if o.type == "MESH" and o.data.vertices][0]
    names = {g.index: g.name for g in mesh.vertex_groups}
    co = [mesh.matrix_world @ v.co for v in mesh.data.vertices]
    side = {}
    for v in mesh.data.vertices:
        for g in v.groups:
            n = names[g.group]
            if g.weight > 0.01 and ("LeftHand" in n or "RightHand" in n):
                side[v.index] = "Left" if "LeftHand" in n else "Right"
    edges = [tuple(e.vertices) for e in mesh.data.edges]
    return co, side, edges


a_co, a_side, edges = load(args[0])
b_co, b_side, _ = load(args[1])
for s in ("Left", "Right"):
    ratios = []
    for i, j in edges:
        if a_side.get(i) == s or a_side.get(j) == s:
            la = (a_co[i] - a_co[j]).length
            lb = (b_co[i] - b_co[j]).length
            if la > 1e-6:
                ratios.append((lb / la, i, j))
    ratios.sort(reverse=True)
    shrink = sorted(ratios)[:1]
    print("STRETCH", s, "edges", len(ratios), "max", round(ratios[0][0], 2), "over2x", sum(1 for r in ratios if r[0] > 2), "over1.5x", sum(1 for r in ratios if r[0] > 1.5), "min", round(shrink[0][0], 2), "top", [(round(r, 2), i) for r, i, _ in ratios[:4]])
