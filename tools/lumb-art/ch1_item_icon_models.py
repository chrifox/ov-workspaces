import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bpy
import bmesh
import common

IRON = (0.22, 0.22, 0.24, 1.0)
DARK_IRON = (0.14, 0.14, 0.15, 1.0)
BONE = (0.78, 0.72, 0.58, 1.0)
CORD = (0.48, 0.38, 0.26, 1.0)
ROPE = (0.56, 0.48, 0.34, 1.0)
TIN = (0.58, 0.58, 0.55, 1.0)
CHITIN = (0.12, 0.10, 0.09, 1.0)
SILK = (0.82, 0.82, 0.78, 1.0)
PAPER = (0.70, 0.62, 0.46, 1.0)
INK = (0.18, 0.13, 0.09, 1.0)
WAX = (0.45, 0.10, 0.08, 1.0)

LORE = [
    "road_lore_1", "road_lore_2", "road_lore_3", "road_lore_4", "road_lore_5", "road_lore_6", "road_lore_7",
    "road_lore_8", "road_lore_9", "road_lore_10", "road_lore_11", "term_lore_shade", "term_lore_draw", "term_lore_cairn",
    "find_find-erratic", "find_find-ansel", "find_find-ford", "find_find-far-bank", "find_find-ruin", "find_find-well",
    "find_find-waymark-4", "find_find-cliff-foot", "find_find-knoll-deer", "find_find-fall-cave", "find_find-spade-grave",
]


def material(name, colour, metallic=0.0, rough=0.7):
    mat = bpy.data.materials.get(name)
    if mat:
        return mat
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = colour
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = rough
    return mat


def finish(obj, mat, smooth=True):
    obj.data.materials.append(mat)
    if smooth:
        for poly in obj.data.polygons:
            poly.use_smooth = True
    return obj


def jitter(obj, amount, seed):
    rng = random.Random(seed)
    for v in obj.data.vertices:
        v.co.x += rng.uniform(-amount, amount)
        v.co.y += rng.uniform(-amount, amount)
        v.co.z += rng.uniform(-amount, amount)


def torus(major, minor, loc=(0, 0, 0), rot=(0, 0, 0), segs=48, ring=12):
    bpy.ops.mesh.primitive_torus_add(major_radius=major, minor_radius=minor, major_segments=segs, minor_segments=ring, location=loc, rotation=rot)
    return bpy.context.active_object


def sphere(r, loc=(0, 0, 0), scale=(1, 1, 1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=24, ring_count=12)
    obj = bpy.context.active_object
    obj.scale = scale
    return obj


def cylinder(r, depth, loc=(0, 0, 0), rot=(0, 0, 0), verts=32):
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=depth, location=loc, rotation=rot, vertices=verts)
    return bpy.context.active_object


def cord_path(points, radius, mat, name):
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions = "3D"
    curve.bevel_depth = radius
    curve.bevel_resolution = 3
    spline = curve.splines.new("NURBS")
    spline.points.add(len(points) - 1)
    for i, p in enumerate(points):
        spline.points[i].co = (p[0], p[1], p[2], 1)
    spline.use_endpoint_u = True
    spline.order_u = 4
    obj = bpy.data.objects.new(name, curve)
    bpy.context.scene.collection.objects.link(obj)
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.convert(target="MESH")
    obj = bpy.context.active_object
    return finish(obj, mat)


