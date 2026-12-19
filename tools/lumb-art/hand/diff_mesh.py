import bpy, sys
from mathutils import Vector

a, b = sys.argv[sys.argv.index("--") + 1:][:2]


def load(path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=path)
    mesh = [o for o in bpy.data.objects if o.type == "MESH"][0]
    arm = [o for o in bpy.data.objects if o.type == "ARMATURE"][0]
    hands = {s: arm.matrix_world @ arm.data.bones["mixamorig:%sHand" % s].head_local for s in ("Left", "Right")}
    names = {g.index: g.name for g in mesh.vertex_groups}
    pts = [mesh.matrix_world @ v.co for v in mesh.data.vertices]
    rest = [mesh.matrix_world for _ in range(1)]
    return pts, hands, mesh.matrix_world.copy(), arm.matrix_world.copy(), [arm.matrix_world @ bn.head_local for bn in arm.data.bones], [bn.name for bn in arm.data.bones]


pa, ha, ma, aa, ja, na = load(a)
pb, hb, mb, ab, jb, nb = load(b)
print("MESH_MATRIX_SAME", (ma - mb).to_3x3().determinant() if False else [round(x, 4) for x in (ma.to_translation() - mb.to_translation())], [round(x, 4) for x in ma.to_scale()], [round(x, 4) for x in mb.to_scale()])
moved = [(i, (p - q).length) for i, (p, q) in enumerate(zip(pa, pb)) if (p - q).length > 1e-4]
far = [i for i, d in moved if min((pa[i] - ha["Left"]).length, (pa[i] - ha["Right"]).length) > 0.15]
print("MOVED", len(moved), "FAR_FROM_HANDS", len(far), "MAX", round(max([d for _, d in moved] or [0]) * 1000, 2))
bone_moved = [(n, round((x - y).length * 1000, 2)) for n, x, y in zip(na, ja, jb) if (x - y).length > 1e-4 and "Hand" not in n]
print("NONHAND_BONES_MOVED", bone_moved[:10])
lo = lambda P, k: round(min(p[k] for p in P), 4)
hi = lambda P, k: round(max(p[k] for p in P), 4)
print("BBOX_A", [(lo(pa, k), hi(pa, k)) for k in range(3)])
print("BBOX_B", [(lo(pb, k), hi(pb, k)) for k in range(3)])
