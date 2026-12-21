import sys

import bpy
from mathutils import Vector

sys.path.insert(0, "B:/Users/confo/ov-workspace/.cache/worktrees/unity-tools/T-014")
o = bpy.data.objects["Lid_Shell"]
head = bpy.data.objects["PlayerMale_Mesh"]
keys = o.data.shape_keys.key_blocks
n = len(o.data.vertices) // 2
rows = 11
c = Vector(head["eye_l"])
mw = o.matrix_world
for k in range(17):
    i = k * rows
    b = mw @ keys["Basis"].data[i].co - c
    s = mw @ keys["Blink_Upper_L"].data[i].co - c
    print("col %2d rest y %.4f z %.4f  closed y %.4f z %.4f  half z %.4f" % (k, b.y, b.z, s.y, s.z, (b.z + s.z) / 2))
hk = head.data.shape_keys.key_blocks
lower = [i for i, v in enumerate(head.data.vertices) if any(g.group == head.vertex_groups["Lid_Lower_L"].index and g.weight > 0 for g in v.groups)]
hm = head.matrix_world
pts = sorted(((hm @ hk["Basis"].data[i].co) - c for i in lower), key=lambda p: p.x)
for p in pts[:: max(1, len(pts) // 20)]:
    print("lower x %.4f y %.4f z %.4f r %.4f" % (p.x, p.y, p.z, p.length))
