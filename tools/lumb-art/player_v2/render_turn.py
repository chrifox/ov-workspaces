"""Rest-pose turnaround: full body front/side/back + head close-ups. Usage: blender -b --python render_turn.py -- config.json out_prefix [fbx_name_override]
Config textures: albedo (+normal) are applied; head part (if the FBX has a 'Head' mesh) gets prefix_head_* textures."""
import sys, json, os, math
import numpy as np, bpy
from mathutils import Vector
args = sys.argv[sys.argv.index("--") + 1:]; cfg = json.load(open(args[0])); prefix = args[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=os.path.join(cfg["out_dir"], args[2] if len(args) > 2 else cfg["fbx_name"]))
meshes = [o for o in bpy.data.objects if o.type == "MESH"]
def mk(png_albedo, png_normal=None):
    m = bpy.data.materials.new("m"); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    a = nt.nodes.new("ShaderNodeTexImage"); a.image = bpy.data.images.load(png_albedo); nt.links.new(a.outputs[0], b.inputs["Base Color"])
    if png_normal:
        n = nt.nodes.new("ShaderNodeTexImage"); n.image = bpy.data.images.load(png_normal); n.image.colorspace_settings.name = "Non-Color"
        nm = nt.nodes.new("ShaderNodeNormalMap"); nt.links.new(n.outputs[0], nm.inputs["Color"]); nt.links.new(nm.outputs[0], b.inputs["Normal"])
    b.inputs["Roughness"].default_value = 0.6; m.use_backface_culling = bool(os.environ.get("CULL")); return m
T = cfg["textures"]; p = cfg["prefix"]
for o in meshes:
    names = [m.name if m else "" for m in o.data.materials]; mi = [p.material_index for p in o.data.polygons]; o.data.materials.clear()
    for n in names or [""]:
        isHead = "head" in n.lower() or (not names[0] and o.name.lower().startswith("head"))
        o.data.materials.append(mk(f"{T}/{p}_head_albedo.png", f"{T}/{p}_head_normal.png") if isHead and os.path.exists(f"{T}/{p}_head_albedo.png") else mk(f"{T}/{p}_albedo.png", f"{T}/{p}_normal.png"))
    for p_, k in zip(o.data.polygons, mi): p_.material_index = k
sc = bpy.context.scene; sc.render.engine = "BLENDER_EEVEE"; sc.view_settings.view_transform = "Standard"
sc.render.resolution_x = 700; sc.render.resolution_y = 900
w = bpy.data.worlds.new("w"); w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.30, 0.30, 0.31, 1); w.node_tree.nodes["Background"].inputs[1].default_value = 0.55; sc.world = w
for loc, e in (((2, -3, 3), 260), ((-3, -2, 1.5), 90), ((0, 3, 2), 90)):
    l = bpy.data.objects.new("l", bpy.data.lights.new("l", "AREA")); l.data.energy = e; l.data.size = 3; l.location = loc
    l.rotation_euler = (Vector((0, 0, 0.9)) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); sc.collection.objects.link(l)
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = "ORTHO"
co = np.concatenate([np.array([o.matrix_world @ v.co for v in o.data.vertices]) for o in meshes]); mn, mx = co.min(0), co.max(0); H = mx[2] - mn[2]
heads = co[co[:, 2] > mn[2] + 0.88 * H]
views = {"front": ((0, -1, 0), (90, 0, 0)), "side": ((1, 0, 0), (90, 0, 90)), "back": ((0, 1, 0), (90, 0, 180))}
for vn, (d, rot) in views.items():
    cam.data.ortho_scale = H * 1.12; cam.location = Vector(((mn[0] + mx[0]) / 2, 0, (mn[2] + mx[2]) / 2)) + Vector(d) * 5
    cam.rotation_euler = [math.radians(r) for r in rot]; sc.render.filepath = f"{prefix}_body_{vn}.png"; bpy.ops.render.render(write_still=True)
hc = Vector((0, 0, heads[:, 2].mean() - 0.01 * H))
for vn, (d, rot) in views.items():
    cam.data.ortho_scale = H * 0.30; cam.location = hc + Vector(d) * 5; cam.rotation_euler = [math.radians(r) for r in rot]
    sc.render.filepath = f"{prefix}_head_{vn}.png"; bpy.ops.render.render(write_still=True)
nc = Vector((0, 0, mn[2] + 0.86 * H))
sc.render.resolution_x = 700; sc.render.resolution_y = 700
for vn, (d, rot) in views.items():
    cam.data.ortho_scale = H * 0.11; cam.location = nc + Vector(d) * 5; cam.rotation_euler = [math.radians(r) for r in rot]
    sc.render.filepath = f"{prefix}_neck_{vn}.png"; bpy.ops.render.render(write_still=True)
sc.render.engine = "BLENDER_WORKBENCH"; sc.display.shading.light = "FLAT"; sc.display.shading.color_type = "TEXTURE"
for vn in ("side", "back"):
    d, rot = views[vn]; cam.data.ortho_scale = H * 0.11; cam.location = nc + Vector(d) * 5; cam.rotation_euler = [math.radians(r) for r in rot]
    sc.render.filepath = f"{prefix}_neckflat_{vn}.png"; bpy.ops.render.render(write_still=True)
print("PV2 TURN DONE")
