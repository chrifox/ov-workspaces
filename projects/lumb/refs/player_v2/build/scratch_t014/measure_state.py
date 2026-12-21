import json
import sys

import bpy
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1:]
sys.path.insert(0, args[0])
from unity_tools.blender_lib import character_head as H, character_head_audit as A, character_head_lashes as L, character_head_shell as S
from unity_tools.character import head_audit, head_config, head_lashes, head_lids

cfg = head_config.load(args[1])
if len(args) > 2 and args[2] == "build":
    H.run_phase(cfg, "shapes")
head = H.head_object(cfg)
shell = S.shell_objects()[0]
m = A.measure(cfg)
for k in sorted(m):
    if k.startswith(("shell", "lash", "opening", "sclera", "canthus", "mirror")):
        print("M", k, m[k])
for p in head_audit.check(m, cfg):
    print("FAIL", p)

rig = H.lid_rig(cfg, head)
cols = len(shell[S.S_PROPERTY])
n = len(shell.data.vertices) // 2
rows = n // cols
print("upper angles", [round(head_lids.interpolate(rig.profile.angles["upper"], s), 1) for s in shell[S.S_PROPERTY]])
print("lower angles", [round(head_lids.interpolate(rig.profile.angles["lower"], s), 1) for s in shell[S.S_PROPERTY]])
print("upper rho mm", [round(1000 * head_lids.interpolate(rig.profile.rho["upper"], s), 2) for s in shell[S.S_PROPERTY]])
print("shell rho mm", [round(1000 * r, 2) for r in shell[S.RHO_PROPERTY]])
print("eye radius mm", 1000 * head_config.eye_radius(cfg))
for b in (0.0, 0.5, 1.0):
    values = dict.fromkeys(A.BLINK_KEYS, b)
    tree = S.posed_tree([head], values)
    verts, polys = S.posed_mesh([shell], values)
    for side, off in (("l", 0), ("r", n)):
        c = Vector(head["eye_" + side])
        ray, near = [], []
        for i in range(n):
            p = verts[off + i]
            d = p - c
            inner = tree.ray_cast(c, d.normalized(), d.length)[0]
            outer = tree.ray_cast(p + d.normalized() * 1e-6, d.normalized(), 0.05)[0]
            g = A.signed_gap(tree, p)
            if inner is not None:
                ray.append((divmod(i, rows), round((p - inner).length * 1000, 2)))
            if g > 0.0:
                near.append((divmod(i, rows), round(g * 1000, 2), "covered" if outer is not None else "open"))
        print("B", b, side, "ray", ray)
        print("B", b, side, "nearest covered", [x for x in near if x[2] == "covered"], "open count", len([x for x in near if x[2] == "open"]))
    st = S.BVHTree.FromPolygons(verts, polys)
    pairs = st.overlap(tree)
    print("B", b, "overlap cells l", sorted({divmod(polys[a][0], rows) for a, _ in pairs if polys[a][0] < n}))
    print("B", b, "overlap cells r", sorted({divmod(min(polys[a]) - n, rows) for a, _ in pairs if polys[a][0] >= n}))
values = dict.fromkeys(A.BLINK_KEYS, 1.0)
tree = S.posed_tree([head], values)
verts, polys = S.posed_mesh([shell], values)
for i, p in enumerate(verts):
    c = Vector(head["eye_l" if i < n else "eye_r"])
    out = (p - c).normalized()
    near, normal, _, dist = tree.find_nearest(p)
    if i % n % rows and normal.dot(out) > 0 and (p - near).dot(normal) > 0 and tree.ray_cast(p + out * 1e-6, out, 0.05)[0] is not None:
        seen = tree.ray_cast(p + Vector((0, -1e-6, 0)), Vector((0, -1, 0)), 0.5)[0] is None
        print("NEAR", "l" if i < n else "r", divmod(i % n, rows), "dist %.2f near-radius-gap %.2f own gap %.2f camera-visible %s" % (dist * 1e3, ((near - c).length - head_config.eye_radius(cfg)) * 1e3, ((p - c).length - head_config.eye_radius(cfg)) * 1e3, seen))
if len(args) > 3:
    from unity_tools.blender_lib import character_head_proof as P
    cfg["output"] = dict(cfg["output"], dir=args[3], proof_dir=args[3])
    P.render_phase(cfg, "shapes")
