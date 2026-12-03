import glob
import os
import sys

import bmesh
import bpy
import numpy as np

REFS = "B:/Users/confo/ov-workspace/projects/lumb/refs/models"
SRC = {"m": "character_m", "f": "character_f"}
TEX = 2048
SMOOTH_SCALE = 0.5
sex, blend, out = sys.argv[sys.argv.index("--") + 1:][:3]
label = "Male" if sex == "m" else "Female"
os.makedirs(out, exist_ok=True)


def select(*objs, active):
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = active


bpy.ops.wm.open_mainfile(filepath=blend)
pieces = [o for o in bpy.data.objects if o.type == "MESH"]
for o in pieces:
    o.modifiers.clear()
    o.parent = None
select(*pieces, active=pieces[0])
bpy.ops.object.join()
body = bpy.context.view_layer.objects.active
for o in list(bpy.data.objects):
    if o is not body:
        bpy.data.objects.remove(o)

fbx = glob.glob(os.path.join(REFS, SRC[sex], "*.fbx"))[0]
fbm = glob.glob(os.path.join(REFS, SRC[sex], "*.fbm"))[0]
before = set(bpy.data.objects)
bpy.ops.import_scene.fbx(filepath=fbx)
imported = [o for o in bpy.data.objects if o not in before]
parts = [o for o in imported if o.type == "MESH"]
for o in imported:
    if o.type != "MESH":
        bpy.data.objects.remove(o)
for p in parts:
    p.parent = None
    p.modifiers.clear()
    p.data.uv_layers[0].name = "SrcUV"


def emission_material(part, kind):
    mat = bpy.data.materials.new("%s_%s" % (part.name, kind))
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    emit = nt.nodes.new("ShaderNodeEmission")
    outn = nt.nodes.new("ShaderNodeOutputMaterial")
    tex = nt.nodes.new("ShaderNodeTexImage")
    img = bpy.data.images.load(os.path.join(fbm, "%s_%s.jpg" % (part.name, kind)))
    if kind != "base_color":
        img.colorspace_settings.name = "Non-Color"
    tex.image = img
    nt.links.new(tex.outputs["Color"], emit.inputs["Color"])
    nt.links.new(emit.outputs[0], outn.inputs[0])
    return mat


select(*parts, active=parts[0])
bpy.ops.object.join()
src = bpy.context.view_layer.objects.active
src_parts = {i: p for i, p in enumerate(parts)}
slot_names = [m.name for m in src.data.materials]
print("SLOTS", slot_names)

sc = bpy.context.scene
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = 4
rb = sc.render.bake
rb.use_selected_to_active = True
rb.cage_extrusion = 0.02
rb.max_ray_distance = 0.08
rb.margin = 16

bmat = body.data.materials[0]
bmat.use_nodes = True
tnode = bmat.node_tree.nodes.new("ShaderNodeTexImage")


def swap_source(kind):
    for i, name in enumerate(slot_names):
        part = name.replace("_material", "")
        src.data.materials[i] = emission_material(type("P", (), {"name": part})(), kind)


def bake(kind, srgb):
    swap_source(kind)
    img = bpy.data.images.new(kind, TEX, TEX, alpha=False)
    img.colorspace_settings.name = "sRGB" if srgb else "Non-Color"
    tnode.image = img
    bmat.node_tree.nodes.active = tnode
    select(src, body, active=body)
    bpy.ops.object.bake(type="EMIT")
    a = np.empty(TEX * TEX * 4, dtype=np.float32)
    img.pixels.foreach_get(a)
    return a.reshape(-1, 4), img


def normal_material(part):
    mat = bpy.data.materials.new(part + "_nrm")
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    outn = nt.nodes.new("ShaderNodeOutputMaterial")
    tex = nt.nodes.new("ShaderNodeTexImage")
    img = bpy.data.images.load(os.path.join(fbm, "%s_normal.jpg" % part))
    img.colorspace_settings.name = "Non-Color"
    tex.image = img
    nm = nt.nodes.new("ShaderNodeNormalMap")
    nt.links.new(tex.outputs["Color"], nm.inputs["Color"])
    nt.links.new(nm.outputs["Normal"], bsdf.inputs["Normal"])
    nt.links.new(bsdf.outputs[0], outn.inputs[0])
    return mat


def bake_normal():
    for i, name in enumerate(slot_names):
        src.data.materials[i] = normal_material(name.replace("_material", ""))
    img = bpy.data.images.new("normal", TEX, TEX, alpha=False)
    img.colorspace_settings.name = "Non-Color"
    tnode.image = img
    bmat.node_tree.nodes.active = tnode
    rb.normal_space = "TANGENT"
    select(src, body, active=body)
    bpy.ops.object.bake(type="NORMAL")
    a = np.empty(TEX * TEX * 4, dtype=np.float32)
    img.pixels.foreach_get(a)
    return a.reshape(-1, 4)


albedo, aimg = bake("base_color", True)
rough, _ = bake("roughness", False)
print("ALBEDO mean", albedo.mean(0), "ROUGH mean", rough.mean(0))


def save(name, arr, space):
    img = bpy.data.images.new(name, TEX, TEX, alpha=True)
    img.colorspace_settings.name = space
    img.pixels.foreach_set(arr.reshape(-1))
    img.filepath_raw = os.path.join(out, "%s_%s.png" % (label.lower(), name))
    img.file_format = "PNG"
    img.save()


albedo[:, 3] = 1.0
save("albedo", albedo, "sRGB")
mask = np.zeros_like(albedo)
mask[:, 3] = (1.0 - rough[:, 0]) * SMOOTH_SCALE
save("mask", mask, "Non-Color")
normal = bake_normal()
normal[:, 3] = 1.0
save("normal", normal, "Non-Color")
print("NORMAL mean", normal.mean(0))
print("DONE")
