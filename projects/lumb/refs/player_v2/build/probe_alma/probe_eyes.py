import sys

import bpy
from mathutils import Vector

fbx = sys.argv[sys.argv.index("--") + 1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=fbx)
for o in bpy.data.objects:
    mats = [m.name if m else "" for m in o.data.materials] if o.type == "MESH" else []
    print("OBJ", o.type, o.name, mats, tuple(round(s, 4) for s in o.matrix_world.to_scale()))
    if o.type == "MESH":
        print("  vgroups with Eye/Head/Neck:", [g.name for g in o.vertex_groups if any(k in g.name for k in ("Eye", "Head", "Neck"))])
    if o.type == "ARMATURE":
        print("  bones:", [b.name for b in o.data.bones if any(k in b.name for k in ("Eye", "Head", "Neck"))])

head = next(o for o in bpy.data.objects if o.type == "MESH")
mw = head.matrix_world
me = head.data
index = next(i for i, m in enumerate(me.materials) if m and "Head" in m.name)
mat = me.materials[index]
image = next(n.image for n in mat.node_tree.nodes if n.type == "TEX_IMAGE" and n.image)
w, h = image.size
px = list(image.pixels)
uv = me.uv_layers.active.data
print("head material", mat.name, "image", image.name, w, h)

polys = [p for p in me.polygons if p.material_index == index]
pts = [mw @ me.vertices[v].co for p in polys for v in p.vertices]
lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
print("head bbox", tuple(round(c, 4) for c in lo), tuple(round(c, 4) for c in hi))


def colour(u, v):
    x = min(w - 1, max(0, int(u % 1.0 * w)))
    y = min(h - 1, max(0, int(v % 1.0 * h)))
    i = (y * w + x) * 4
    return px[i], px[i + 1], px[i + 2]


height = hi.z - lo.z
band = (lo.z + height * 0.45, lo.z + height * 0.8)
hits = []
for p in polys:
    c = mw @ p.center
    n = (mw.to_3x3() @ p.normal).normalized()
    if n.y > -0.3 or not band[0] < c.z < band[1]:
        continue
    for li in p.loop_indices:
        r, g, b = colour(*uv[li].uv)
        mx, mn = max(r, g, b), min(r, g, b)
        if mx > 0.55 and (mx - mn) < 0.12 * mx + 0.05:
            hits.append(mw @ me.vertices[me.loops[li].vertex_index].co)
mid = sum((p.x for p in hits), 0.0) / max(1, len(hits))
print("sclera-like loops", len(hits), "mid x", round(mid, 4))
for name, side in (("l", [p for p in hits if p.x > mid]), ("r", [p for p in hits if p.x <= mid])):
    if not side:
        print("EYE", name, "none")
        continue
    xs, zs = sorted(p.x for p in side), sorted(p.z for p in side)
    k = len(side)
    print("EYE", name, "n", k, "median x %.4f z %.4f" % (xs[k // 2], zs[k // 2]),
          "x 10-90%% %.4f %.4f" % (xs[k // 10], xs[9 * k // 10]), "z 10-90%% %.4f %.4f" % (zs[k // 10], zs[9 * k // 10]))
