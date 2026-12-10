"""Cut the Sketchfab alder (133k triangles) down for the Ch1 dressing builder.

usage: blender -b --python alder_decimate.py -- <alder.glb> <reference alder fbx> <out fbx> <out leaf png>

Drops the ground disc, puts trunk and branches on one bark slot, decimates them, thins the leaf
clusters and grows the survivors so the crown keeps its volume, then matches the reference height.
"""
import random
import sys

import bmesh
import bpy
from mathutils import Vector

BARK_TRIANGLES = 3500
LEAF_KEEP = 0.14
LEAF_GROW = 2.2
GROUND = "Mossy_Forest"
LEAVES = "T_Leaves"


def meshes():
    return [o for o in bpy.context.scene.objects if o.type == "MESH"]


def height(objects):
    tops = [(o.matrix_world @ Vector(c)).z for o in objects for c in o.bound_box]
    return max(tops) - min(tops), min(tops)


def select(objects):
    bpy.ops.object.select_all(action="DESELECT")
    for o in objects:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objects[0]


def thin(obj):
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    rng = random.Random(7)
    seen = set()
    doomed = []
    for start in bm.verts:
        if start.index in seen:
            continue
        island, stack = [], [start]
        seen.add(start.index)
        while stack:
            v = stack.pop()
            island.append(v)
            for e in v.link_edges:
                other = e.other_vert(v)
                if other.index not in seen:
                    seen.add(other.index)
                    stack.append(other)
        if rng.random() > LEAF_KEEP:
            doomed += island
            continue
        centre = sum((v.co for v in island), Vector()) / len(island)
        for v in island:
            v.co = centre + (v.co - centre) * LEAF_GROW
    bmesh.ops.delete(bm, geom=doomed, context="VERTS")
    bm.to_mesh(obj.data)
    bm.free()


def main(source, reference, out_fbx, out_leaf):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=reference)
    target, _ = height(meshes())
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=source)
    for o in meshes():
        if o.data.materials[0].name.startswith(GROUND):
            bpy.data.objects.remove(o)
    select(meshes())
    bpy.ops.object.parent_clear(type="CLEAR_KEEP_TRANSFORM")
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    leaves = [o for o in meshes() if o.data.materials[0].name.startswith(LEAVES)]
    bark = [o for o in meshes() if o not in leaves]
    leaf_material = leaves[0].data.materials[0]
    bark_material = bpy.data.materials.new("bark")
    for o in bark:
        o.data.materials.clear()
        o.data.materials.append(bark_material)
    select(bark)
    bpy.ops.object.join()
    trunk = bpy.context.view_layer.objects.active
    modifier = trunk.modifiers.new("Decimate", "DECIMATE")
    modifier.ratio = min(1.0, BARK_TRIANGLES / max(1, sum(len(p.vertices) - 2 for p in trunk.data.polygons)))
    bpy.ops.object.modifier_apply(modifier=modifier.name)
    select(leaves)
    if len(leaves) > 1:
        bpy.ops.object.join()
    crown = bpy.context.view_layer.objects.active
    thin(crown)
    leaf_material.name = "leaf"
    select([trunk, crown])
    bpy.context.view_layer.objects.active = trunk
    bpy.ops.object.join()
    tree = bpy.context.view_layer.objects.active
    tree.name = tree.data.name = "Ch1_Alder_C"
    tall, floor = height([tree])
    foot = [v.co for v in tree.data.vertices if v.co.z - floor < tall * 0.02]
    centre = sum(foot, Vector()) / len(foot)
    scale = target / tall
    for v in tree.data.vertices:
        v.co = Vector(((v.co.x - centre.x) * scale, (v.co.y - centre.y) * scale, (v.co.z - floor) * scale))
    for node in leaf_material.node_tree.nodes:
        if node.type == "TEX_IMAGE" and any(link.to_socket.name == "Base Color" for link in node.outputs[0].links):
            node.image.filepath_raw = out_leaf
            node.image.file_format = "PNG"
            node.image.save()
    select([tree])
    bpy.ops.export_scene.fbx(filepath=out_fbx, use_selection=True, object_types={"MESH"}, apply_scale_options="FBX_SCALE_UNITS",
                             axis_forward="-Z", axis_up="Y", bake_space_transform=True, path_mode="STRIP")
    print("ALDER", "slots", [m.name for m in tree.data.materials], "triangles", sum(len(p.vertices) - 2 for p in tree.data.polygons),
          "height", round(target, 2))


if __name__ == "__main__":
    main(*sys.argv[sys.argv.index("--") + 1:])
