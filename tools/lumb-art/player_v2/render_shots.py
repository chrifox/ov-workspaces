"""Render rest and posed shots of a built character FBX. Usage: blender -b --python render_shots.py -- config.json out_prefix
Poses use real Mixamo clips from the Unity project (same 65-bone names) so skinning is judged under motion, not just in T-pose."""
import sys, json, os, math
import numpy as np, bpy
from mathutils import Vector
args = sys.argv[sys.argv.index("--") + 1:]; cfg = json.load(open(args[0])); prefix = args[1]
CL = "B:/Users/confo/repos/lumb/Assets/Art/Player/Mixamo/"
POSES = [("rest", None, 1), ("kneel", "KneelingDown.fbx", 120), ("kneel_end", "KneelingDown.fbx", 167), ("bow_aim", "Longbow_AimOverdraw.fbx", 80),
         ("axe_swing", "Axe_Combo.fbx", 30), ("axe_swing2", "Axe_Combo.fbx", 60)]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=os.path.join(cfg["out_dir"], cfg["fbx_name"]))
arm = next(o for o in bpy.data.objects if o.type == "ARMATURE"); body = next(o for o in bpy.data.objects if o.type == "MESH")
mat = bpy.data.materials.new("m"); mat.use_nodes = True; nt = mat.node_tree; bsdf = nt.nodes["Principled BSDF"]
a = nt.nodes.new("ShaderNodeTexImage"); a.image = bpy.data.images.load(os.path.join(cfg["textures"], cfg["prefix"] + "_albedo.png"))
nt.links.new(a.outputs[0], bsdf.inputs["Base Color"])
mi = [p.material_index for p in body.data.polygons]; body.data.materials.clear(); body.data.materials.append(mat)
hp = os.path.join(cfg["textures"], cfg["prefix"] + "_head_albedo.png")
if os.path.exists(hp):
    m2 = bpy.data.materials.new("h"); m2.use_nodes = True; b2 = m2.node_tree.nodes["Principled BSDF"]; t2 = m2.node_tree.nodes.new("ShaderNodeTexImage"); t2.image = bpy.data.images.load(hp); m2.node_tree.links.new(t2.outputs[0], b2.inputs["Base Color"]); body.data.materials.append(m2)
for p_, k in zip(body.data.polygons, mi): p_.material_index = min(k, len(body.data.materials) - 1)
sc = bpy.context.scene; sc.render.engine = "BLENDER_WORKBENCH"; sc.view_settings.view_transform = "Standard"; sc.render.resolution_x = 560; sc.render.resolution_y = 760
sh = sc.display.shading; sh.light = "STUDIO"; sh.color_type = "TEXTURE"; sh.show_shadows = False; sh.show_cavity = False
sc.world = bpy.data.worlds.new("w"); sc.world.color = (0.32, 0.33, 0.35)
cam = bpy.data.objects.new("c", bpy.data.cameras.new("c")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = "ORTHO"
hips_z = (arm.matrix_world @ arm.data.bones["mixamorig:Hips"].head_local).z
def bounds():
    dg = bpy.context.evaluated_depsgraph_get(); ev = body.evaluated_get(dg); me = ev.to_mesh()
    co = np.array([ev.matrix_world @ v.co for v in me.vertices]); ev.to_mesh_clear(); return co.min(0), co.max(0)
def shot(name, views):
    mn, mx = bounds(); ctr = (mn + mx) / 2; size = max(mx[2] - mn[2], mx[0] - mn[0]) * 1.12
    for vn, (loc, rot) in views.items():
        cam.data.ortho_scale = size; cam.location = Vector(ctr) + Vector(loc) * 4; cam.rotation_euler = [math.radians(r) for r in rot]
        sc.render.filepath = f"{prefix}_{name}_{vn}.png"; bpy.ops.render.render(write_still=True)
VIEWS = {"front": ((0, -1, 0), (90, 0, 0)), "side": ((1, 0, 0), (90, 0, 90))}
for name, clip, frame in POSES:
    if clip:
        before = set(bpy.data.objects); acts = set(bpy.data.actions)
        bpy.ops.import_scene.fbx(filepath=CL + clip)
        newarm = next(o for o in bpy.data.objects if o not in before and o.type == "ARMATURE")
        act = newarm.animation_data.action
        ratio = hips_z / (newarm.matrix_world @ newarm.data.bones["mixamorig:Hips"].head_local).z
        act = newarm.animation_data.action; sc.frame_set(frame); bpy.context.view_layer.update()
        # world-space retarget: aim every bone of OUR rig along the clip rig's bone direction (independent of each rig's local bone axes / roll)
        from mathutils import Matrix
        inv = arm.matrix_world.to_3x3().inverted(); depth = lambda pb: len(pb.parent_recursive)
        for pb in sorted(arm.pose.bones, key=depth):
            cp = newarm.pose.bones.get(pb.name)
            if cp is None: continue
            cur = pb.matrix.copy(); d0 = (pb.tail - pb.head).normalized(); dt = inv @ ((newarm.matrix_world @ cp.tail) - (newarm.matrix_world @ cp.head)); dt.normalize()
            R = d0.rotation_difference(dt).to_matrix(); M = Matrix.Translation(cur.translation) @ (R @ cur.to_3x3()).to_4x4()
            if pb.parent is None: M.translation = inv @ ((newarm.matrix_world @ cp.head) * ratio) 
            pb.matrix = M; bpy.context.view_layer.update()
        for o in [o for o in bpy.data.objects if o not in before and o != newarm]: bpy.data.objects.remove(o)
        bpy.data.objects.remove(newarm)
    shot(name, VIEWS)
print("PV2 SHOTS DONE")
