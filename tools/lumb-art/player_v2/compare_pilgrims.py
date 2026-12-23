"""Elias and Alma side by side from the installed assets: body front, and neck/hand close-ups.
Usage: blender -b --python compare_pilgrims.py -- <Assets/Art/Player> <out_prefix> [body_albedo_dir]"""
import sys, os, math, bpy
from mathutils import Vector

args = sys.argv[sys.argv.index("--") + 1:]
root, prefix, override = args[0], args[1], (args[2] if len(args) > 2 else None)
bpy.ops.wm.read_factory_settings(use_empty=True)


def textured(name, path):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    node = mat.node_tree.nodes.new("ShaderNodeTexImage")
    node.image = bpy.data.images.load(os.path.abspath(path))
    mat.node_tree.links.new(node.outputs[0], mat.node_tree.nodes["Principled BSDF"].inputs["Base Color"])
    mat.node_tree.nodes.active = node
    return mat


for sex, label, x in (("male", "Male", -0.55), ("female", "Female", 0.55)):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=os.path.abspath(f"{root}/Player{label}.fbx"))
    new = [o for o in bpy.data.objects if o not in before]
    for o in new:
        if o.parent is None:
            o.location.x += x
        if o.type != "MESH":
            continue
        if o.name.startswith(("Cornea", "Lid_Shell")):
            o.hide_render = True
        elif o.name.startswith(f"Player{label}_Mesh"):
            o.data.materials[0] = textured(sex + "body", f"{override or root + '/' + label}/{sex}_albedo.png")
            o.data.materials[1] = textured(sex + "head", f"{root}/{label}/{sex}_head_albedo.png")
        elif o.name.startswith("Eyeball"):
            o.data.materials.clear()
            o.data.materials.append(textured(sex + "eye", f"{root}/{label}/{sex}_eye.png"))

scene = bpy.context.scene
scene.render.engine = "BLENDER_WORKBENCH"
scene.view_settings.view_transform = "Standard"
shading = scene.display.shading
shading.light, shading.color_type = "STUDIO", "TEXTURE"
scene.world = bpy.data.worlds.new("w")
scene.world.color = (0.18, 0.19, 0.2)
camera = bpy.data.objects.new("c", bpy.data.cameras.new("c"))
scene.collection.objects.link(camera)
scene.camera = camera
camera.data.type = "ORTHO"


def shot(name, centre, size, width, height):
    scene.render.resolution_x, scene.render.resolution_y = width, height
    camera.data.ortho_scale = size
    camera.location = Vector(centre) + Vector((0, -4, 0))
    camera.rotation_euler = (math.radians(90), 0, 0)
    scene.render.filepath = f"{prefix}_{name}.png"
    bpy.ops.render.render(write_still=True)


bpy.context.view_layer.update()
heads = [(o.matrix_world @ o.data.bones["mixamorig:Head"].head_local) for o in bpy.data.objects if o.type == "ARMATURE"]
top = max(h.z for h in heads)
spread = max(h.x for h in heads) - min(h.x for h in heads)
shot("full", (0, 0, top * 0.55), spread * 2.2, 1100, 1100)
shot("neck", (0, 0, top), spread * 1.4, 1600, 600)
for head, label in zip(sorted(heads, key=lambda h: h.x), ("elias", "alma")):
    shot(label + "_throat", (head.x, 0, head.z - 0.02), spread * 0.28, 800, 800)

arms = sorted((o for o in bpy.data.objects if o.type == "ARMATURE"), key=lambda o: (o.matrix_world @ o.data.bones["mixamorig:Head"].head_local).x)
for arm, label in zip(arms, ("elias", "alma")):
    for side in ("Left", "Right"):
        wrist = arm.matrix_world @ arm.data.bones[f"mixamorig:{side}Hand"].head_local
        hidden = [o for o in bpy.data.objects if o.type == "MESH" and o.parent != arm and not o.hide_render]
        for o in hidden:
            o.hide_render = True
        scene.render.resolution_x, scene.render.resolution_y = 800, 600
        camera.data.ortho_scale = 0.5
        camera.location = wrist + Vector((0, 0, 1))
        camera.rotation_euler = (0, 0, 0)
        scene.render.filepath = f"{prefix}_{label}_{side.lower()}_hand.png"
        bpy.ops.render.render(write_still=True)
        for o in hidden:
            o.hide_render = False
