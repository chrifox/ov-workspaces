import sys

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

fbx, mesh_name, cx, cz = sys.argv[sys.argv.index("--") + 1:][:4]
cx, cz = float(cx), float(cz)
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=fbx)
head = bpy.data.objects[mesh_name]
mw = head.matrix_world
me = head.data
print("scale", tuple(mw.to_scale()), "verts", len(me.vertices), "boundary edges near eye:")
tree = BVHTree.FromPolygons([mw @ v.co for v in me.vertices], [tuple(p.vertices) for p in me.polygons])
uv = me.uv_layers.active.data
img = None
for m in me.materials:
    if m and m.node_tree:
        for n in m.node_tree.nodes:
            if n.type == "TEX_IMAGE" and n.image and "Head" in m.name:
                img = n.image
px = list(img.pixels) if img else None
W, Hh = img.size if img else (0, 0)


def colour(poly, loc):
    if px is None:
        return ""
    p = me.polygons[poly]
    best = min(p.loop_indices, key=lambda li: (mw @ me.vertices[me.loops[li].vertex_index].co - loc).length)
    u, v = uv[best].uv
    i = (int(v % 1 * Hh) * W + int(u % 1 * W)) * 4
    return "%.2f %.2f %.2f" % (px[i], px[i + 1], px[i + 2])


for label, steps in (("horizontal", [(cx + d * 0.001, cz) for d in range(-14, 15)]), ("vertical", [(cx, cz + d * 0.001) for d in range(-12, 13)])):
    print(label)
    for x, z in steps:
        hit, n, poly, _ = tree.ray_cast(Vector((x, -1.0, z)), Vector((0.0, 1.0, 0.0)))
        if hit is None:
            print("  %.4f %.4f miss" % (x, z))
            continue
        print("  x %.4f z %.4f y %.5f ny %.2f col %s" % (x, z, hit.y, n.y, colour(poly, hit)))
