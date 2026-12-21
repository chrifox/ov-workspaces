import itertools
import json
import math
import sys

import bpy
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1:]
sys.path.insert(0, args[0])
from unity_tools.blender_lib import character_head as H, character_head_audit as A, character_head_shell as S
from unity_tools.character import head_config

cfg = head_config.load(args[1])
grid = json.loads(args[2])
bpy.ops.wm.open_mainfile(filepath=H.blend_path(cfg, "eyeballs"))
H.run_phase(cfg, "shapes")
head, arm = H.head_object(cfg), H.armature_object(cfg)
base = dict(cfg["shell"])
closed = dict.fromkeys(A.BLINK_KEYS, 1.0)


def exposed():
    tree = S.posed_tree([head] + S.shell_objects(), closed)
    radius, out = head_config.eye_radius(cfg), {}
    for side in H.SIDES:
        centre = Vector(head["eye_" + side])
        for theta in range(0, A.SAMPLE_DEGREES + 1, 4):
            for beta in range(0, 360, 10 if theta else 360):
                t, b = math.radians(theta), math.radians(beta)
                d = Vector((math.sin(t) * math.cos(b), -math.cos(t), math.sin(t) * math.sin(b)))
                for v in A.VIEWS:
                    view = A.view_direction(*v)
                    if d.dot(view) > 0.1 and tree.ray_cast(centre + d * radius + view * 1e-5, view, 0.5)[0] is None:
                        out.setdefault((side, v), []).append((round(d.x * radius * 1e3, 1), round(d.z * radius * 1e3, 1)))
    return out


def deep():
    tree = S.posed_tree([head] + S.shell_objects(), closed)
    radius, view, out = head_config.eye_radius(cfg), Vector((0.0, 1.0, -0.035)).normalized(), []
    for side in H.SIDES:
        centre = Vector(head["eye_" + side])
        for i in range(-20, 21):
            for j in range(0, 21):
                target = centre + Vector((i * 0.0003, -radius, j * 0.0002))
                hit = tree.ray_cast(target - view * 0.05, view, 0.1)[0]
                if hit is None or (hit - centre).length < radius + 0.0012:
                    out.append((side, round(i * 0.3, 1), round(j * 0.2, 1)))
    return len(out), out[:4]


for values in itertools.product(*grid.values()):
    extra = dict(zip(grid, values))
    cfg["shell"] = dict(base, **extra)
    for o in S.shell_objects():
        bpy.data.objects.remove(o)
    o = S.build_shell(cfg, head, arm)
    m = S.metrics(cfg, head)
    print("SWEEP", extra, "gaps", A.opening_gaps(cfg, head, closed), "sclera", A.visible_sclera(cfg, head, closed), "overlap", m["shell_head_overlap"],
          "clear %.2f turn %.1f rest %d wiggle %s top %.2f offset %.2f outside %s ratio %.3f" % (
              m["shell_clearance_min"] * 1e3, m["shell_rotation"], m["shell_visible_rest"], m["shell_rim_wiggles"], m["shell_top_height"] * 1e3,
              m["shell_rim_offset"][0] * 1e3, m["shell_outside_skin"], m["shell_skin_ratio"]), "DEEP", deep(), "exposed", {k: len(v) for k, v in exposed().items()}, flush=True)
