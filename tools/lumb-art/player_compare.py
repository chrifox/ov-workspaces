import math
import os
import sys

import bpy
from mathutils import Euler, Vector

args = sys.argv[sys.argv.index("--") + 1:]
out_dir = args[0]
files = dict(a.split("=", 1) for a in args[1:])

POSES = {
    "rest": {},
    "armsup": {"mixamorig:LeftArm": (0, 0, 80), "mixamorig:RightArm": (0, 0, -80)},
    "walk": {
        "mixamorig:LeftUpLeg": (-35, 0, 0), "mixamorig:RightUpLeg": (25, 0, 0), "mixamorig:LeftLeg": (45, 0, 0),
        "mixamorig:LeftArm": (0, 0, -55), "mixamorig:RightArm": (0, 0, 55),
        "mixamorig:LeftForeArm": (0, 0, 50), "mixamorig:RightForeArm": (0, 0, -35),
    },
    "attack": {
        "mixamorig:Spine1": (0, 25, 0), "mixamorig:RightArm": (-70, 0, -40), "mixamorig:RightForeArm": (0, 0, -90),
        "mixamorig:LeftArm": (0, 0, -35), "mixamorig:LeftForeArm": (0, 0, 70),
        "mixamorig:LeftUpLeg": (-30, 0, 0), "mixamorig:LeftLeg": (50, 0, 0), "mixamorig:RightUpLeg": (20, 0, 0),
    },
}
VIEWS = {"front": (0, -1), "side": (1, 0)}


def setup_scene():
    sc = bpy.context.scene
    sc.render.engine = "BLENDER_WORKBENCH"
    sc.render.resolution_x = 480
    sc.render.resolution_y = 640
    sc.display.shading.light = "STUDIO"
    sc.display.shading.color_type = "TEXTURE"
    sc.world = bpy.data.worlds.new("w")
    sc.world.color = (0.35, 0.35, 0.35)
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = 2.0
    sc.collection.objects.link(cam)
    sc.camera = cam
    return cam


for tag, path in files.items():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=path)
    arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
    cam = setup_scene()
    for pose, rots in POSES.items():
        for pb in arm.pose.bones:
            pb.rotation_mode = "XYZ"
            pb.rotation_euler = Euler((0, 0, 0))
        for name, deg in rots.items():
            arm.pose.bones[name].rotation_euler = Euler([math.radians(d) for d in deg])
        bpy.context.view_layer.update()
        for view, (dx, dy) in VIEWS.items():
            cam.location = Vector((dx * 4, dy * 4, 0.9))
            cam.rotation_euler = Euler((math.radians(90), 0, math.atan2(dy * -1 * 0 + dx * 4 * -1, 0) if False else 0))
            direction = Vector((0, 0, 0.9)) - cam.location
            cam.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
            bpy.context.scene.render.filepath = os.path.join(out_dir, "%s_%s_%s.png" % (tag, pose, view))
            bpy.ops.render.render(write_still=True)
print("RENDERED")
