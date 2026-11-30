"""Reusable cave kit: detailed hero pieces built once, then instanced (shared mesh data) wherever a generator needs them.

Pieces are in Unity space with the origin at the contact point: stalactites hang down (-y), everything else grows up (+y)."""
import math
import os
import random

import bpy
from mathutils import Vector
from ucommon import Mesh, fbm, ridged, to_blender


def _ring(mesh, cx, cy, cz, radius, sides, seed_a, seed_b, flute):
    ring = []
    for s in range(sides):
        a = 2 * math.pi * s / sides
        w = 1 + 0.18 * fbm(cx + math.cos(a) * 1.5 + seed_a, cy * 0.8, cz + math.sin(a) * 1.5 + seed_b) + flute * math.cos(a * 5)
        ring.append(mesh.add((cx + math.cos(a) * radius * w, cy, cz + math.sin(a) * radius * w)))
    return ring


def stalactite(variant, sides=18, rings=18):
    """Length 1, base radius 0.12: scale x/z for thickness and y for length."""
    rng = random.Random(100 + variant)
    mesh = Mesh()
    lean = rng.uniform(-0.12, 0.12)
    taper = rng.uniform(0.6, 1.0)
    bulge = rng.uniform(0.0, 0.25)
    flute = rng.uniform(0.01, 0.05)
    rs = []
    for k in range(rings):
        t = k / (rings - 1)
        r = 0.12 * (1 - t ** 0.85) ** taper * (1 + bulge * math.sin(t * math.pi * 3)) + 0.012 * (1 - t)
        rs.append(_ring(mesh, lean * t * t, -t, lean * 0.5 * t * t, max(r, 0.004), sides, variant * 3.1, variant * 1.7, flute))
    mesh.rings(rs)
    tip = mesh.add((lean, -1.02, lean * 0.5))
    for s in range(sides):
        mesh.tri(rs[-1][s], rs[-1][(s + 1) % sides], tip)
    return mesh


def stalagmite(variant, sides=14, rings=14):
    """Height 1, base radius 0.3, tiered with a flared foot."""
    rng = random.Random(200 + variant)
    mesh = Mesh()
    tiers = rng.randint(2, 4)
    rs = []
    for k in range(rings):
        t = k / (rings - 1)
        r = 0.3 * (1 - t ** 0.8) ** 1.4 + 0.12 * math.exp(-t * 9) + 0.025 * math.sin(t * math.pi * tiers * 2) * (1 - t)
        rs.append(_ring(mesh, 0, t, 0, max(r, 0.004), sides, variant * 2.3, variant * 0.9, 0.06))
    mesh.rings(rs)
    tip = mesh.add((0, 1.02, 0))
    for s in range(sides):
        mesh.tri(rs[-1][s], rs[-1][(s + 1) % sides], tip)
    return mesh


def rock(variant, lat=14, lon=20):
    """Unit boulder: noisy sphere cut by random planes so it has angular facets, flat underside at y=0."""
    rng = random.Random(300 + variant)
    planes = []
    for _ in range(rng.randint(3, 5)):
        v = Vector((rng.uniform(-1, 1), rng.uniform(-0.3, 1), rng.uniform(-1, 1))).normalized()
        planes.append((v, rng.uniform(0.75, 0.95)))
    squash = rng.uniform(0.6, 1.0)
    mesh = Mesh()
    rings = []
    for i in range(1, lat):
        phi = math.pi * i / lat
        ring = []
        for j in range(lon):
            a = 2 * math.pi * j / lon
            d = Vector((math.sin(phi) * math.cos(a), math.cos(phi), math.sin(phi) * math.sin(a)))
            r = 1 + 0.22 * fbm(d.x * 2 + variant * 5, d.y * 2, d.z * 2) + 0.12 * ridged(d.x * 4, d.y * 4 + variant, d.z * 4)
            p = d * r
            for n, dist in planes:
                over = p.dot(n) - dist
                if over > 0:
                    p -= n * over
            p.y = max(p.y * squash, -0.15)
            ring.append(mesh.add((p.x, p.y + 0.15, p.z)))
        rings.append(ring)
    mesh.rings(rings)
    top = mesh.add((0, 0.15 + max(1.0 * squash, 0.2), 0))
    bottom = mesh.add((0, 0.0, 0))
    for j in range(lon):
        mesh.tri(rings[0][j], rings[0][(j + 1) % lon], top)
        mesh.tri(rings[-1][(j + 1) % lon], rings[-1][j], bottom)
    return mesh


