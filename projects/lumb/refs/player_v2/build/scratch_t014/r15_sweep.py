import contextlib
import io
import random
import sys

args = sys.argv[sys.argv.index("--") + 1:]
sys.path.insert(0, args[0])

import bpy

from unity_tools.blender_lib import character_head as H, character_head_lashes as L, character_head_seal as Z, character_head_shell as S
from unity_tools.character import head_config

cfg = head_config.load(args[1])
quiet = io.StringIO()
bpy.ops.wm.open_mainfile(filepath=H.blend_path(cfg, "eyeballs"))
with contextlib.redirect_stdout(quiet):
    H.run_phase(cfg, "shapes")
head, shell = H.head_object(cfg), S.shell_objects()[0]
rig = H.lid_rig(cfg, head)
base = dict(cfg["seal"])
space = {"degrees": [3.0, 3.5, 4.0], "max_lift": [0.0002, 0.0005, 0.0008, 0.0011, 0.0014], "lift_passes": [1, 2, 3], "lift_rows": [2, 3, 4, 6],
         "margin_full": [0.0, 0.0003, 0.0006, 0.001], "margin_reach": [0.0012, 0.0018, 0.0025, 0.0035],
         "lower_full": [0.0006, 0.0012, 0.0018], "lower_reach": [0.0025, 0.0035, 0.005], "lower_behind": [0.0003, 0.0006, 0.001, 0.0014],
         "behind": [0.00005, 0.00015, 0.00025, 0.0004, 0.0006], "medial_inset": [0.0004, 0.0008], "medial_columns": [2, 3, 4]}
random.seed(15)
best = []
current, score_now = base, None
for step in range(int(args[2])):
    if step == 0:
        trial = dict(base)
    else:
        trial = dict(current)
        for key in random.sample(sorted(space), random.choice([1, 1, 2, 3])):
            trial[key] = random.choice(space[key])
    if trial["margin_full"] >= trial["margin_reach"]:
        continue
    cfg["seal"] = trial
    for o in [head, shell] + L.lash_objects():
        for name in head_config.SEAL_KEYS.values():
            if name in o.data.shape_keys.key_blocks:
                o.shape_key_remove(o.data.shape_keys.key_blocks[name])
    with contextlib.redirect_stdout(quiet):
        Z.build_seal(cfg, head, shell)
        v = Z.pose_values(1.0, 1.0)
        head_tree = S.posed_tree([head], v)
        overlap = len(S.posed_tree([shell], v).overlap(head_tree))
        state = Z.shell_state(cfg, head, rig, shell)
        buried, tip = Z.closed_lash_state(head, head_tree)
        near = Z.path_clearance([shell], head, head_config.eye_radius(cfg))
    bad = min(c or 0.0 for c in state["seal_cover"]) < 0.0005 or state["seal_rim_wiggles"] or near < 0.0003
    score = overlap + 2 * state["seal_rim_hidden"] + 0.2 * buried + (1000 if bad else 0)
    row = (score, overlap, state["seal_rim_hidden"], buried, round(tip * 1e3, 2), [round(c * 1e3, 2) for c in state["seal_cover"]], {k: x for k, x in trial.items() if x != base[k]})
    best.append(row)
    if score_now is None or score <= score_now:
        current, score_now = trial, score
    if step == 0:
        print("SW base", row, flush=True)
for row in sorted(best, key=lambda r: r[0])[:8]:
    print("SW", row, flush=True)
