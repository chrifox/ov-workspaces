import json
import sys

args = sys.argv[sys.argv.index("--") + 1:]
sys.path.insert(0, args[0])
import bpy
from mathutils import Vector

from unity_tools.blender_lib import character_head as H, character_head_lids as L
from unity_tools.character import head_lids

bpy.ops.wm.open_mainfile(filepath=args[1])
cfg = json.load(open(args[2], encoding="utf-8"))
head = H.head_object(cfg)
if head.data.shape_keys:
    for k in head.data.shape_keys.key_blocks[1:]:
        k.value = 0.0
rig = H.lid_rig(cfg, head)
prof = rig.profile
for side, border in zip(("l", "r"), prof.borders):
    print("side", side, "n", len(border))
    n = len(border)
    for k, p in enumerate(border):
        a, b = border[k - 1], border[(k + 1) % n]
        t = 0.0 if b[0] == a[0] else (p[0] - a[0]) / (b[0] - a[0])
        lerp = a[2] + (b[2] - a[2]) * t
        print("  k %2d s %+.3f part %s x %+.5f y %+.5f z %+.5f dev %+.5f r %.5f" % (
            k, prof.s_of(p), prof.part_of(p), p[0], p[1], p[2], p[2] - lerp, head_lids.length(p)))
for part in ("upper", "lower"):
    worst = (0.0, None)
    for mine, other in ((0, 1), (1, 0)):
        for p in prof.borders[mine]:
            if abs(prof.s_of(p)) < 1.0 and prof.part_of(p) == part:
                d = head_lids.loop_distance(p, prof.borders[other])
                if d > worst[0]:
                    worst = (d, (mine, prof.s_of(p), p))
    print("asym", part, worst)
