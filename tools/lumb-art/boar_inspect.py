import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bpy
import common
from mathutils import Vector

SRC = "B:/Users/confo/ov-workspace/projects/lumb/refs/boar/source/boar.obj"

out = common.out_dir()
common.clear_scene()
bpy.ops.wm.obj_import(filepath=SRC)
for o in list(bpy.data.objects):
    if o.type == "MESH" and "Plane" in o.name:
        bpy.data.objects.remove(o)
body = [o for o in bpy.data.objects if o.type == "MESH"]
import bmesh
for o in body:
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if max(abs(c) for c in v.co) > 50], context="VERTS")
    bm.to_mesh(o.data)
    bm.free()
print("OBJECTS", [(o.name, len(o.data.vertices), len(o.data.uv_layers), len(o.data.polygons)) for o in body])
for o in body:
    pts = [o.matrix_world @ v.co for v in o.data.vertices]
    print("BOUNDS", [(round(min(p[i] for p in pts), 2), round(max(p[i] for p in pts), 2)) for i in range(3)])

scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE"
scene.render.resolution_x = scene.render.resolution_y = 600
sun = bpy.data.objects.new("S", bpy.data.lights.new("S", "SUN"))
scene.collection.objects.link(sun)
sun.rotation_euler = (0.9, 0.2, 0.6)
sun.data.energy = 4
cam = bpy.data.objects.new("C", bpy.data.cameras.new("C"))
cam.data.type = "ORTHO"
cam.data.ortho_scale = 22
scene.collection.objects.link(cam)
scene.camera = cam
allp = [o.matrix_world @ v.co for o in body for v in o.data.vertices]
ctr = Vector([(min(p[i] for p in allp) + max(p[i] for p in allp)) / 2 for i in range(3)])
for name, off in (("side", (0, -30, 0)), ("front", (30, 0, 0)), ("top", (0, 0, 30))):
    cam.location = ctr + Vector(off)
    cam.rotation_euler = (ctr - cam.location).to_track_quat("-Z", "Y").to_euler()
    scene.render.filepath = os.path.join(out, "inspect_%s.png" % name)
    bpy.ops.render.render(write_still=True)
