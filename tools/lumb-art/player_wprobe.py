import sys

import bpy

bpy.ops.wm.open_mainfile(filepath=sys.argv[sys.argv.index("--") + 1])
for o in bpy.data.objects:
    if o.type != "MESH":
        continue
    sums = [sum(g.weight for g in v.groups) for v in o.data.vertices]
    zs = [v.co.z for v in o.data.vertices]
    print("W", o.name, len(sums), "min", round(min(sums), 3), "lt0.9", sum(1 for s in sums if s < 0.9), "z", round(min(zs), 3), round(max(zs), 3), "loc", tuple(round(x, 3) for x in o.location), tuple(round(x, 3) for x in o.scale))
