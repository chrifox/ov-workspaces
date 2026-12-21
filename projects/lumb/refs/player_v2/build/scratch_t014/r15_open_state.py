import sys

args = sys.argv[sys.argv.index("--") + 1:]
sys.path.insert(0, args[0])

import bpy
import numpy as np

from unity_tools.blender_lib import character_head as H, character_head_proof as P
from unity_tools.character import head_config

cfg = head_config.load(args[1])
blend = H.blend_path(cfg, "shapes") if args[2] == "locked" else args[2]
shots = args[4].split(",")
bpy.ops.wm.open_mainfile(filepath=blend)
cfg["output"] = dict(cfg["output"], dir=args[3], proof_dir=args[3])
cfg["proof"]["shots"] = {"shapes": shots}
paths = P.render_phase(cfg, "shapes")


def pixels(path):
    image = bpy.data.images.load(path)
    out = np.array(image.pixels[:]).reshape(image.size[1], image.size[0], -1)
    return out


for path, other in zip(paths, args[5:]):
    a, b = pixels(path), pixels(other)
    print("DIFF", path, other, "same size", a.shape == b.shape, "max", float(np.abs(a - b).max()) if a.shape == b.shape else None,
          "pixels over 1/255", int((np.abs(a - b).max(axis=2) > 1.5 / 255).sum()) if a.shape == b.shape else None, flush=True)
