import hashlib
import sys

import bpy

for path in sys.argv[sys.argv.index("--") + 1:]:
    bpy.ops.wm.open_mainfile(filepath=path)
    for o in sorted((o for o in bpy.data.objects if o.type == "MESH"), key=lambda o: o.name):
        n = len(o.data.vertices)
        shell = "shell_s" in o
        rows = n // (2 * len(o["shell_s"])) if shell else 1
        for k in (o.data.shape_keys.key_blocks if o.data.shape_keys else []):
            pts = [tuple(round(c, 7) for c in k.data[i].co) for i in range(0, n, rows)]
            print("DUMP", path[-20:], o.name + (" rim" if shell else ""), k.name, hashlib.md5(repr(pts).encode()).hexdigest()[:10])
