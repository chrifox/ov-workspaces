import glob
import os
import sys

import bmesh
import bpy
import numpy as np

REFS = "B:/Users/confo/ov-workspace/projects/lumb/refs/models"
SRC = {"m": "character_m", "f": "character_f"}
NAME = {"m": "Male", "f": "Female"}
VOXEL = float(os.environ.get("VOXEL", "0.0035"))
TARGET_FACES = int(os.environ.get("FACES", "15000"))
TEX = int(os.environ.get("TEX", "2048"))
FLIP_BELOW = -0.02
REGIONS = ("Head", "Torso", "Arms", "Legs")

out, sex = sys.argv[sys.argv.index("--") + 1:][:2]
os.makedirs(out, exist_ok=True)
label = NAME[sex]


def select(*objs, active=None):
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = active or objs[-1]


def outwardness(me):
    c = sum((v.co for v in me.vertices), me.vertices[0].co * 0) / len(me.vertices)
    s = n = 0.0
    for p in me.polygons:
        s += p.normal.dot(p.center - c) * p.area
        n += p.area
    return s / n


def prepare_part(o):
    select(o)
    if outwardness(o.data) < FLIP_BELOW:
        bpy.ops.object.mode_set(mode="EDIT")
        bpy.ops.mesh.select_all(action="SELECT")
        bpy.ops.mesh.flip_normals()
        bpy.ops.object.mode_set(mode="OBJECT")
        print("FLIPPED", o.name)
    bm = bmesh.new()
    bm.from_mesh(o.data)
    edges = [e for e in bm.edges if e.is_boundary]
    if edges:
        bmesh.ops.holes_fill(bm, edges=edges, sides=40)
    bm.to_mesh(o.data)
    bm.free()


def image(path, data):
    img = bpy.data.images.load(path)
    if data:
        img.colorspace_settings.name = "Non-Color"
    return img


def source_material(part, fbm):
    mat = bpy.data.materials.new(part.name + "_src")
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    outn = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(bsdf.outputs[0], outn.inputs[0])

    def tex(kind, data):
        p = os.path.join(fbm, "%s_%s.jpg" % (part.name, kind))
        if not os.path.exists(p):
            return None
        n = nt.nodes.new("ShaderNodeTexImage")
        n.image = image(p, data)
        return n

    base = tex("base_color", False)
    if base:
        nt.links.new(base.outputs["Color"], bsdf.inputs["Base Color"])
    rough = tex("roughness", True)
    if rough:
        nt.links.new(rough.outputs["Color"], bsdf.inputs["Roughness"])
    metal = tex("metallic", True)
    emit = nt.nodes.new("ShaderNodeEmission")
    if metal:
        nt.links.new(metal.outputs["Color"], emit.inputs["Color"])
    else:
        emit.inputs["Color"].default_value = (0, 0, 0, 1)
    nrm = tex("normal", True)
    if nrm:
        nm = nt.nodes.new("ShaderNodeNormalMap")
        nt.links.new(nrm.outputs["Color"], nm.inputs["Color"])
        nt.links.new(nm.outputs["Normal"], bsdf.inputs["Normal"])
    part.data.materials.clear()
    part.data.materials.append(mat)
    return bsdf, emit, outn


bpy.ops.wm.read_factory_settings(use_empty=True)
fbx = glob.glob(os.path.join(REFS, SRC[sex], "*.fbx"))[0]
fbm = glob.glob(os.path.join(REFS, SRC[sex], "*.fbm"))[0]
bpy.ops.import_scene.fbx(filepath=fbx)
arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
parts = [o for o in bpy.data.objects if o.type == "MESH"]
shaders = []
for p in parts:
    p.data.uv_layers[0].name = "SrcUV"
    prepare_part(p)
    shaders.append(source_material(p, fbm))
    p.modifiers.clear()
    p.parent = None

select(*parts)
bpy.ops.object.join()
src = bpy.context.view_layer.objects.active
src.name = "Source"
body = src.copy()
body.data = src.data.copy()
body.name = "Body"
bpy.context.scene.collection.objects.link(body)
body.data.materials.clear()
select(body)
body.data.remesh_voxel_size = VOXEL
body.data.use_remesh_preserve_volume = True
bpy.ops.object.voxel_remesh()
body.vertex_groups.clear()
for g in src.vertex_groups:
    body.vertex_groups.new(name=g.name)

bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.select_all(action="SELECT")
bpy.ops.mesh.remove_doubles(threshold=0.0001)
bpy.ops.mesh.normals_make_consistent(inside=False)
bpy.ops.object.mode_set(mode="OBJECT")
dec = body.modifiers.new("Dec", "DECIMATE")
dec.ratio = min(1.0, TARGET_FACES / float(len(body.data.polygons)))
bpy.ops.object.modifier_apply(modifier=dec.name)
bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.select_all(action="SELECT")
bpy.ops.mesh.quads_convert_to_tris()
bpy.ops.mesh.normals_make_consistent(inside=False)
bpy.ops.uv.smart_project(angle_limit=1.15, island_margin=0.004)
bpy.ops.object.mode_set(mode="OBJECT")
bpy.ops.object.shade_smooth()
print("LOW", len(body.data.polygons), len(body.data.vertices))

sc = bpy.context.scene
sc.render.engine = "CYCLES"
sc.cycles.device = "CPU"
sc.cycles.samples = 4
sc.render.bake.use_selected_to_active = True
sc.render.bake.cage_extrusion = 0.015
sc.render.bake.max_ray_distance = 0.06
sc.render.bake.margin = 10
sc.render.bake.normal_space = "TANGENT"

bmat = bpy.data.materials.new("Player%s_Body" % label)
bmat.use_nodes = True
body.data.materials.append(bmat)
tnode = bmat.node_tree.nodes.new("ShaderNodeTexImage")


def bake(kind, btype, srgb, **kw):
    img = bpy.data.images.new(kind, TEX, TEX, alpha=False)
    img.colorspace_settings.name = "sRGB" if srgb else "Non-Color"
    tnode.image = img
    bmat.node_tree.nodes.active = tnode
    select(src, body, active=body)
    bpy.ops.object.bake(type=btype, **kw)
    return img


for b, e, o in shaders:
    b.id_data.links.new(b.outputs[0], o.inputs[0])
albedo = bake("albedo", "DIFFUSE", True, pass_filter={"COLOR"})
normal = bake("normal", "NORMAL", False)
rough = bake("rough", "ROUGHNESS", False)
for b, e, o in shaders:
    b.id_data.links.new(e.outputs[0], o.inputs[0])
metal = bake("metal", "EMIT", False)


def pix(img):
    a = np.empty(TEX * TEX * 4, dtype=np.float32)
    img.pixels.foreach_get(a)
    return a.reshape(-1, 4)


def save(name, arr, srgb_name):
    img = bpy.data.images.new(name, TEX, TEX, alpha=True)
    img.colorspace_settings.name = srgb_name
    img.pixels.foreach_set(arr.reshape(-1))
    img.filepath_raw = os.path.join(out, "%s_%s.png" % (label.lower(), name))
    img.file_format = "PNG"
    img.save()


a = pix(albedo)
a[:, 3] = 1.0
save("albedo", a, "sRGB")
n = pix(normal)
n[:, 3] = 1.0
save("normal", n, "Non-Color")
m = pix(metal)
r = pix(rough)
mask = np.zeros_like(m)
mask[:, 0] = m[:, 0]
mask[:, 1] = m[:, 0]
mask[:, 2] = m[:, 0]
mask[:, 3] = 1.0 - r[:, 0]
save("mask", mask, "Non-Color")
print("METAL mean", float(m[:, 0].mean()), "ROUGH mean", float(r[:, 0].mean()))

body.data.materials.clear()
body.data.materials.append(bmat)
for node in list(bmat.node_tree.nodes):
    if node.type != "OUTPUT_MATERIAL":
        bmat.node_tree.nodes.remove(node)

from mathutils.bvhtree import BVHTree

bvh = BVHTree.FromObject(src, bpy.context.evaluated_depsgraph_get())
sname = {g.index: g.name for g in src.vertex_groups}
for v in body.data.vertices:
    loc, nrm, pi, dist = bvh.find_nearest(v.co)
    poly = src.data.polygons[pi]
    acc = {}
    tw = 0.0
    for si in poly.vertices:
        sv = src.data.vertices[si]
        w = 1.0 / ((sv.co - loc).length + 1e-6)
        tw += w
        for g in sv.groups:
            acc[g.group] = acc.get(g.group, 0.0) + g.weight * w
    for gi, val in acc.items():
        if val / tw > 0.001:
            body.vertex_groups[sname[gi]].add([v.index], val / tw, "REPLACE")