def helm():
    iron = material("Iron", IRON, 0.8, 0.45)
    bowl = sphere(0.14, (0, 0, 0.05), (1, 1, 0.85))
    bm = bmesh.new()
    bm.from_mesh(bowl.data)
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < -0.01], context="VERTS")
    bm.to_mesh(bowl.data)
    bm.free()
    jitter(bowl, 0.004, 3)
    bowl.data.vertices[len(bowl.data.vertices) // 3].co.z -= 0.02
    finish(bowl, iron)
    finish(torus(0.2, 0.012, (0, 0, 0.05), segs=48), material("DarkIron", DARK_IRON, 0.8, 0.5))
    brim = cylinder(0.2, 0.008, (0, 0, 0.05))
    finish(brim, iron)
    finish(torus(0.14, 0.008, (0, 0, 0.06)), material("DarkIron", DARK_IRON, 0.8, 0.5))


def amulet():
    cord = material("Cord", CORD)
    pts = [(math.sin(t) * 0.2, 0, 0.1 + math.cos(t) * 0.25) for t in [i * math.pi * 2 / 15 - math.pi for i in range(15)]]
    pts = [p for p in pts if p[2] > -0.05] + [(0.0, 0, -0.06)]
    cord_path([(-0.12, 0, -0.05), (-0.2, 0, 0.15), (0, 0, 0.36), (0.2, 0, 0.15), (0.12, 0, -0.05), (0, 0, -0.08)], 0.006, cord, "Cord")
    tooth = cylinder(0.035, 0.16, (0, 0, -0.18), verts=16)
    bm = bmesh.new()
    bm.from_mesh(tooth.data)
    for v in bm.verts:
        t = (0.08 - v.co.z) / 0.16
        v.co.x *= max(0.05, 1 - t * 0.9)
        v.co.y *= max(0.05, 1 - t * 0.9) * 0.7
        v.co.x += t * t * 0.04
    bm.to_mesh(tooth.data)
    bm.free()
    finish(tooth, material("Bone", BONE, 0.0, 0.6))
    finish(torus(0.02, 0.005, (0, 0, -0.09), (math.pi / 2, 0, 0)), cord)


def ring():
    band = torus(0.1, 0.022, rot=(math.radians(70), 0, 0), ring=16)
    jitter(band, 0.002, 7)
    finish(band, material("Iron", IRON, 0.85, 0.4))


def prayer_cord():
    cord = material("Cord", CORD)
    pts = []
    for i in range(14):
        t = i / 13 * math.pi * 1.6
        pts.append((math.cos(t) * 0.22 * (1 - i / 30), math.sin(t) * 0.22, 0.02 * math.sin(i)))
    cord_path(pts, 0.008, cord, "PrayerCord")
    for i in range(1, 13, 2):
        t = i / 13 * math.pi * 1.6
        finish(sphere(0.02, (math.cos(t) * 0.22 * (1 - i / 30), math.sin(t) * 0.22, 0.02 * math.sin(i)), (1.2, 1, 1)), cord)
    finish(cord_path([(0.22, 0, 0), (0.28, -0.05, 0), (0.3, -0.14, 0)], 0.005, cord, "Tail"), cord)


def climbers_knot():
    rope = material("Rope", ROPE, 0.0, 0.9)
    pts = []
    for i in range(60):
        t = i / 59 * 4 * math.pi
        r = 0.1 + 0.04 * math.cos(1.5 * t)
        pts.append((r * math.cos(t), r * math.sin(t), 0.05 * math.sin(1.5 * t)))
    cord_path([(-0.35, -0.1, 0)] + pts + [(0.35, 0.12, 0)], 0.018, rope, "Knot")


def loot_spider():
    chitin = material("Chitin", CHITIN, 0.1, 0.35)
    for i, side in enumerate((-1, 1)):
        fang = cylinder(0.03, 0.22, (side * 0.05, 0, 0), verts=12)
        bm = bmesh.new()
        bm.from_mesh(fang.data)
        for v in bm.verts:
            t = (0.11 - v.co.z) / 0.22
            s = max(0.04, 1 - t)
            v.co.x = v.co.x * s + side * -t * t * 0.06
            v.co.y *= s
        bm.to_mesh(fang.data)
        bm.free()
        fang.rotation_euler = (0, side * 0.2, 0)
        finish(fang, chitin)
    gland = sphere(0.06, (0, 0, 0.13), (1.4, 1, 0.8))
    finish(gland, material("Gland", (0.3, 0.32, 0.18, 1.0), 0.0, 0.3))


def collectible_spider():
    finish(torus(0.09, 0.012, rot=(math.radians(70), 0, 0)), material("Iron", IRON, 0.85, 0.4))
    silk = material("Silk", SILK, 0.0, 0.8)
    rng = random.Random(11)
    for i in range(9):
        a = i / 9 * math.pi * 2
        r = 0.1 + rng.uniform(-0.01, 0.02)
        finish(torus(0.025 + rng.uniform(0, 0.01), 0.004, (r * math.cos(a), 0, r * math.sin(a)), (0, a, rng.uniform(0, 1))), silk)
    finish(sphere(0.035, (0.1, 0.02, 0.06), (1, 1, 1.3)), material("Chitin", CHITIN, 0.1, 0.35))


def pilgrim_token():
    tin = material("Tin", TIN, 0.75, 0.55)
    disc = cylinder(0.12, 0.012, rot=(math.radians(70), 0, 0))
    jitter(disc, 0.002, 5)
    finish(disc, tin, smooth=False)
    finish(torus(0.105, 0.006, rot=(math.radians(70), 0, 0)), material("DarkTin", (0.4, 0.4, 0.38, 1.0), 0.75, 0.6))
    finish(torus(0.022, 0.006, (0, -0.012 * math.cos(math.radians(70)), 0.13)), tin)
    bar = cylinder(0.006, 0.14, (0, -0.012, 0), (math.radians(70), 0, 0), verts=8)
    finish(bar, material("DarkTin", (0.4, 0.4, 0.38, 1.0), 0.75, 0.6))
    bar2 = cylinder(0.006, 0.09, (0, -0.012, 0.02), (math.radians(70), math.pi / 2, 0), verts=8)
    finish(bar2, material("DarkTin", (0.4, 0.4, 0.38, 1.0), 0.75, 0.6))


def lore_page(seed):
    rng = random.Random(seed)
    paper = material("Paper", PAPER, 0.0, 0.9)
    w, h = rng.uniform(0.18, 0.24), rng.uniform(0.26, 0.32)
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=16, y_subdivisions=20, size=1)
    page = bpy.context.active_object
    curl = rng.uniform(0.04, 0.12)
    fold = rng.choice([0.0, 0.0, 1.0])
    tear = rng.uniform(0.0, 0.03)
    for v in page.data.vertices:
        x, y = v.co.x * w, v.co.y * h
        z = curl * (v.co.y + 0.5) ** 3 + fold * 0.02 * abs(v.co.x * 2)
        if v.co.x > 0.45:
            x -= rng.uniform(0, tear)
        v.co = (x, y, z + rng.uniform(-0.002, 0.002))
    page.rotation_euler = (math.radians(rng.uniform(50, 65)), 0, math.radians(rng.uniform(-14, 14)))
    solid = page.modifiers.new("Thick", "SOLIDIFY")
    solid.thickness = 0.003
    finish(page, paper)
    ink = material("Ink", INK, 0.0, 0.6)
    lines = rng.randint(5, 9)
    for i in range(lines):
        length = w * rng.uniform(0.5, 0.8)
        y = h * (0.35 - i * 0.7 / lines)
        bpy.ops.mesh.primitive_cube_add(size=1)
        line = bpy.context.active_object
        line.scale = (length, 0.004, 0.0015)
        line.location = (-w * 0.05 + rng.uniform(-0.01, 0.01), y, 0)
        line.parent = page
        line.location.z = curl * ((y / h) + 0.5) ** 3 + 0.003
        finish(line, ink, smooth=False)
    if rng.random() < 0.5:
        seal = cylinder(0.022, 0.006, (w * 0.3, -h * 0.38, 0.006), verts=20)
        seal.parent = page
        finish(seal, material("Wax", WAX, 0.0, 0.4))


BUILDERS = {
    "gear_helm": helm, "gear_amulet": amulet, "gear_ring": ring, "frayed_prayer_cord": prayer_cord,
    "climbers_knot": climbers_knot, "loot_spider": loot_spider, "collectible_spider": collectible_spider,
    "pilgrim-token": pilgrim_token,
}


def main():
    out = common.out_dir()
    only = sys.argv[sys.argv.index("--") + 2:] if len(sys.argv) > sys.argv.index("--") + 2 else []
    jobs = dict(BUILDERS)
    for i, lore in enumerate(LORE):
        jobs[lore] = (lambda s: lambda: lore_page(s))(1000 + i)
    for name, build in jobs.items():
        if only and name not in only:
            continue
        common.clear_scene()
        build()
        common.export_gltf(out, name)


main()