def slab(variant, nu=26, nv=26):
    """Tilt-ready rock slab, 12 x 14 m footprint: low edge at v=0 rising to a 2.4 m face at v=1, stepped strata on the thick edge."""
    rng = random.Random(400 + variant)
    mesh = Mesh()
    width, depth = 12.0, 14.0
    grid = []
    for iv in range(nv + 1):
        row = []
        v = iv / nv
        for iu in range(nu + 1):
            u = iu / nu
            x = (u - 0.5) * width * (1 + 0.1 * fbm(u * 3, v * 3, variant))
            z = (v - 0.5) * depth
            edge = min(u, 1 - u, v, 1 - v) * 6
            lip = min(1.0, edge)
            y = 0.8 + 2.2 * v ** 1.3 + 0.35 * fbm(x * 0.4, z * 0.4, 3 + variant) - 0.9 * (1 - lip) ** 2
            y = max(0.0, y)
            row.append(mesh.add((x, y, z)))
        grid.append(row)
    mesh.rings(grid, closed=False)
    skirt = []
    for ring in (grid[0], grid[-1]):
        skirt.append([mesh.add((mesh.v[i][0], -0.4, mesh.v[i][2])) for i in ring])
    mesh.rings([grid[0], skirt[0]], closed=False)
    mesh.rings([grid[-1], skirt[1]], closed=False)
    left = [row[0] for row in grid]
    right = [row[-1] for row in grid]
    for side in (left, right):
        low = [mesh.add((mesh.v[i][0], -0.4, mesh.v[i][2])) for i in side]
        mesh.rings([side, low], closed=False)
    return mesh


INBOX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "projects", "lumb", "refs", "area1", "inbox")
MAX_TRIS = 5000
DELIVERED = {"Stalactite": ("Stalactite", "top", 1.0), "Stalagmite": ("Stalagmite", "base", 1.0), "Rock": ("Boulder", "base", None)}


def load_delivered(name, file_stem, pivot, height, inbox):
    """Import a delivered FBX, apply transforms, move the origin to the contact point (top for stalactites, base otherwise),
    scale to the unit height kit.place expects, decimate above MAX_TRIS and return the shared mesh data."""
    path = os.path.join(inbox, file_stem + ".fbx")
    if not os.path.exists(path):
        print("kit: missing", path, "- procedural fallback for", name)
        return None
    before = set(bpy.data.objects)
    bpy.ops.import_scene.fbx(filepath=path)
    objs = [o for o in bpy.data.objects if o not in before and o.type == "MESH"]
    if not objs:
        return None
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    if len(objs) > 1:
        bpy.ops.object.join()
    obj = bpy.context.view_layer.objects.active
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    corners = [v.co for v in obj.data.vertices]
    zs = [c.z for c in corners]
    extent = max(zs) - min(zs)
    assert extent > 1e-4, "%s has no height after import (axis conversion?)" % name
    scale = height / extent if height else 1.0
    anchor = max(zs) if pivot == "top" else min(zs)
    for v in obj.data.vertices:
        v.co = Vector((v.co.x * scale, v.co.y * scale, (v.co.z - anchor) * scale))
    obj.data.update()
    tris = sum(len(p.vertices) - 2 for p in obj.data.polygons)
    if tris > MAX_TRIS:
        mod = obj.modifiers.new("Decimate", "DECIMATE")
        mod.ratio = MAX_TRIS / tris
        bpy.ops.object.modifier_apply(modifier=mod.name)
        print("kit: decimated", name, tris, "->", sum(len(p.vertices) - 2 for p in obj.data.polygons))
    data = obj.data
    data.name = "Kit_" + name
    bpy.data.objects.remove(obj)
    return data


class Kit:
    def __init__(self, variants=3, procedural=False, inbox=INBOX):
        self.data = {}
        for v in range(variants):
            for piece, build in (("Stalactite", stalactite), ("Stalagmite", stalagmite), ("Rock", rock)):
                key = "%s_%d" % (piece, v)
                stem, pivot, height = DELIVERED[piece]
                data = None if procedural else load_delivered(key, "Kit_%s_%d" % (stem, v), pivot, height, inbox)
                self.data[key] = data or self._data("Kit_" + key, build(v))
        self.data["Slab_0"] = self._data("Kit_Slab_0", slab(0))
        self.variants = variants
        self.count = 0

    @staticmethod
    def _data(name, mesh):
        holder = mesh.to_object(name)
        data = holder.data
        bpy.data.objects.remove(holder)
        return data

    def place(self, piece, variant, pos_unity, yaw=0.0, scale=(1, 1, 1), tilt=0.0):
        """Instance of a kit piece; objects share mesh data so the FBX stores each piece once. scale is (x, y, z) in Unity axes; tilt in radians about Unity x."""
        data = self.data["%s_%d" % (piece, variant % self.variants if piece != "Slab" else 0)]
        self.count += 1
        obj = bpy.data.objects.new("Kit_%s_%d_%04d" % (piece, variant, self.count), data)
        obj.location = to_blender(pos_unity)
        obj.rotation_euler = (tilt, 0.0, -yaw)
        obj.scale = (scale[0], scale[2], scale[1])
        bpy.context.scene.collection.objects.link(obj)
        return obj
