import json
import sys

import bpy


def linked_image(node, socket):
    link = node.inputs[socket].links
    if not link:
        return None
    src = link[0].from_node
    if src.type == "NORMAL_MAP":
        return linked_image(src, "Color")
    if src.type == "TEX_IMAGE" and src.image:
        return bpy.path.abspath(src.image.filepath)
    return None


def main():
    src, out = sys.argv[sys.argv.index("--") + 1:][:2]
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=src)
    result = {}
    for m in bpy.data.materials:
        if not m.use_nodes:
            continue
        bsdf = next((n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
        if bsdf is None:
            continue
        result[m.name] = {"base": linked_image(bsdf, "Base Color"), "normal": linked_image(bsdf, "Normal")}
    json.dump(result, open(out, "w"), indent=1)
    print("MAT", json.dumps(result))


main()
