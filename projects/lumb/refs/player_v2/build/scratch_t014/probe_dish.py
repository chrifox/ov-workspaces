import sys
import bpy
import bmesh
from mathutils import Vector

fbx, mesh_name = sys.argv[sys.argv.index("--") + 1:][:2]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=fbx)
head = bpy.data.objects[mesh_name]
mw = head.matrix_world
print("matrix", [list(r) for r in mw])
print("groups", [g.name for g in head.vertex_groups][:80])
print("materials", [m.name for m in head.data.materials])
bm = bmesh.new()
bm.from_mesh(head.data)
bm.verts.ensure_lookup_table()
for name, cx, cz in (("l", 0.0138, 0.871), ("r", -0.0229, 0.8713)):
    near = [v for v in bm.verts if abs((mw @ v.co).x - cx) < 0.014 and abs((mw @ v.co).z - cz) < 0.012 and (mw @ v.co).y < 0.0]
    front = min(near, key=lambda v: (mw @ v.co).y)
    poles = sorted(near, key=lambda v: -len(v.link_edges))[:4]
    print("eye", name, "verts", len(near), "front", tuple(round(c, 5) for c in mw @ front.co))
    for p in poles:
        print("  pole", p.index, len(p.link_edges), tuple(round(c, 5) for c in mw @ p.co))
    pole = poles[0]
    seen, ring, rings = {pole}, [pole], []
    for k in range(8):
        nxt = set()
        for v in ring:
            for e in v.link_edges:
                o = e.other_vert(v)
                if o not in seen:
                    nxt.add(o)
        seen |= nxt
        ring = list(nxt)
        pts = [mw @ v.co for v in ring]
        if not pts:
            break
        c = mw @ pole.co
        rad = [((p.x - c.x) ** 2 + (p.z - c.z) ** 2) ** 0.5 for p in pts]
        print("  ring", k + 1, len(ring), "planar r mm %.2f..%.2f" % (min(rad) * 1000, max(rad) * 1000),
              "dy mm %.2f..%.2f" % (min(p.y - c.y for p in pts) * 1000, max(p.y - c.y for p in pts) * 1000),
              "boundary", sum(1 for v in ring if v.is_boundary), "faces/vert %.1f" % (sum(len(v.link_faces) for v in ring) / len(ring)))
