import json
import os
import sys

args = sys.argv[sys.argv.index("--") + 1:]
sys.path.insert(0, args[0])

import bpy

from unity_tools.blender_lib import character_head as H, character_head_audit as A, character_head_lashes as L, character_head_proof as P, character_head_shell as S
from unity_tools.character import head_audit, head_config

cfg = head_config.load(args[1])
out = args[2]
overrides = json.loads(args[3]) if len(args) > 3 else {}
cfg["seal"].update(overrides)
shots = args[4].split(",") if len(args) > 4 else ["eyes_closed_eyes"]
locked = os.path.join(os.path.dirname(os.path.abspath(__file__)), "f609333")


def keys_of():
    objs = [H.head_object(cfg), S.shell_objects()[0]] + sorted(L.lash_objects(), key=lambda o: o.name)
    return {(o.name, k.name): [tuple(v.co) for v in k.data] for o in objs for k in o.data.shape_keys.key_blocks}


bpy.ops.wm.open_mainfile(filepath=os.path.join(locked, "elias_shapes.blend"))
before = keys_of()
bpy.ops.wm.open_mainfile(filepath=H.blend_path(cfg, "eyeballs"))
H.run_phase(cfg, "shapes")
after = keys_of()
print("NEWKEYS", sorted(set(after) - set(before)))
print("LOCKDIFF", {k: max((max(abs(a - b) for a, b in zip(p, q)) for p, q in zip(v, after[k])), default=0.0) for k, v in before.items() if v != after[k]})
m = A.measure(cfg)
for k in sorted(m):
    if k.startswith("seal"):
        print("M", k, m[k])
for p in head_audit.check(m, cfg):
    print("FAIL", p)
from unity_tools.blender_lib import character_head_seal as Z
from unity_tools.character import head_seal

shell, head = S.shell_objects()[0], H.head_object(cfg)
half = len(shell.data.vertices) // 2
rows = half // len(shell[S.S_PROPERTY])
for b in (0.75, 1.0):
    for v in (Z.pose_values(b, 0.0), Z.pose_values(b, head_seal.seal_value(b))):
        _, polys = S.posed_mesh([shell], v)
        cells = {}
        for a, _ in S.posed_tree([shell], v).overlap(S.posed_tree([head], v)):
            i = min(polys[a])
            key = ("l" if i < half else "r", "low" if i % half % rows < 4 else "top", i % half // rows)
            cells[key] = cells.get(key, 0) + 1
        print("OVERLAP", b, v[head_config.SEAL_KEYS["l"]], sorted(cells.items()))
rig = H.lid_rig(cfg, head)
low = S.posed_mesh([head], Z.LOWER)[0]
shut = S.posed_mesh([head], Z.pose_values(1.0, 1.0))[0]
members = A.lid_members(cfg, head)
for side in H.SIDES:
    rim = [Z.head_lids.sub(rig.local(p)[1], rig.centre) for p in Z.sealed_rim(shell, side)]
    print("SEALRIM", side, [tuple(round(c * 1e3, 1) for c in p) for p in rim])
    c = Z.Vector(head["eye_" + side])
    tree = S.posed_tree([shell], Z.pose_values(1.0, 1.0))
    for i, p in enumerate(shut):
        q = Z.head_lids.sub(rig.local(tuple(p))[1], rig.centre)
        if rig.mirror.side(tuple(p)) != side or not (-9.0 < q[0] * 1e3 < 9.0 and -6.0 < q[2] * 1e3 < 0.0 and q[1] < 0.0 and Z.head_lids.length(q) < 0.014):
            continue
        r = Z.skin_radius(tree, c, p, 0.014)
        if r and Z.head_lids.length(q) > r:
            print("POKE", side, i, i in members, [round(x * 1e3, 1) for x in q], "out %.2f moved %.2f" % ((Z.head_lids.length(q) - r) * 1e3, (p - low[i]).length * 1e3))
    for i in Z.character_head_lids.border_indices(head, c):
        q = Z.head_lids.sub(rig.local(tuple(shut[i]))[1], rig.centre)
        print("SB", side, i, i in members, [round(x * 1e3, 1) for x in q], "moved %.2f" % ((shut[i] - low[i]).length * 1e3))
cfg["output"] = dict(cfg["output"], dir=out, proof_dir=out)
cfg["proof"]["shots"] = {"shapes": shots}
P.render_phase(cfg, "shapes")
