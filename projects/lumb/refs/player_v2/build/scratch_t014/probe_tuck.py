import sys

import bpy
from mathutils import Vector

sys.path.insert(0, sys.argv[sys.argv.index("--") + 1])
from unity_tools.blender_lib import character_head_shell as S

head = bpy.data.objects["PlayerMale_Mesh"]
o = S.shell_objects()[0]
n = len(o.data.vertices) // 2
cols = len(o[S.S_PROPERTY])
rows = n // cols
cl = Vector(head["eye_l"])
for b in (0.5, 1.0):
    values = dict.fromkeys(("Blink_Upper_L", "Blink_Upper_R", "Blink_Lower_L", "Blink_Lower_R"), b)
    tree = S.posed_tree([head], values)
    verts, polys = S.posed_mesh([o], values)
    out = []
    for i in range(n):
        d = verts[i] - cl
        hit = tree.ray_cast(cl, d.normalized(), d.length)
        if hit[0] is not None:
            out.append((divmod(i, rows), round((d.length - hit[3]) * 1000, 2)))
    print("blink", b, "outside (k,j) depth mm:", out)
    shell_tree = S.BVHTree.FromPolygons(verts, polys)
    pairs = shell_tree.overlap(tree)
    cells = sorted({divmod(polys[a][0], rows) for a, _ in pairs if polys[a][0] < n})
    print("blink", b, "overlap left cells (k,j of first vertex):", cells)
