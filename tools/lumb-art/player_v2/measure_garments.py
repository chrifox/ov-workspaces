"""Texel density of the shipped garments with their tiling fabrics. Usage: blender -b --python measure_garments.py -- <Assets/Resources/Clothing>"""
import sys, os, glob, bpy
import numpy as np

root = sys.argv[sys.argv.index("--") + 1]
bpy.ops.wm.read_factory_settings(use_empty=True)
sizes = sorted({tuple(bpy.data.images.load(p).size) for p in glob.glob(os.path.join(os.path.abspath(root), "Fabrics", "*_albedo.png"))})
print("MEASURE fabric sizes", sizes)
for path in sorted(glob.glob(os.path.join(os.path.abspath(root), "*.fbx"))):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=path)
    area = uvarea = 0.0
    for o in [o for o in bpy.data.objects if o.type == "MESH"]:
        uvs = o.data.uv_layers.active.data
        for p in o.data.polygons:
            v = [o.matrix_world @ o.data.vertices[i].co for i in p.vertices]
            t = [uvs[i].uv for i in p.loop_indices]
            for i in range(1, len(v) - 1):
                area += (v[i] - v[0]).cross(v[i + 1] - v[0]).length / 2
                a, b = t[i] - t[0], t[i + 1] - t[0]
                uvarea += abs(a.x * b.y - a.y * b.x) / 2
    side = sizes[-1][0]
    print(f"MEASURE {os.path.basename(path)} area {area:.3f} m2 density {np.sqrt(uvarea / area) * side / 100:.1f} px/cm")
