import contextlib
import io
import random
import sys
import time

args = sys.argv[sys.argv.index("--") + 1:]
sys.path.insert(0, args[0])

import bpy

from unity_tools.blender_lib import character_head as H, character_head_audit as A, character_head_lashes as L, character_head_seal as Z, character_head_shell as S
from unity_tools.character import head_config, head_lashes

cfg = head_config.load(args[1])
quiet = io.StringIO()
bpy.ops.wm.open_mainfile(filepath=H.blend_path(cfg, "eyeballs"))
with contextlib.redirect_stdout(quiet):
    H.run_phase(cfg, "shapes")
head, shell = H.head_object(cfg), S.shell_objects()[0]
rig = H.lid_rig(cfg, head)
half = len(shell.data.vertices) // 2
rows = half // len(shell[S.S_PROPERTY])


def lashes(name, values):
    tree = S.posed_tree([head], values)
    old = new = 0
    tips = []
    for o in L.lash_objects():
        verts = [tuple(p) for p in S.posed_mesh([o], values)[0]]
        for n, r in enumerate(L.strand_records(o)):
            if r["kind"] != head_lashes.UPPER:
                continue
            for t, p in enumerate(head_lashes.axis_line(verts, n)[1:]):
                g = A.signed_gap(tree, p)
                covered = tree.ray_cast(Z.Vector(p) + Z.FORWARD * 1e-5, Z.FORWARD, 0.05)[0] is not None
                old += g < 0.0
                new += covered
                if t == head_lashes.SEGMENTS - 1:
                    tips.append((round(g * 1e3, 2), covered, o.name, n))
    print("LASH", name, "sign", old, "covered", new, "worst", sorted(tips)[:4], "covered tips", sum(1 for t in tips if t[1]), flush=True)


lashes("f609333 closed", Z.pose_values(1.0, 0.0))
lashes("sealed", Z.pose_values(1.0, 1.0))
start = dict(cfg["seal"], degrees=3.0, max_lift=0.0014, lift_rows=2, margin_full=0.0006, margin_reach=0.0025, lower_full=0.0018, behind=0.0006,
             medial_inset=0.0008, medial_columns=4)
space = {"degrees": [3.0, 3.5], "max_lift": [0.0011, 0.0014, 0.0018, 0.0022], "lift_passes": [1, 2, 4], "lift_rows": [1, 2, 3],
         "margin_full": [0.0003, 0.0006, 0.001, 0.0015], "margin_reach": [0.0018, 0.0025, 0.0035, 0.005], "margin_tuck": [0.0004, 0.0006, 0.0008],
         "lower_full": [0.0012, 0.0018, 0.0024], "lower_behind": [0.0003, 0.0006, 0.001], "behind": [0.0004, 0.0006, 0.0008, 0.0011],
         "medial_inset": [0.0004, 0.0008, 0.0012], "medial_columns": [3, 4, 5], "medial_probe": [0.001, 0.003]}


def attempt(seal):
    cfg["seal"] = seal
    for o in (head, shell):
        for name in head_config.SEAL_KEYS.values():
            if name in o.data.shape_keys.key_blocks:
                o.shape_key_remove(o.data.shape_keys.key_blocks[name])
    with contextlib.redirect_stdout(quiet):
        Z.seal_shell(cfg, head, rig, shell)
        Z.seal_head(cfg, head, rig, shell)
    v = Z.pose_values(1.0, 1.0)
    _, polys = S.posed_mesh([shell], v)
    pairs = S.posed_tree([shell], v).overlap(S.posed_tree([head], v))
    return pairs, polys, Z.rim_hidden(cfg, head, shell)


random.seed(4)
current, now, tried = start, None, 0
clock = time.time()
while time.time() - clock < 50.0:
    trial = dict(current)
    if now is not None:
        for key in random.sample(sorted(space), random.choice([1, 2, 3])):
            trial[key] = random.choice(space[key])
        if trial["margin_full"] >= trial["margin_reach"]:
            continue
    pairs, polys, hidden = attempt(trial)
    tried += 1
    score = len(pairs) + 2 * hidden
    if now is None or score <= now[0]:
        current, now = trial, (score, len(pairs), hidden)
print("SW", tried, now, {k: current[k] for k in space}, flush=True)
pairs, polys, _ = attempt(current)
cells = {}
for a, _ in pairs:
    i = min(polys[a])
    key = ("l" if i < half else "r", "low" if i % half % rows < 4 else "top", i % half // rows)
    cells[key] = cells.get(key, 0) + 1
print("SW cells", sorted(cells.items()), flush=True)
