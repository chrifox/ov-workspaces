import os
import sys

import bpy


def out_dir():
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    if not args:
        raise SystemExit("usage: blender -b --python <script> -- <out_dir>")
    path = os.path.abspath(args[0])
    os.makedirs(path, exist_ok=True)
    return path


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def export_gltf(folder, name):
    path = os.path.join(folder, name + ".glb")
    bpy.ops.export_scene.gltf(filepath=path, export_format="GLB", export_animations=True)
    return path


def render_previews(folder, name, angles=(0, 90, 180, 270), size=512):
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = scene.render.resolution_y = size
    cam = bpy.data.objects.new("PreviewCam", bpy.data.cameras.new("PreviewCam"))
    scene.collection.objects.link(cam)
    scene.camera = cam
    sun = bpy.data.objects.new("PreviewSun", bpy.data.lights.new("PreviewSun", "SUN"))
    scene.collection.objects.link(sun)
    sun.rotation_euler = (0.9, 0.2, 0.6)
    import math
    from mathutils import Vector
    for deg in angles:
        rad = math.radians(deg)
        cam.location = (5 * math.sin(rad), -5 * math.cos(rad), 3)
        direction = Vector((0, 0, 1)) - cam.location
        cam.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
        scene.render.filepath = os.path.join(folder, "%s_preview_%03d.png" % (name, deg))
        bpy.ops.render.render(write_still=True)
