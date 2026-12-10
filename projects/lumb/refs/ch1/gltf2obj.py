"""Convert a static Sketchfab glTF to an OBJ in metres for Resources/Ch1/Dressing.

usage: python -I gltf2obj.py <gltf dir> <out dir> <kind> <height|length|width> <metres>

Unity has no glTF importer in this project, so the mesh goes in as OBJ: Y up, base centre at
the origin, one group per material named <kind>_bark, <kind>_leafN or <kind>. Textures are copied
to <out dir>/Textures as <group>_albedo and <group>_normal, which is how the game finds them.
"""
import json
import os
import shutil
import struct
import sys

FORMATS = {5120: "b", 5121: "B", 5122: "h", 5123: "H", 5125: "I", 5126: "f"}
WIDTHS = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4}
BASE_BAND = 0.03
SINK = {"width": 0.35}


def matmul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def local(node):
    if "matrix" in node:
        m = node["matrix"]
        return [[m[c * 4 + r] for c in range(4)] for r in range(4)]
    t = node.get("translation", [0, 0, 0])
    x, y, z, w = node.get("rotation", [0, 0, 0, 1])
    s = node.get("scale", [1, 1, 1])
    r = [[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
         [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
         [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]]
    return [[r[i][0] * s[0], r[i][1] * s[1], r[i][2] * s[2], t[i]] for i in range(3)] + [[0, 0, 0, 1]]


def read(gltf, blob, index):
    acc = gltf["accessors"][index]
    view = gltf["bufferViews"][acc["bufferView"]]
    width = WIDTHS[acc["type"]]
    fmt = "<" + FORMATS[acc["componentType"]] * width
    size = struct.calcsize(fmt)
    stride = view.get("byteStride") or size
    start = view.get("byteOffset", 0) + acc.get("byteOffset", 0)
    return [struct.unpack_from(fmt, blob, start + i * stride) for i in range(acc["count"])]


def point(m, p):
    return [m[i][0] * p[0] + m[i][1] * p[1] + m[i][2] * p[2] + m[i][3] for i in range(3)]


def direction(m, n):
    v = [m[i][0] * n[0] + m[i][1] * n[1] + m[i][2] * n[2] for i in range(3)]
    length = sum(c * c for c in v) ** 0.5 or 1.0
    return [c / length for c in v]


def collect(gltf, blob):
    parts = {}

    def walk(index, parent):
        node = gltf["nodes"][index]
        world = matmul(parent, local(node))
        if "mesh" in node:
            for prim in gltf["meshes"][node["mesh"]]["primitives"]:
                attrs = prim["attributes"]
                part = parts.setdefault(prim["material"], {"v": [], "n": [], "t": [], "f": []})
                base = len(part["v"])
                part["v"] += [point(world, p) for p in read(gltf, blob, attrs["POSITION"])]
                part["n"] += [direction(world, n) for n in read(gltf, blob, attrs["NORMAL"])]
                part["t"] += [(u, 1 - v) for u, v in read(gltf, blob, attrs["TEXCOORD_0"])]
                flat = [i[0] + base for i in read(gltf, blob, prim["indices"])]
                part["f"] += [flat[i:i + 3] for i in range(0, len(flat), 3)]
        for child in node.get("children", []):
            walk(child, world)

    identity = [[float(i == j) for j in range(4)] for i in range(4)]
    for root in gltf["scenes"][gltf.get("scene", 0)]["nodes"]:
        walk(root, identity)
    return parts


def names(gltf, parts, kind):
    leaves = [m for m in parts if gltf["materials"][m].get("alphaMode") in ("BLEND", "MASK")]
    out = {}
    for m in parts:
        if len(parts) == 1:
            out[m] = kind
        elif m in leaves:
            out[m] = kind + "_leaf" + (str(leaves.index(m) + 1) if len(leaves) > 1 else "")
        else:
            out[m] = kind + "_bark"
    return out


def settle(parts, solid, fit, metres):
    every = [v for part in parts.values() for v in part["v"]]
    lo = [min(v[i] for v in every) for i in range(3)]
    hi = [max(v[i] for v in every) for i in range(3)]
    turn = fit == "length" and hi[2] - lo[2] > hi[0] - lo[0]
    if fit == "height":
        floor = min(v[1] for v in solid)
        foot = [v for v in solid if v[1] - floor <= (hi[1] - floor) * BASE_BAND]
        centre = [sum(v[0] for v in foot) / len(foot), floor, sum(v[2] for v in foot) / len(foot)]
        scale = metres / (hi[1] - floor)
    else:
        centre = [(lo[0] + hi[0]) / 2, lo[1] + (hi[1] - lo[1]) * SINK.get(fit, 0.0), (lo[2] + hi[2]) / 2]
        scale = metres / max(hi[0] - lo[0], hi[2] - lo[2])
    for part in parts.values():
        moved = [[(v[i] - centre[i]) * scale for i in range(3)] for v in part["v"]]
        part["v"] = [[-v[2], v[1], v[0]] for v in moved] if turn else moved
        if turn:
            part["n"] = [[-n[2], n[1], n[0]] for n in part["n"]]


def write(path, parts, named):
    with open(path, "w", newline="\n") as out:
        base = 1
        for material, part in parts.items():
            out.write("g %s\nusemtl %s\n" % (named[material], named[material]))
            out.writelines("v %.4f %.4f %.4f\n" % tuple(v) for v in part["v"])
            out.writelines("vt %.4f %.4f\n" % t for t in part["t"])
            out.writelines("vn %.3f %.3f %.3f\n" % tuple(n) for n in part["n"])
            out.writelines("f " + " ".join("%d/%d/%d" % ((i + base,) * 3) for i in face) + "\n" for face in part["f"])
            base += len(part["v"])


def textures(gltf, source, target, named):
    os.makedirs(target, exist_ok=True)
    for material, name in named.items():
        spec = gltf["materials"][material]
        slots = {"albedo": spec.get("pbrMetallicRoughness", {}).get("baseColorTexture"), "normal": spec.get("normalTexture")}
        for suffix, slot in slots.items():
            if slot is None:
                continue
            uri = gltf["images"][gltf["textures"][slot["index"]]["source"]]["uri"]
            ext = ".jpg" if uri.lower().endswith((".jpg", ".jpeg")) else ".png"
            shutil.copyfile(os.path.join(source, uri), os.path.join(target, "%s_%s%s" % (name, suffix, ext)))


def main(source, target, kind, fit, metres):
    with open(os.path.join(source, "scene.gltf")) as handle:
        gltf = json.load(handle)
    with open(os.path.join(source, gltf["buffers"][0]["uri"]), "rb") as handle:
        blob = handle.read()
    parts = collect(gltf, blob)
    named = names(gltf, parts, kind)
    solid = [v for m, part in parts.items() if "leaf" not in named[m] for v in part["v"]]
    settle(parts, solid, fit, float(metres))
    write(os.path.join(target, kind + ".obj"), parts, named)
    textures(gltf, source, os.path.join(target, "Textures"), named)
    print(kind, {named[m]: len(p["f"]) for m, p in parts.items()})


if __name__ == "__main__":
    main(*sys.argv[1:6])
