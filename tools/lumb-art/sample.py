import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bpy
import common

out = common.out_dir()
common.clear_scene()
bpy.ops.mesh.primitive_cube_add(size=1, location=(0, 0, 0.5))
common.export_gltf(out, "sample")
common.render_previews(out, "sample")
