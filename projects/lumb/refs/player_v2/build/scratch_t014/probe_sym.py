import sys

import bpy
from mathutils import Vector
from mathutils.kdtree import KDTree

path = sys.argv[sys.argv.index("--") + 1]
bpy.ops.wm.open_mainfile(filepath=path)
head = bpy.data.objects["PlayerMale_Mesh"] if "PlayerMale_Mesh" in bpy.data.objects else bpy.data.objects["PlayerFemale_Mesh"]
mw = head.matrix_world
me = head.data
print("scale", tuple(mw.to_scale()), "groups", len(head.vertex_groups), [g.name for g in head.vertex_groups if "id" in g.name.lower() or "eye" in g.name.lower()])
el, er = Vector(head["eye_l"]), Vector(head["eye_r"])
print("eye_l", tuple(el), "eye_r", tuple(er))
pts = [mw @ v.co for v in me.vertices]
region = [i for i, p in enumerate(pts) if abs(p.z - el.z) < 0.03 and p.y < el.y + 0.01 and abs(p.x - (el.x + er.x) / 2) < 0.06]
tree = KDTree(len(region))
for k, i in enumerate(region):
    tree.insert(pts[i], i)
tree.balance()
for mid in ((el.x + er.x) / 2, ):
    for dz in (0.0,):
        dists, mutual = [], 0
        for i in region:
            p = pts[i]
            q = Vector((2 * mid - p.x, p.y, p.z))
            _, j, d = tree.find(q)
            dists.append(d)
            q2 = Vector((2 * mid - pts[j].x, pts[j].y, pts[j].z))
            if tree.find(q2)[1] == i:
                mutual += 1
        dists.sort()
        n = len(dists)
        print("mid %.5f region %d mutual %d  d50 %.6f d90 %.6f d99 %.6f max %.6f" % (mid, n, mutual, dists[n // 2], dists[9 * n // 10], dists[99 * n // 100], dists[-1]))
boundary = {}
for e in me.edges:
    boundary.setdefault(e.key, 0)
counts = {}
for p in me.polygons:
    for k in p.edge_keys:
        counts[k] = counts.get(k, 0) + 1
border = {v for k, c in counts.items() if c == 1 for v in k}
r = 0.0065
for name, c in (("l", el), ("r", er)):
    near = [i for i in border if (pts[i] - c).length < 0.02]
    rad = sorted(((pts[i] - c).length, pts[i].z - c.z) for i in near)
    print(name, "border verts", len(near), "min radius-r mm %.3f" % ((rad[0][0] - r) * 1000), "max %.3f" % ((rad[-1][0] - r) * 1000))
    up = [x for x in rad if x[1] > 0]
    lo = [x for x in rad if x[1] <= 0]
    print("  upper min-r %.3f  lower min-r %.3f" % ((up[0][0] - r) * 1000, (lo[0][0] - r) * 1000))
    ring = [i for i, p in enumerate(pts) if (p - c).length < r + 0.0008 and p.y < c.y]
    print("  verts in front within r+0.8mm:", len(ring))
