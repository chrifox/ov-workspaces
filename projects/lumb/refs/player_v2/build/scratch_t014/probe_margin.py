import math
import sys

import bmesh
import bpy
import numpy as np
from mathutils import Vector

fbx, mesh_name = sys.argv[sys.argv.index("--") + 1:][:2]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=fbx)
head = bpy.data.objects[mesh_name]
mw = head.matrix_world
bm = bmesh.new()
bm.from_mesh(head.data)
bm.verts.ensure_lookup_table()


def island(seed):
    seen, todo = {seed}, [seed]
    while todo:
        v = todo.pop()
        for e in v.link_edges:
            o = e.other_vert(v)
            if o not in seen:
                seen.add(o)
                todo.append(o)
    return seen


for name, pole in (("l", 13580), ("r", 13559)):
    dish = island(bm.verts[pole])
    pts = np.array([list(mw @ v.co) for v in dish])
    A = np.c_[2 * pts, np.ones(len(pts))]
    b = (pts ** 2).sum(1)
    sol = np.linalg.lstsq(A, b, rcond=None)[0]
    c = Vector(sol[:3])
    R = math.sqrt(sol[3] + c.length_squared)
    res = [abs((Vector(p) - c).length - R) for p in pts]
    print(name, "dish verts", len(dish), "centre", tuple(round(x, 5) for x in c), "R mm %.3f resid max mm %.3f" % (R * 1000, max(res) * 1000))
    bnd = [e for e in bm.edges if e.is_boundary and not (set(e.verts) & dish) and all((mw @ v.co - c).length < 0.016 for v in e.verts)]
    vs = {v for e in bnd for v in e.verts}
    print("  head boundary edges near eye", len(bnd), "verts", len(vs))
    done = set(dish)
    for v in [v for v in bm.verts if (mw @ v.co - c).length < 0.013]:
        if v in done:
            continue
        isl = island(v)
        done |= isl
        ds = [mw @ u.co - c for u in isl]
        loc = [d for d in ds if d.length < 0.016]
        psis = [math.degrees(math.atan2(d.z, -d.y)) for d in loc]
        print("  island", len(isl), "near", len(loc), "r %.2f..%.2f" % (min(d.length for d in loc) * 1000, max(d.length for d in loc) * 1000),
              "psi %.1f..%.1f" % (min(psis), max(psis)), "boundary", sum(1 for u in isl if u.is_boundary))
    out = []
    for v in vs:
        d = mw @ v.co - c
        r = d.length
        phi = math.degrees(math.asin(max(-1, min(1, d.x / r))))
        psi = math.degrees(math.atan2(d.z, -d.y))
        out.append((phi, psi, r * 1000))
    out.sort()
    for o in out[:: max(1, len(out) // 24)]:
        print("   phi %.1f psi %.1f r %.2f" % o)
    near = [v for v in bm.verts if v not in dish and (mw @ v.co - c).length < 0.016]
    rs = sorted((mw @ v.co - c).length * 1000 for v in near)
    print("  head verts within 16mm", len(near), "min r %.2f" % rs[0], "count r<R", sum(1 for x in rs if x < R * 1000), "r<R+0.8", sum(1 for x in rs if x < R * 1000 + 0.8))
