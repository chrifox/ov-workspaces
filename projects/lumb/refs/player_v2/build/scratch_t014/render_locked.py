import sys

args = sys.argv[sys.argv.index("--") + 1:]
sys.path.insert(0, args[0])

import bpy

from unity_tools.blender_lib import character_head as H, character_head_proof as P
from unity_tools.character import head_config

cfg = head_config.load(args[1])
bpy.ops.wm.open_mainfile(filepath=H.blend_path(cfg, "shapes"))
print("retired %d renders" % head_config.retire_batch(cfg), flush=True)
cfg["proof"]["shots"] = {"shapes": ["eyes_closed", "wink", "blink_both", "eyes_look_hard_left", "eyes_look_hard_right"]}
P.render_phase(cfg, "shapes")
