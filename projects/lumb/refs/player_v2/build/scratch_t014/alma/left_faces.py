import json
import sys

from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1:]
sys.path.insert(0, args[0])
from unity_tools.blender_lib import character_head as H, character_head_lids as L
from unity_tools.character import head_config

cfg = head_config.load(args[1])
H.load_source(cfg)
head = H.head_object(cfg)
left = L.opening_faces(cfg, head, "l", L.texture_pixels(cfg, head))
right = L.mirrored_faces(cfg, head, left)
cells, centres = L.socket_polys(cfg, head, "l")
source = L.socket_polys(cfg, head, "r")[0]
tree = H.head_bvh(head, [head.data.polygons[i] for i in source])
flip = H.mirror(cfg, head)
back = {i for i in cells if source[tree.find_nearest(Vector(flip.point_of(tuple(centres[i]))))[2]] in right}
both = L.tidy(L.Topology(head.data), left | back, set(cells))
print("SETS left", len(left), "right", len(right), "mirrored back", len(back), "union tidy", len(both), "added", len(both - left))
with open(args[2], "w") as f:
    json.dump(sorted(both), f)
