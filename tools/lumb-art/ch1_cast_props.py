"""Tana's arm wrap (runs up +Z from the elbow) and the waystation ledger on its block. blender -b --python ch1_cast_props.py -- <out_dir>"""
import math
import os
import random
import sys

import bpy
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import common

out = common.out_dir()
random.seed(3)


def material(name, rgb):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    shader = m.node_tree.nodes["Principled BSDF"]
    shader.inputs["Base Color"].default_value = (*rgb, 1)
    shader.inputs["Roughness"].default_value = 0.95
    m.diffuse_color = (*rgb, 1)
    return m


def strip(name, mat, start, rise, turns, width, radius, phase, steps=28):
    """A cloth strip wound around +Z."""
    verts, faces = [], []
    count = int(turns * steps)
    for i in range(count + 1):
        t = i / steps
        a = phase + t * 2 * math.pi
        r = radius + random.uniform(-0.0015, 0.0015) + 0.0015 * math.sin(a * 3)
        z = start + rise * t
        for dz, grow in ((0, 0), (width * 0.5, 0.004), (width, 0)):
            verts.append((math.cos(a) * (r + grow), math.sin(a) * (r + grow), z + dz))
    for i in range(count):
        for k in range(2):
            v = i * 3 + k
            faces.append((v, v + 3, v + 4, v + 1))
    mesh = bpy.data.meshes.new(name)
    mesh.from_pydata(verts, [], faces)
    mesh.materials.append(mat)
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    bpy.context.view_layer.objects.active = obj
    solid = obj.modifiers.new("solid", "SOLIDIFY")
    solid.thickness = 0.004
    solid.offset = 1
    return obj


def box(name, mat, size, at, turn=0.0, tilt=0.0, bevel=0.006):
    bpy.ops.mesh.primitive_cube_add(size=1, location=at, rotation=(0, tilt, turn))
    obj = bpy.context.object
    obj.name = name
    obj.scale = size
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    obj.data.materials.append(mat)
    mod = obj.modifiers.new("bevel", "BEVEL")
    mod.width, mod.segments = bevel, 2
    return obj


def export(name):
    bpy.ops.object.select_all(action="SELECT")
    bpy.context.view_layer.objects.active = bpy.context.selected_objects[0]
    bpy.ops.object.convert(target="MESH")
    bpy.ops.object.join()
    obj = bpy.context.object
    obj.name = obj.data.name = name
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    bpy.ops.export_scene.fbx(filepath=os.path.join(out, name + ".fbx"), use_selection=True,
                             apply_scale_options="FBX_SCALE_ALL", axis_forward="-Z", axis_up="Y", bake_space_transform=True)
    print("PROP", name, tuple(round(d, 3) for d in obj.dimensions))
    return obj


common.clear_scene()
linen = material("Wrap_Linen", (0.26, 0.21, 0.14))
stained = material("Wrap_Stained", (0.05, 0.035, 0.035))
strip("WrapLower", linen, 0.04, 0.032, 4.6, 0.038, 0.052, 0.0)
strip("WrapUpper", linen, 0.075, 0.028, 3.4, 0.03, 0.055, 2.4)
strip("WrapStain", stained, 0.105, 0.012, 1.1, 0.022, 0.06, 4.0)
strip("WrapTail", linen, 0.17, 0.05, 0.9, 0.018, 0.064, 1.0)
export("TanaArmWrap")
for o in bpy.context.scene.objects:
    o.scale = (7, 7, 7)
common.render_previews(out, "wrap", angles=(0, 90))

common.clear_scene()
oak = material("Ledger_Oak", (0.07, 0.04, 0.022))
hide = material("Ledger_Hide", (0.12, 0.035, 0.022))
paper = material("Ledger_Paper", (0.45, 0.37, 0.24))
ink = material("Ledger_Ink", (0.02, 0.015, 0.012))
box("Post", oak, (0.2, 0.17, 0.5), (0, 0, 0.25), bevel=0.02)
box("Foot", oak, (0.34, 0.3, 0.07), (0, 0, 0.035), turn=0.1, bevel=0.015)
box("Top", oak, (0.52, 0.38, 0.05), (0, 0, 0.525))
for side in (-1, 1):
    box("Cover", hide, (0.23, 0.31, 0.014), (0.112 * side, 0, 0.564), tilt=-0.07 * side)
    box("Pages", paper, (0.205, 0.285, 0.028), (0.108 * side, 0, 0.583), tilt=-0.07 * side)
    for row in range(7):
        length = random.uniform(0.09, 0.16)
        box("Line", ink, (length, 0.008, 0.002), (0.108 * side - (0.16 - length) / 2, 0.1 - row * 0.033, 0.5985), tilt=-0.07 * side, bevel=0.0005)
box("Spine", hide, (0.026, 0.31, 0.03), (0, 0, 0.565))
box("Ribbon", hide, (0.012, 0.36, 0.004), (0.012, -0.02, 0.601), bevel=0.001)
export("WaystationLedger")
common.render_previews(out, "ledger", angles=(0, 45))
