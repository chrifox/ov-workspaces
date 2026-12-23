"""Orrin Pell: stooped old man, static mesh. blender -b --python orrin.py -- <out_dir> <PlayerMale.fbx>"""
import math
import os
import sys

import bpy
from mathutils import Matrix, Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common

args = sys.argv[sys.argv.index("--") + 1:]
out = common.out_dir()
common.clear_scene()
bpy.ops.import_scene.fbx(filepath=args[1])

rig = next(o for o in bpy.data.objects if o.type == "ARMATURE")
rig.animation_data_clear()
bpy.context.view_layer.update()
corners = [o.matrix_world @ Vector(c) for o in bpy.data.objects if o.type == "MESH" for c in o.bound_box]
tall = max(c.z for c in corners) - min(c.z for c in corners)
print("ORRIN source height", tall, rig.scale)
rig.scale = rig.scale * (1.78 / tall)
bpy.context.view_layer.update()


def bone(suffix):
    return next((b for b in rig.pose.bones if b.name.split(":")[-1].lower() == suffix.lower()), None)


def point(suffix, target):
    """Rotate a bone so it points along a world direction."""
    b = bone(suffix)
    if b is None:
        print("MISSING BONE", suffix)
        return
    bpy.context.view_layer.update()
    world = rig.matrix_world @ b.matrix
    current = (world.to_3x3() @ Vector((0, 1, 0))).normalized()
    turn = current.rotation_difference(Vector(target).normalized()).to_matrix().to_4x4()
    pivot = Matrix.Translation(world.translation)
    b.matrix = rig.matrix_world.inverted() @ pivot @ turn @ pivot.inverted() @ world
    bpy.context.view_layer.update()


point("Spine1", (0, -0.22, 1))
point("Spine2", (0, -0.38, 1))
point("Neck", (0, -0.45, 1))
point("Head", (0, -0.12, 1))
for side, x in (("Left", 1), ("Right", -1)):
    point(side + "Arm", (0.22 * x, -0.05, -1))
    point(side + "ForeArm", (0.05 * x, -0.45, -1))


def world_of(suffix):
    return rig.matrix_world @ bone(suffix).head


head, neck, chest = world_of("Head"), world_of("Neck"), world_of("Spine2")
hips, hand_r = world_of("Hips"), world_of("RightHand")


def material(name, rgb):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    shader = m.node_tree.nodes["Principled BSDF"]
    shader.inputs["Base Color"].default_value = (*rgb, 1)
    shader.inputs["Roughness"].default_value = 0.95
    m.diffuse_color = (*rgb, 1)
    return m


skin = material("Orrin_Skin", (0.22, 0.14, 0.1))
tunic = material("Orrin_Tunic", (0.055, 0.045, 0.035))
cloak = material("Orrin_Cloak", (0.035, 0.05, 0.04))
beard = material("Orrin_Beard", (0.35, 0.34, 0.32))
wood = material("Orrin_Wood", (0.09, 0.05, 0.025))
leather = material("Orrin_Leather", (0.1, 0.055, 0.03))
boot = material("Orrin_Boot", (0.012, 0.009, 0.007))

depsgraph = bpy.context.evaluated_depsgraph_get()
bodies = []
for obj in [o for o in bpy.data.objects if o.type == "MESH"]:
    mesh = bpy.data.meshes.new_from_object(obj.evaluated_get(depsgraph))
    mesh.transform(obj.matrix_world)
    baked = bpy.data.objects.new("Orrin_" + obj.name, mesh)
    bpy.context.scene.collection.objects.link(baked)
    heights = [neck.z - 0.02]
    mesh.materials.clear()
    mesh.materials.append(tunic)
    mesh.materials.append(skin)
    mesh.materials.append(boot)
    for face in mesh.polygons:
        c = face.center
        bare = c.z > heights[0] and abs(c.x - head.x) < 0.11 or(Vector(c) - hand_r).length < 0.14 or (Vector(c) - world_of("LeftHand")).length < 0.14
        face.material_index = 2 if c.z < 0.42 else 1 if bare else 0
    bodies.append(baked)
    bpy.data.objects.remove(obj)
bpy.data.objects.remove(rig)


def finish(name, mat):
    obj = bpy.context.object
    obj.name = "Orrin_" + name
    obj.data.materials.clear()
    obj.data.materials.append(mat)
    return obj


