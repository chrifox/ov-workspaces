import math
import sys

args = sys.argv[sys.argv.index("--") + 1:]
sys.path.insert(0, args[0])

import bpy
from mathutils import Vector

from unity_tools.blender_lib import character_head as H, character_head_audit as A, character_head_lids as CL, character_head_shell as S
from unity_tools.character import head_config, head_lids

cfg = head_config.load(args[1])
bpy.ops.wm.open_mainfile(filepath=H.blend_path(cfg, "shapes"))
head, shell = H.head_object(cfg), S.shell_objects()[0]
rig = H.lid_rig(cfg, head)
R = head_config.eye_radius(cfg)
blink = dict.fromkeys(A.BLINK_KEYS, 1.0)
hv = S.posed_mesh([head], blink)[0]
tree = S.posed_tree([head], blink)
sv = S.posed_mesh([shell], blink)[0]
n = len(sv) // 2
cols = len(shell[S.S_PROPERTY])
rows = n // cols


def loc(p):
    return head_lids.sub(rig.local(tuple(p))[1], rig.centre)


def show(p):
    q = loc(p)
    return "x %6.2f z %6.2f y %6.2f s %5.2f ang %6.1f rho %5.2f gap %5.2f" % (q[0] * 1e3, q[2] * 1e3, q[1] * 1e3, rig.profile.s_of(q), head_lids.angle_of(q), 1e3 * math.hypot(q[1], q[2]), 1e3 * (head_lids.length(q) - R))


print("mid %.3f half %.3f mm eye R %.3f" % (rig.profile.mid * 1e3, rig.profile.half * 1e3, R * 1e3))
for side, off in (("l", 0), ("r", n)):
    c = Vector(head["eye_" + side])
    print("== BORDER", side)
    for i in CL.border_indices(head, c):
        q = loc(head.matrix_world @ head.data.vertices[i].co)
        print("v%5d %s | %s" % (i, rig.profile.part_of(q), show(hv[i])))
    print("== RIM", side)
    for k in range(cols):
        for j in (0, 1, 5, rows - 1):
            p = sv[off + k * rows + j]
            f = tree.ray_cast(p + Vector((0, -0.05, 0)), Vector((0, 1, 0)))
            d = "none" if f[0] is None else "%6.2f %s" % ((f[0].y - p.y) * 1e3, "front" if f[1].y < 0 else "back")
            print("k%2d j%2d %s | head in front y %s" % (k, j, show(p), d))
