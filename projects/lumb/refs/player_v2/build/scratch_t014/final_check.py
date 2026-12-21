import sys

import bpy
from mathutils import Vector

sys.path.insert(0, "B:/Users/confo/ov-workspace/.cache/worktrees/unity-tools/T-014")
from unity_tools.blender_lib import character_head as H, character_head_audit as A, character_head_eyes as E, character_head_shell as S
from unity_tools.character import head_config

cfg = head_config.load("B:/Users/confo/ov-workspace/projects/lumb/refs/player_v2/build/head_elias.json")
blink = dict.fromkeys(A.BLINK_KEYS, 1.0)
base = "B:/Users/confo/ov-workspace/projects/lumb/refs/player_v2/build/"
for path in (base + "scratch_t014/round12_shapes.blend", base + "out_elias/elias_shapes.blend"):
    bpy.ops.wm.open_mainfile(filepath=path)
    head, shell = H.head_object(cfg), S.shell_objects()[0]
    tree, owners = A.owned_tree([[head], [shell], E.eye_objects()], blink)
    ray, chains = Vector((0.0, 1.0, 0.0)), {}
    for side in H.SIDES:
        c = Vector(head["eye_" + side])
        half, up, down = cfg["eyes"][side]["opening"]
        for i in range(int(2 * half / A.GAP_STEP) + 1):
            for j in range(int((up + down) / A.GAP_STEP) + 1):
                p = Vector((c.x - half + i * A.GAP_STEP, c.y - A.GAP_REACH, c.z - down + j * A.GAP_STEP))
                chain = []
                while len(chain) < 4:
                    hit, normal, index, _ = tree.ray_cast(p, ray, 2 * A.GAP_REACH)
                    if index is None:
                        chain.append("nothing")
                        break
                    chain.append(("head", "shell", "eye")[owners[index]] + ("-back" if normal.dot(ray) > 0 else "-front"))
                    if chain[-1] != "head-back":
                        break
                    p = hit + ray * 1e-6
                if chain[0] in ("nothing", "head-back", "shell-back") or chain[0].startswith("eye"):
                    key = (side, " > ".join(chain))
                    chains[key] = chains.get(key, 0) + 1
    print("CHAIN", path[-20:], chains)
    n = len(shell.data.vertices) // 2
    rows = n // len(shell[S.S_PROPERTY])
    for b in (0.0, 0.5, 1.0):
        skin = S.blink_tree(head, b)
        near = 0
        for i, q in enumerate(S.posed_mesh([shell], dict.fromkeys(A.BLINK_KEYS, b))[0]):
            out = (q - Vector(head["eye_l" if i < n else "eye_r"])).normalized()
            loc, normal, _, _ = skin.find_nearest(q)
            near += bool(i % n % rows and normal.dot(out) > 0 and (q - loc).dot(normal) > 0 and skin.ray_cast(q + out * 1e-6, out, 0.05)[0] is not None)
        print("NEAREST", path[-20:], "blink", b, "covered vertices with positive closest-point sign", near)
