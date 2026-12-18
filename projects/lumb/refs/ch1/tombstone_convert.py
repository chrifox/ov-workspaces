"""Convert the Sketchfab "CC0 - Tombstone" glTF (plaggy, CC BY 4.0) to a Unity prop FBX.

usage: blender -b --factory-startup --python-exit-code 1 --python tombstone_convert.py -- <scene.gltf> <albedo image> <out fbx> <out preview png>

Flattens the node chain, puts the origin at the base centre on the floor, scales the stone to HEIGHT metres,
keeps one UV set and one untextured material slot, then exports the mesh only.
"""
import sys

import bpy
from mathutils import Vector

NAME = "Ch1_Tombstone"
HEIGHT = 1.0
TILE = 512


def bounds(obj):
    points = [v.co for v in obj.data.vertices]
    return Vector(map(min, *points)), Vector(map(max, *points))


def flatten():
    meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    bpy.ops.object.select_all(action="DESELECT")
    for o in meshes:
        o.select_set(True)
    bpy.context.view_layer.objects.active = meshes[0]
    if len(meshes) > 1:
        bpy.ops.object.join()
    obj = bpy.context.view_layer.objects.active
    bpy.ops.object.parent_clear(type="CLEAR_KEEP_TRANSFORM")
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    for other in [o for o in bpy.context.scene.objects if o != obj]:
        bpy.data.objects.remove(other)
    return obj


def fit(obj):
    low, high = bounds(obj)
    raw = high - low
    scale = HEIGHT / raw.z
    centre = Vector(((low.x + high.x) / 2, (low.y + high.y) / 2, low.z))
    for v in obj.data.vertices:
        v.co = (v.co - centre) * scale
    obj.data.update()
    return raw, scale


def simplify(obj, albedo):
    while len(obj.data.uv_layers) > 1:
        obj.data.uv_layers.remove(obj.data.uv_layers[-1])
    material = bpy.data.materials.new(NAME)
    material.use_nodes = True
    nodes = material.node_tree.nodes
    image = nodes.new("ShaderNodeTexImage")
    image.image = bpy.data.images.load(albedo)
    material.node_tree.links.new(image.outputs[0], nodes["Principled BSDF"].inputs["Base Color"])
    nodes.active = image
    obj.data.materials.clear()
    obj.data.materials.append(material)
    obj.name = obj.data.name = NAME


def export(obj, path):
    bpy.ops.object.select_all(action="DESELECT")
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj
    bpy.ops.export_scene.fbx(filepath=path, use_selection=True, object_types={"MESH"}, apply_scale_options="FBX_SCALE_UNITS",
                             axis_forward="-Z", axis_up="Y", bake_space_transform=True, add_leaf_bones=False, bake_anim=False,
                             path_mode="STRIP", embed_textures=False)


def render(obj, path):
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_WORKBENCH"
    scene.display.shading.light = "STUDIO"
    scene.display.shading.color_type = "TEXTURE"
    scene.render.resolution_x = scene.render.resolution_y = TILE
    camera = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    scene.collection.objects.link(camera)
    scene.camera = camera
    centre = Vector((0.0, 0.0, HEIGHT / 2))
    camera.location = centre + Vector((1.2, -2.2, 0.6))
    camera.rotation_euler = (centre - camera.location).to_track_quat("-Z", "Y").to_euler()
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)


def main(source, albedo, out_fbx, out_preview):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=source)
    obj = flatten()
    raw, scale = fit(obj)
    simplify(obj, albedo)
    export(obj, out_fbx)
    low, high = bounds(obj)
    obj.data.calc_loop_triangles()
    print("TOMBSTONE raw_size", [round(x, 4) for x in raw], "scale", round(scale, 4), "min", [round(x, 4) for x in low],
          "max", [round(x, 4) for x in high], "triangles", len(obj.data.loop_triangles), "vertices", len(obj.data.vertices),
          "object_scale", list(obj.scale), "object_rotation", list(obj.rotation_euler), "uv_layers", len(obj.data.uv_layers))
    render(obj, out_preview)


if __name__ == "__main__":
    main(*sys.argv[sys.argv.index("--") + 1:])
