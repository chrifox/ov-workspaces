import math

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

head = bpy.data.objects["PlayerMale_Mesh"]
mw = head.matrix_world
me = head.data
c = Vector(head["eye_l"])
r = 0.0065 * 1.06
print("centre", tuple(c), "r", r, "scale", tuple(mw.to_scale()))
tree = BVHTree.FromPolygons([mw @ v.co for v in me.vertices], [tuple(p.vertices) for p in me.polygons])
edges = {}
for p in me.polygons:
    for e in p.edge_keys:
        edges[e] = edges.get(e, 0) + 1
bverts = {i for e, n in edges.items() if n == 1 for i in e}
near = [i for i in bverts if (mw @ me.vertices[i].co - c).length < 0.015]
rows = []
for i in near:
    d = mw @ me.vertices[i].co - c
    rows.append((d.x, math.degrees(math.atan2(d.z, -d.y)), d.length, math.hypot(d.y, d.z)))
for x, a, l, rho in sorted(rows):
    print("border x %+.4f ang %+6.1f rad %.5f rho %.5f" % (x, a, l, rho))
for x in (-0.006, -0.003, 0.0, 0.003, 0.006):
    print("column x %+.4f" % x)
    for a in range(-40, 95, 5):
        t = math.radians(a)
        o = c + Vector((x, 0.0, 0.0))
        d = Vector((0.0, -math.cos(t), math.sin(t)))
        hit = tree.ray_cast(o, d, 0.05)
        front = tree.ray_cast(o + d * (r + 0.0012) + Vector((0, -1, 0)) * 1e-5, Vector((0, -1, 0)), 0.5)
        print("  ang %+3d surface %s  hidden_from_front %s" % (a, "%.5f" % hit[3] if hit[0] else "none", front[0] is not None))
