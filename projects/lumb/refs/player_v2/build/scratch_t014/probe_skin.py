import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

head = bpy.data.objects["PlayerMale_Mesh"]
mw = head.matrix_world
me = head.data
c = Vector(head["eye_l"])
tree = BVHTree.FromPolygons([mw @ v.co for v in me.vertices], [tuple(p.vertices) for p in me.polygons])
uv = me.uv_layers.active.data
img = next(n.image for m in me.materials if m and m.node_tree and "Head" in m.name for n in m.node_tree.nodes if n.type == "TEX_IMAGE" and n.image)
W, Hh = img.size
px = list(img.pixels)
print("image", img.name, W, Hh)


def colour(poly):
    p = me.polygons[poly]
    us = [uv[li].uv for li in p.loop_indices]
    u = sum(q[0] for q in us) / len(us)
    v = sum(q[1] for q in us) / len(us)
    i = (int(v % 1 * Hh) * W + int(u % 1 * W)) * 4
    return "uv %.3f %.3f col %.2f %.2f %.2f" % (u, v, px[i], px[i + 1], px[i + 2])


for dx in (-0.004, 0.0, 0.004):
    print("dx", dx)
    for dz in range(-24, 34, 2):
        o = Vector((c.x + dx, c.y - 0.5, c.z + dz * 0.001))
        hit, n, poly, _ = tree.ray_cast(o, Vector((0, 1, 0)))
        print("  dz %+3d mm %s" % (dz, colour(poly) if hit else "miss"))
