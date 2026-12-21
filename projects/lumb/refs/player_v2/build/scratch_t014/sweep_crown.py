import sys

import bpy
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1:]
sys.path.insert(0, args[0])
from unity_tools.blender_lib import character_head as H, character_head_audit as A, character_head_shell as S
from unity_tools.character import head_config, head_lids

cfg = head_config.load(args[1])
H.run_phase(cfg, "shapes")
head, arm = H.head_object(cfg), H.armature_object(cfg)
rig = H.lid_rig(cfg, head)
crease = cfg["tint"]["crease_height"]
base = dict(cfg["shell"])
def kinds(o):
    from unity_tools.blender_lib import character_head_eyes as E
    tree, owners = A.owned_tree([[head], [o], E.eye_objects()], dict.fromkeys(A.BLINK_KEYS, 1.0))
    ray, found = Vector((0.0, 1.0, 0.0)), {}
    for side in H.SIDES:
        c = Vector(head["eye_" + side])
        half, up, down = cfg["eyes"][side]["opening"]
        for i in range(int(2 * half / A.GAP_STEP) + 1):
            for j in range(int((up + down) / A.GAP_STEP) + 1):
                dx, dz = -half + i * A.GAP_STEP, -down + j * A.GAP_STEP
                _, normal, index, _ = tree.ray_cast(Vector((c.x + dx, c.y - A.GAP_REACH, c.z + dz)), ray, 2 * A.GAP_REACH)
                kind = "none" if index is None else "eye" if owners[index] == 2 else ("head", "shell")[owners[index]] + "-back" if normal.dot(ray) > 0 else None
                if kind:
                    found.setdefault((side, kind), []).append((round(dx * 1e3, 1), round(dz * 1e3, 1)))
    return found


for crown, corner, gap, passes in ((6, 20, .0003, 0), (6, 20, .0003, 12)):
    print("SWEEP gap", gap)
    cfg["shell"] = dict(base, crown=crown, corner_span=corner, contain_gap=gap, contain_passes=passes)
    for o in S.shell_objects():
        bpy.data.objects.remove(o)
    o = S.build_shell(cfg, head, arm)
    for key, spots in kinds(o).items():
        print("KIND passes", passes, key, len(spots), spots)
    n, cols =len(o.data.vertices) // 2, len(o[S.S_PROPERTY])
    rows = n // cols
    closed = o.data.shape_keys.key_blocks[S.KEYS["l"]].data
    tops = [rig.profile.height(head_lids.sub(tuple(closed[k * rows + rows - 1].co), rig.centre))[2] * 1e3 for k in range(cols)]
    values = dict.fromkeys(A.BLINK_KEYS, 1.0)
    overlap = [len(S.posed_tree([o], dict.fromkeys(A.BLINK_KEYS, b)).overlap(S.blink_tree(head, b))) for b in (0.0, 0.5, 1.0)]
    print("SWEEP crown %s corner %s passes %s gaps %s sclera %s outside %s overlap %s crease %.2f tops %s" % (
        crown, corner, passes, A.opening_gaps(cfg, head, values), A.visible_sclera(cfg, head, values), S.outside_skin(head, o), overlap, crease * 1e3, [round(t, 1) for t in tops]), flush=True)
