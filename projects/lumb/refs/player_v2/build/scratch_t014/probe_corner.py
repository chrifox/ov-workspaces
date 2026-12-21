import json
import math
import sys

import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree

sys.path.insert(0, "B:/Users/confo/ov-workspace/.cache/worktrees/unity-tools/T-014")
from unity_tools.blender_lib import character_head as H
from unity_tools.blender_lib import character_head_audit as A
from unity_tools.character import head_lids as L

blend, resolved = sys.argv[sys.argv.index("--") + 1:][:2]
cfg = json.load(open(resolved, encoding="utf-8"))
bpy.ops.wm.open_mainfile(filepath=blend)
head = H.head_object(cfg)
rig = H.lid_rig(cfg, head)
mw = head.matrix_world
keys = head.data.shape_keys.key_blocks
basis = keys["Basis"].data
print("profile inner", rig.profile.inner, "outer", rig.profile.outer, "half", rig.profile.half)
up = cfg["shapes"]["blink_upper"]
for side in ("l", "r"):
    name = "Blink_Upper_" + side.upper()
    rows = []
    for i, b in enumerate(basis):
        d = (mw.to_3x3() @ (keys[name].data[i].co - b.co)).length
        if d > 0:
            p = tuple(mw @ b.co)
            s_, q = rig.local(p)
            local = L.sub(q, rig.centre)
            part, w = rig.profile.weight(local)
            raw = L.rotate(q, rig.centre, rig.axis, up * w)
            clamped = L.clamp_target(q, raw, rig.centre, rig.minimum)
            push = L.length(L.sub(clamped, raw))
            rows.append((d, i, rig.profile.s_of(local), w, push, local))
    rows.sort(reverse=True)
    print(side, "moved", len(rows))
    for d, i, s, w, push, local in rows[:6]:
        print("  d %.5f v %d s %.2f w %.2f clamp push %.5f local %s" % (d, i, s, w, push, tuple(round(c, 4) for c in local)))
    print("  clamped count", sum(1 for r in rows if r[4] > 1e-7), "max push %.5f" % max(r[4] for r in rows))

for k in keys[1:]:
    k.value = 1.0 if k.name.startswith("Blink_") else 0.0
bpy.context.view_layer.update()
ev = head.evaluated_get(bpy.context.evaluated_depsgraph_get())
me = ev.to_mesh()
tree = BVHTree.FromPolygons([mw @ v.co for v in me.vertices], [tuple(p.vertices) for p in me.polygons])
radius = cfg["eyes"]["radius"]
hist = {}
for side in ("l", "r"):
    centre = Vector(head["eye_" + side])
    for theta in range(0, A.SAMPLE_DEGREES + 1, 4):
        for beta in range(0, 360, 10 if theta else 360):
            t, b = math.radians(theta), math.radians(beta)
            d = Vector((math.sin(t) * math.cos(b), -math.cos(t), math.sin(t) * math.sin(b)))
            for view in (A.view_direction(*v) for v in A.VIEWS):
                if d.dot(view) > 0.1 and tree.ray_cast(centre + d * radius + view * 1e-5, view, 0.5)[0] is None:
                    p = tuple(centre + d * radius)
                    _, q = rig.local(p)
                    local = L.sub(q, rig.centre)
                    key = (side, round(rig.profile.s_of(local), 1), rig.profile.part_of(local), theta)
                    hist[key] = hist.get(key, 0) + 1
for k in sorted(hist):
    print("sclera", k, hist[k])