core = abs(arm.data.bones["mixamorig:LeftArm"].head_local.x) - 0.025
cx = arm.data.bones["mixamorig:Spine2"].head_local.x
neck_z = arm.data.bones["mixamorig:Neck"].head_local.z
for gname_ in [g.name for g in body.vertex_groups]:
    short = gname_.replace("mixamorig:", "")
    for pre in ("Left", "Right"):
        short = short[len(pre):] if short.startswith(pre) else short
    if not short.startswith(("Arm", "ForeArm", "Hand")):
        continue
    grp = body.vertex_groups[gname_]
    idx = [v.index for v in body.data.vertices if abs(v.co.x - cx) < core and v.co.z < neck_z]
    if idx:
        grp.remove(idx)
spine = body.vertex_groups["mixamorig:Spine2"]
for v in body.data.vertices:
    if not any(g.weight > 0.001 for g in v.groups):
        spine.add([v.index], 1.0, "REPLACE")
select(body)
bpy.ops.object.mode_set(mode="WEIGHT_PAINT")
bpy.ops.object.vertex_group_smooth(group_select_mode="ALL", factor=0.5, repeat=2, expand=0.0)
bpy.ops.object.vertex_group_limit_total(group_select_mode="ALL", limit=4)
bpy.ops.object.vertex_group_normalize_all(lock_active=False)
bpy.ops.object.mode_set(mode="OBJECT")

me = body.data
good = [v for v in me.vertices if sum(g.weight for g in v.groups) > 0.001]
gset = {v.index for v in good}
for v in me.vertices:
    if v.index not in gset:
        near = min(good, key=lambda g: (g.co - v.co).length_squared)
        for g in near.groups:
            body.vertex_groups[g.group].add([v.index], g.weight, "REPLACE")
        print("ORPHAN", v.index)


def region_of(bone):
    n = bone.replace("mixamorig:", "")
    for pre in ("Left", "Right"):
        if n.startswith(pre):
            n = n[len(pre):]
    if n.startswith(("Head", "Neck")):
        return 0
    if n.startswith(("Hips", "Spine")):
        return 1
    if n.startswith(("Shoulder", "Arm", "ForeArm", "Hand")):
        return 2
    return 3


gname = {g.index: g.name for g in body.vertex_groups}
vreg = []
for v in me.vertices:
    s = [0.0] * 4
    for g in v.groups:
        s[region_of(gname[g.group])] += g.weight
    vreg.append(max(range(4), key=lambda i: s[i]))
freg = []
for p in me.polygons:
    c = [0] * 4
    for vi in p.vertices:
        c[vreg[vi]] += 1
    freg.append(max(range(4), key=lambda i: c[i]))
bm = bmesh.new()
bm.from_mesh(me)
bm.faces.ensure_lookup_table()
for _ in range(3):
    new = list(freg)
    for f in bm.faces:
        nb = [freg[g.index] for e in f.edges for g in e.link_faces if g is not f]
        for k in set(nb):
            if k != freg[f.index] and nb.count(k) >= 2:
                new[f.index] = k
    freg = new
bm.free()
print("REGIONS", [freg.count(i) for i in range(4)])

me.normals_split_custom_set_from_vertices([tuple(v.normal) for v in me.vertices])
for p in me.polygons:
    p.select = False

pieces = []
for i, rname in enumerate(REGIONS):
    o = body.copy()
    o.data = body.data.copy()
    o.name = "Body_" + rname
    bpy.context.scene.collection.objects.link(o)
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bm.faces.ensure_lookup_table()
    drop = [f for f in bm.faces if freg[f.index] != i]
    bmesh.ops.delete(bm, geom=drop, context="FACES")
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
    bm.to_mesh(o.data)
    bm.free()
    pieces.append(o)
    print("PIECE", o.name, len(o.data.polygons))
bpy.data.objects.remove(body)
bpy.data.objects.remove(src)
from mathutils import Matrix

for o in pieces:
    o.data.transform(o.matrix_world)
    o.matrix_world = Matrix.Identity(4)
    o.parent = arm
    mod = o.modifiers.new("Armature", "ARMATURE")
    mod.object = arm
bpy.ops.object.select_all(action="DESELECT")
for o in [arm] + pieces:
    o.select_set(True)
bpy.context.view_layer.objects.active = arm
bpy.ops.export_scene.fbx(
    filepath=os.path.join(out, "Player%s.fbx" % label), use_selection=True, object_types={"MESH", "ARMATURE"},
    add_leaf_bones=False, bake_anim=False, mesh_smooth_type="OFF", path_mode="STRIP", embed_textures=False,
)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, "player_%s.blend" % label.lower()))
print("DONE", [(o.name, len(o.data.vertices)) for o in pieces])