def lathe(name, rings, mat, gap=0.0, segments=28):
    """rings: (centre, radius_x, radius_y). gap: radians left open at the front (-Y)."""
    verts, faces = [], []
    for i, (centre, rx, ry) in enumerate(rings):
        for s in range(segments + 1):
            a = -math.pi / 2 + gap / 2 + (2 * math.pi - gap) * s / segments
            fold = 1 + 0.05 * math.sin(a * 9 + i)
            verts.append(Vector(centre) + Vector((math.cos(a) * rx * fold, math.sin(a) * ry * fold, 0)))
    row = segments + 1
    for i in range(len(rings) - 1):
        for s in range(segments):
            faces.append((i * row + s, i * row + s + 1, (i + 1) * row + s + 1, (i + 1) * row + s))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    obj = bpy.data.objects.new("Orrin_" + name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    mesh.materials.append(mat)
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    solid = obj.modifiers.new("solid", "SOLIDIFY")
    solid.thickness = 0.012
    bpy.ops.object.modifier_apply(modifier=solid.name)
    obj.select_set(False)
    return obj


lathe("Cloak", [
    ((0, chest.y + 0.08, 0.42), 0.36, 0.26),
    ((0, hips.y + 0.07, hips.z), 0.29, 0.21),
    ((0, chest.y + 0.05, chest.z), 0.4, 0.26),
    ((0, neck.y + 0.04, neck.z - 0.04), 0.34, 0.21),
    ((0, neck.y, neck.z + 0.05), 0.11, 0.11),
], cloak, gap=1.5)
lathe("Skirt", [
    ((0, hips.y, 0.5), 0.23, 0.18),
    ((0, hips.y, hips.z + 0.06), 0.18, 0.14),
], tunic)
lathe("Belt", [
    ((0, hips.y, hips.z + 0.02), 0.195, 0.155),
    ((0, hips.y, hips.z + 0.09), 0.19, 0.15),
], leather)
lathe("Hood", [
    ((0, head.y + 0.02, head.z - 0.05), 0.16, 0.16),
    ((0, head.y + 0.01, head.z + 0.09), 0.145, 0.16),
    ((0, head.y + 0.03, head.z + 0.2), 0.11, 0.13),
    ((0, head.y + 0.09, head.z + 0.26), 0.01, 0.01),
], cloak, gap=2.0)

bpy.ops.mesh.primitive_cone_add(vertices=14, radius1=0.012, radius2=0.075, depth=0.24, location=(0, head.y - 0.11, head.z - 0.08))
finish("Beard", beard).scale = (1.0, 0.55, 1.0)

staff_at = Vector((hand_r.x - 0.04, hand_r.y - 0.03, 0))
bpy.ops.mesh.primitive_cylinder_add(vertices=10, radius=0.022, depth=1.55, location=(staff_at.x, staff_at.y, 0.775))
finish("Staff", wood)
bpy.ops.mesh.primitive_uv_sphere_add(segments=10, ring_count=6, radius=0.045, location=(staff_at.x, staff_at.y, 1.56))
finish("StaffKnot", wood)

bpy.ops.mesh.primitive_cube_add(size=1, location=(0.25, hips.y - 0.02, hips.z - 0.09))
satchel = finish("Satchel", leather)
satchel.scale = (0.1, 0.19, 0.17)
bevel = satchel.modifiers.new("bevel", "BEVEL")
bevel.width, bevel.segments = 0.12, 3

bpy.ops.object.select_all(action="SELECT")
bpy.context.view_layer.objects.active = bodies[0]
bpy.ops.object.convert(target="MESH")
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
bpy.ops.object.join()
orrin = bpy.context.object
orrin.name = orrin.data.name = "OrrinPell"
orrin.scale = (0.95, 0.95, 0.93)
bpy.ops.object.transform_apply(scale=True)
bpy.ops.export_scene.fbx(filepath=os.path.join(out, "OrrinPell.fbx"), use_selection=True,
                         apply_scale_options="FBX_SCALE_ALL", axis_forward="-Z", axis_up="Y", bake_space_transform=True)
low = min(v.co.z for v in orrin.data.vertices)
high = max(v.co.z for v in orrin.data.vertices)
print("ORRIN height", low, high, "verts", len(orrin.data.vertices))
common.render_previews(out, "orrin")
