import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

d, label = sys.argv[sys.argv.index("--") + 1:][:2]
low = label.lower()
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=os.path.join(d, "Player%s.fbx" % label))
arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
meshes = [o for o in bpy.data.objects if o.type == "MESH"]

mat = bpy.data.materials.new("m")
mat.use_nodes = True
nt = mat.node_tree
bsdf = nt.nodes["Principled BSDF"]
a = nt.nodes.new("ShaderNodeTexImage")
a.image = bpy.data.images.load(os.path.join(d, "%s_albedo.png" % low))
n = nt.nodes.new("ShaderNodeTexImage")
n.image = bpy.data.images.load(os.path.join(d, "%s_normal.png" % low))
n.image.colorspace_settings.name = "Non-Color"
nm = nt.nodes.new("ShaderNodeNormalMap")
nt.links.new(a.outputs[0], bsdf.inputs["Base Color"])
nt.links.new(n.outputs[0], nm.inputs["Color"])
nt.links.new(nm.outputs[0], bsdf.inputs["Normal"])
bsdf.inputs["Roughness"].default_value = 0.6
for m in meshes:
    m.data.materials.clear()
    m.data.materials.append(mat)
    m.data.materials[0].use_backface_culling = True

sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE"
sc.render.resolution_x, sc.render.resolution_y = 600, 800
w = bpy.data.worlds.new("w")
w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.35, 0.35, 0.37, 1)
sc.world = w
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c"))
sc.collection.objects.link(cam)
sc.camera = cam
cam.data.type = "ORTHO"
cam.data.ortho_scale = 1.15
for loc, e in (((0, -3, 3), 3.0), ((2, 2, 2), 1.5)):
    L = bpy.data.objects.new("l", bpy.data.lights.new("l", "SUN"))
    L.data.energy = e
    L.rotation_euler = (math.radians(50), 0, math.radians(30 if loc[0] == 0 else 140))
    sc.collection.objects.link(L)

bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode="POSE")
P = arm.pose.bones


def rot(bone, axis, deg):
    pb = P["mixamorig:" + bone]
    head = arm.matrix_world @ pb.head
    R = Matrix.Translation(head) @ Matrix.Rotation(math.radians(deg), 4, axis) @ Matrix.Translation(-head)
    pb.matrix = arm.matrix_world.inverted() @ R @ arm.matrix_world @ pb.matrix
    bpy.context.view_layer.update()


def reset():
    for pb in P:
        pb.rotation_mode = "QUATERNION"
        pb.rotation_quaternion = (1, 0, 0, 0)
        pb.location = (0, 0, 0)
    bpy.context.view_layer.update()


POSES = {
    "idle": [],
    "walk": [("LeftUpLeg", "X", -30), ("LeftLeg", "X", 25), ("RightUpLeg", "X", 25), ("RightArm", "X", -25), ("LeftArm", "X", 25), ("LeftForeArm", "X", -25)],
    "attack": [("Spine1", "Z", 35), ("RightArm", "X", -80), ("RightForeArm", "X", -50), ("LeftUpLeg", "X", -35), ("LeftLeg", "X", 40), ("RightUpLeg", "X", 20), ("LeftArm", "X", -40)],
    "armsup": [("LeftArm", "Y", -130), ("RightArm", "Y", 130), ("LeftForeArm", "X", -40), ("RightForeArm", "X", -40), ("RightLeg", "X", 60), ("RightUpLeg", "X", -60)],
}
mid = Vector((0, 0, 0.44))
for name, ops in POSES.items():
    reset()
    for b, ax, deg in ops:
        rot(b, ax, deg)
    for view, loc in (("front", (0, -3, 0.44)), ("side", (3, 0, 0.44))):
        cam.location = loc
        cam.rotation_euler = (math.radians(90), 0, 0 if view == "front" else math.radians(90))
        sc.render.filepath = os.path.join(d, "%s_%s_%s.png" % (low, name, view))
        bpy.ops.render.render(write_still=True)
print("RENDERED")
