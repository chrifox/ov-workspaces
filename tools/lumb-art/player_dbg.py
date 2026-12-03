import glob
import os
import sys

import bmesh
import bpy
import numpy as np

REFS = "B:/Users/confo/ov-workspace/projects/lumb/refs/models"
SRC = {"m": "character_m", "f": "character_f"}
TEX = 2048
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



import colorsys
def flat(i):
    m=bpy.data.materials.new("flat%d"%i); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
    e=nt.nodes.new("ShaderNodeEmission"); o=nt.nodes.new("ShaderNodeOutputMaterial")
    e.inputs["Color"].default_value=(*colorsys.hsv_to_rgb(i/11.0,1,1),1); nt.links.new(e.outputs[0],o.inputs[0]); return m
for i in range(len(slot_names)): src.data.materials[i]=flat(i)
img=bpy.data.images.new("dbg",TEX,TEX,alpha=False); tnode.image=img; bmat.node_tree.nodes.active=tnode
select(src,body,active=body); bpy.ops.object.bake(type="EMIT")
img.filepath_raw=os.path.join(out,"dbg.png"); img.file_format="PNG"; img.save()
for i,n in enumerate(slot_names):
    vs=[v.co for p in src.data.polygons if p.material_index==i for v in [src.data.vertices[k] for k in p.vertices]]
    import mathutils
    zs=[v.z for v in vs]; xs=[v.x for v in vs]
    print("SLOTBOX",i,n,"z",round(min(zs),2),round(max(zs),2),"x",round(min(xs),2),round(max(xs),2),"hue",i/11.0)
