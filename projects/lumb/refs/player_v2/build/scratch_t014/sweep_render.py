import os
import sys

import bpy
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1:]
sys.path.insert(0, args[0])
from unity_tools.blender_lib import character_head as H, character_head_audit as A, character_head_proof as P, character_head_shell as S
from unity_tools.character import head_config

out = args[2]
cfg = head_config.load(args[1])
H.run_phase(cfg, "shapes")
head, arm = H.head_object(cfg), H.armature_object(cfg)
rig = H.lid_rig(cfg, head)
P.skin_roughness(cfg)
P.show_tint(cfg, True)
base = dict(cfg["shell"])
for crown, corner in ((8, 20), (9, 20), (10, 20), (9, 30)):
    cfg["shell"] = dict(base, crown=crown, corner_span=corner)
    for o in S.shell_objects():
        bpy.data.objects.remove(o)
    o = S.build_shell(cfg, head, arm)
    keys = o.data.shape_keys.key_blocks
    n = len(o.data.vertices) // 2
    top = S.top_height(rig.profile, rig.centre, o, [tuple(v.co) for v in keys[S.KEYS["l"]].data])
    overlap = [len(S.posed_tree([o], dict.fromkeys(A.BLINK_KEYS, b)).overlap(S.blink_tree(head, b))) for b in (0.5, 1.0)]
    print("SWEEP crown %s corner %s top %.2f mm gaps %s outside %s overlap %s" % (
        crown, corner, top * 1e3, A.opening_gaps(cfg, head, dict.fromkeys(A.BLINK_KEYS, 1.0)), S.outside_skin(head, o), overlap), flush=True)
    P.skin_roughness(cfg)
    P.clear_scene_extras()
    frame = P.head_frame(cfg)
    P.pose(cfg, P.FINAL_SHOTS["eyes_closed"])
    P.render_settings(cfg)
    P.camera(cfg, frame["centre"], frame["eyes"] + Vector((0.0, -head_config.eye_radius(cfg), 0.0)), 0.0, 2.0)
    P.lights("studio", frame["centre"], frame["size"])
    bpy.context.view_layer.update()
    P.crop_to_eyes(cfg, frame)
    bpy.context.scene.render.filepath = os.path.join(out, "crown_%s_%s.png" % (crown, corner))
    bpy.ops.render.render(write_still=True)
