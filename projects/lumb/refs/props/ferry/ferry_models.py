"""Build the ferry hut and mooring post. Run: blender -b -P ferry_models.py -- <texture folder> <output folder> <hut|rope>

Blender -Y is the front of the hut and becomes Unity +Z; Blender +X becomes Unity -X.
"""
import math
import random
import sys
from pathlib import Path

import bmesh
import bpy
from mathutils import Matrix, Vector

ARGS = sys.argv[sys.argv.index("--") + 1:]
TEXTURES, OUT = (Path(p).resolve() for p in ARGS[:2])
OUT.mkdir(parents=True, exist_ok=True)
SHEET = 4.0
EDGE = 0.004
PLANKS, THATCH, STONE, BEAM = (0.5, 1.0), (0.25, 0.5), (0.125, 0.25), (0.0, 0.125)

HALF_X, HALF_Y = 4.0, 3.0
BASE, EAVES, RIDGE = 0.45, 2.55, 4.45
FLOOR = 0.3
WALL = 0.12
DOOR = (-0.7, 0.7, 2.25)
WINDOW = (2.0, 2.8, 1.3, 2.0)
PITCH = math.atan2(RIDGE - EAVES, HALF_Y)


def band_v(band, metres):
    low, high = band
    return min(max(low + metres / SHEET, low + EDGE), high - EDGE)


class Sheet:
    def __init__(self, seed):
        self.bm = bmesh.new()
        self.uv = self.bm.loops.layers.uv.new("UVMap")
        self.rng = random.Random(seed)

    def face(self, points, uvs):
        f = self.bm.faces.new([self.bm.verts.new(p) for p in points])
        for loop, uv in zip(f.loops, uvs):
            loop[self.uv].uv = uv
        return f

    def box(self, low, high, band, grain=0, matrix=None, origin=None):
        """origin: height that maps to the bottom of the band, so neighbouring wall panels keep their boards in line."""
        low, high = Vector(low), Vector(high)
        shift = 0.0 if origin is not None else self.rng.random() * SHEET
        room = (band[1] - band[0]) * SHEET
        for axis in range(3):
            a, b = (axis + 1) % 3, (axis + 2) % 3
            u, v = (b, a) if grain == b else (a, b)
            if grain not in (a, b) and high[b] - low[b] > high[a] - low[a]:
                u, v = b, a
            start = low[v] - (origin if origin is not None and v == 2 else low[v])
            slack = 0.0 if origin is not None else self.rng.random() * max(room - (high[v] - low[v]), 0)
            for side in (0, 1):
                corners = [(0, 0), (1, 0), (1, 1), (0, 1)]
                if side == 0:
                    corners.reverse()
                points, uvs = [], []
                for ca, cb in corners:
                    p = Vector((0, 0, 0))
                    p[axis] = (low, high)[side][axis]
                    p[a] = (low, high)[ca][a]
                    p[b] = (low, high)[cb][b]
                    uvs.append(((p[u] + shift) / SHEET, band_v(band, start + slack + p[v] - low[v])))
                    points.append(matrix @ p if matrix else p)
                self.face(points, uvs)

    def beam(self, start, end, wide, high, roll=0.0):
        start, end = Vector(start), Vector(end)
        matrix = Matrix.Translation(start) @ (end - start).to_track_quat("X", "Z").to_matrix().to_4x4() @ Matrix.Rotation(roll, 4, "X")
        self.box((0, -wide / 2, -high / 2), ((end - start).length, wide / 2, high / 2), BEAM, 0, matrix)

    def weld(self, first):
        """Join the faces made since `first` into one smooth closed shape; boxes stay separate so touching ones keep their normals."""
        faces = list(self.bm.faces)[first:]
        bmesh.ops.remove_doubles(self.bm, verts=list({v for f in faces for v in f.verts}), dist=1e-5)
        faces = [f for f in faces if f.is_valid]
        bmesh.ops.recalc_face_normals(self.bm, faces=faces)
        for f in faces:
            f.smooth = True

    def finish(self, name, material, smooth):
        mesh = bpy.data.meshes.new(name)
        self.bm.to_mesh(mesh)
        self.bm.free()
        mesh.materials.append(material)
        mesh.set_sharp_from_angle(angle=smooth)
        obj = bpy.data.objects.new(name, mesh)
        bpy.context.scene.collection.objects.link(obj)
        return obj


def panel(s, x0, x1, z0, z1, y):
    s.box((x0, y - WALL / 2, z0), (x1, y + WALL / 2, z1), PLANKS, 0, None, BASE)


def walls(s):
    d0, d1, dtop = DOOR
    w0, w1, sill, head = WINDOW
    f = -HALF_Y
    panel(s, -HALF_X, d0, BASE, EAVES, f)
    panel(s, d0, d1, dtop, EAVES, f)
    panel(s, d1, w0, BASE, EAVES, f)
    panel(s, w0, w1, BASE, sill, f)
    panel(s, w0, w1, head, EAVES, f)
    panel(s, w1, HALF_X, BASE, EAVES, f)
    panel(s, -HALF_X, HALF_X, BASE, EAVES, HALF_Y)
    for x in (-HALF_X, HALF_X):
        s.box((x - WALL / 2, -HALF_Y, BASE), (x + WALL / 2, HALF_Y, EAVES), PLANKS, 1, None, BASE)
        gable(s, x)


def gable(s, x):
    first = len(s.bm.faces)
    tri = [(-HALF_Y, EAVES), (HALF_Y, EAVES), (0, RIDGE)]
    uv = [(y / SHEET, band_v(PLANKS, z - EAVES)) for y, z in tri]
    left = [(x - WALL / 2, y, z) for y, z in tri]
    right = [(x + WALL / 2, y, z) for y, z in tri]
    s.face(left, uv)
    s.face(right[::-1], uv[::-1])
    for i in range(3):
        j = (i + 1) % 3
        s.face([left[i], right[i], right[j], left[j]], [uv[i], uv[i], uv[j], uv[j]])
    s.weld(first)


def plinth(s):
    spans = [((-HALF_X, -HALF_Y), (DOOR[0], -HALF_Y)), ((DOOR[1], -HALF_Y), (HALF_X, -HALF_Y)), ((-HALF_X, HALF_Y), (HALF_X, HALF_Y)),
             ((-HALF_X, -HALF_Y), (-HALF_X, HALF_Y)), ((HALF_X, -HALF_Y), (HALF_X, HALF_Y))]
    course = 0.45
    for (x0, y0), (x1, y1) in spans:
        for row in range(3):
            top = BASE + 0.02 - row * course
            half = 0.19 + 0.05 * row
            along_x = y0 == y1
            low = (x0 - (half if x0 == -HALF_X else 0), y0 - half, top - course) if along_x else (x0 - half, y0 + half, top - course)
            high = (x1 + (half if x1 == HALF_X else 0), y1 + half, top) if along_x else (x1 + half, y1 - half, top)
            s.box(low, high, STONE, 0 if along_x else 1)
    s.box((-0.95, -HALF_Y - 0.95, -0.35), (0.95, -HALF_Y - 0.45, 0.1), STONE, 0)
    s.box((-0.8, -HALF_Y - 0.5, -0.2), (0.8, -HALF_Y + 0.1, FLOOR - 0.02), STONE, 0)
    s.box((-HALF_X, -HALF_Y, FLOOR - 0.12), (HALF_X, HALF_Y, FLOOR), PLANKS, 0)


def frame(s):
    for x in (-HALF_X, HALF_X):
        for y in (-HALF_Y, HALF_Y):
            s.beam((x, y, BASE), (x, y, EAVES + 0.08), 0.24, 0.24)
        s.beam((x, -HALF_Y - 0.3, EAVES), (x, HALF_Y + 0.3, EAVES), 0.2, 0.2)
        s.beam((x, 0, EAVES), (x, 0, RIDGE - 0.1), 0.2, 0.18)
        for side in (-1, 1):
            s.beam((x, side * 1.9, EAVES), (x, side * 0.1, EAVES + 1.0), 0.18, 0.14)
    for y in (-HALF_Y, HALF_Y):
        s.beam((-HALF_X - 0.35, y, EAVES), (HALF_X + 0.35, y, EAVES), 0.2, 0.2)
    s.beam((-HALF_X - 0.45, 0, RIDGE - 0.08), (HALF_X + 0.45, 0, RIDGE - 0.08), 0.2, 0.2)
    for x in (-1.4, 1.4):
        s.beam((x, -HALF_Y, EAVES), (x, HALF_Y, EAVES), 0.2, 0.2)
        s.beam((x, 0, EAVES), (x, 0, RIDGE - 0.1), 0.16, 0.16)
    for i in range(9):
        x = -HALF_X + i * HALF_X / 4
        for side in (-1, 1):
            foot = Vector((x, side * (HALF_Y + 0.4), EAVES - 0.4 * math.tan(PITCH) + 0.05))
            s.beam(foot, (x, 0, RIDGE + 0.05), 0.1, 0.12)
    f = -HALF_Y
    for x in DOOR[:2]:
        s.beam((x, f, FLOOR - 0.1), (x, f, DOOR[2] + 0.08), 0.2, 0.16)
    s.beam((DOOR[0] - 0.22, f, DOOR[2] + 0.05), (DOOR[1] + 0.22, f, DOOR[2] + 0.05), 0.22, 0.17)
    w0, w1, sill, head = WINDOW
    for x in (w0, w1):
        s.beam((x, f, sill - 0.05), (x, f, head + 0.05), 0.18, 0.1)
    s.beam((w0 - 0.14, f - 0.03, sill - 0.02), (w1 + 0.14, f - 0.03, sill - 0.02), 0.26, 0.09)
    s.beam((w0 - 0.1, f, head + 0.02), (w1 + 0.1, f, head + 0.02), 0.2, 0.1)
    middle = (w0 + w1) / 2
    s.beam((middle, f, sill), (middle, f, head), 0.05, 0.045)
    s.beam((w0, f, (sill + head) / 2), (w1, f, (sill + head) / 2), 0.05, 0.045)


def leaf(s, hinge, angle, wide, z0, z1, direction):
    turn = Matrix.Translation((hinge, -HALF_Y - 0.09, 0)) @ Matrix.Rotation(angle, 4, "Z")
    xs = sorted((0, direction * wide))
    s.box((xs[0], -0.025, z0), (xs[1], 0.025, z1), PLANKS, 2, turn)
    for z in (z0 + (z1 - z0) * 0.16, z0 + (z1 - z0) * 0.84):
        s.box((xs[0] + 0.03, -0.06, z - 0.05), (xs[1] - 0.03, -0.025, z + 0.05), BEAM, 0, turn)


def openings(s):
    w0, w1, sill, head = WINDOW
    leaf(s, DOOR[0] + 0.08, math.radians(-112), 1.24, FLOOR + 0.02, DOOR[2] - 0.03, 1)
    leaf(s, w0 - 0.06, math.radians(12), 0.42, sill - 0.02, head + 0.04, -1)
    leaf(s, w1 + 0.06, math.radians(-7), 0.42, sill - 0.02, head + 0.04, 1)


def thatch(s):
    courses, segments = 5, 30
    over_x = HALF_X + 0.42
    down = math.cos(PITCH), -math.sin(PITCH)
    up = math.sin(PITCH), math.cos(PITCH)
    slope = (HALF_Y + 0.5) / math.cos(PITCH)
    step = slope / courses
    for side in (-1, 1):
        def at(x, along, lift):
            return (x, side * (along * down[0] + lift * up[0]), RIDGE + 0.12 + along * down[1] + lift * up[1])

        s.box((-over_x + 0.05, 0, -0.02), (over_x - 0.05, slope - 0.12, 0.02), PLANKS, 0,
              Matrix.Translation((0, 0, RIDGE + 0.1)) @ Matrix.Rotation(-PITCH if side > 0 else math.pi + PITCH, 4, "X"))
        for c in range(courses):
            first = len(s.bm.faces)
            top, bottom = max(c * step - 0.12, 0), (c + 1) * step
            shift = s.rng.random()
            rows = []
            reach = over_x + 0.015 * c + (0.007 if side > 0 else 0)
            for i in range(segments + 1):
                x = -reach + 2 * reach * i / segments
                ragged = s.rng.uniform(-0.05, 0.05)
                puff = s.rng.uniform(-0.02, 0.02)
                middle = (top + bottom) / 2
                rows.append((x, [at(x, top, 0.0), at(x, top, 0.06 + puff), at(x, middle, 0.15 + puff),
                                 at(x, bottom - 0.05 + ragged, 0.19 + puff), at(x, bottom + ragged, 0.13 + puff), at(x, bottom - 0.03 + ragged, 0.0)]))
            heights = [1.0, 0.97, 0.52, 0.09, 0.03, 0.0]
            for (xa, a), (xb, b) in zip(rows, rows[1:]):
                for k in range(6):
                    n = (k + 1) % 6
                    va, vb = band_v(THATCH, heights[k]), band_v(THATCH, heights[n])
                    ua, ub = xa / SHEET + shift, xb / SHEET + shift
                    s.face([a[k], b[k], b[n], a[n]], [(ua, va), (ub, va), (ub, vb), (ua, vb)])
            for x, ring in (rows[0], rows[-1]):
                s.face(ring, [(shift + (0, 0.02, 0.03, 0.04, 0.03, 0)[k], band_v(THATCH, heights[k])) for k in range(6)])
            s.weld(first)
    ridge_cap(s, over_x + 0.05, segments)


def ridge_cap(s, over_x, segments):
    profile = [(-0.55, -0.24), (-0.52, -0.05), (-0.25, 0.2), (0, 0.3), (0.25, 0.2), (0.52, -0.05), (0.55, -0.24), (0, 0.08)]
    heights = [0.02, 0.12, 0.42, 0.7, 0.42, 0.12, 0.02, 0.5]
    first = len(s.bm.faces)
    rows = []
    for i in range(segments + 1):
        x = -over_x + 2 * over_x * i / segments
        sag = 0.05 * math.sin(math.pi * i / segments)
        rows.append((x, [(x, y * (1 + s.rng.uniform(-0.06, 0.06)), RIDGE + 0.2 + z - sag + s.rng.uniform(-0.015, 0.015)) for y, z in profile]))
    count = len(profile)
    for (xa, a), (xb, b) in zip(rows, rows[1:]):
        for k in range(count):
            n = (k + 1) % count
            va, vb = band_v(THATCH, heights[k]), band_v(THATCH, heights[n])
            s.face([a[k], b[k], b[n], a[n]], [(xa / SHEET, va), (xb / SHEET, va), (xb / SHEET, vb), (xa / SHEET, vb)])
    for x, ring in (rows[0], rows[-1]):
        s.face(ring, [(y / SHEET, band_v(THATCH, h)) for (_, y, _), h in zip(ring, heights)])
    s.weld(first)
    for i in range(7):
        x = -over_x + 0.45 + i * (2 * over_x - 0.9) / 6
        for side in (-1, 1):
            s.beam((x + side * 0.05, side * -0.2, RIDGE + 0.66), (x + side * 0.05, side * 0.72, RIDGE + 0.02), 0.06, 0.06)


def oar_and_bench(s):
    f = -HALF_Y
    foot, top = Vector((-2.9, f - 0.62, 0.0)), Vector((-2.35, f - 0.16, 2.15))
    s.beam(foot, top, 0.05, 0.05)
    along = (top - foot).normalized()
    s.beam(top - along * 0.55, top + along * 0.12, 0.17, 0.03)
    s.box((1.3, f - 0.85, 0.36), (3.1, f - 0.5, 0.43), BEAM, 0)
    for x in (1.5, 2.9):
        s.box((x - 0.05, f - 0.8, -0.4), (x + 0.05, f - 0.55, 0.36), BEAM, 2)


def material(name, texture):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    shader = next(n for n in nodes if n.type == "BSDF_PRINCIPLED")
    shader.inputs["Roughness"].default_value = 0.9
    if texture is None:
        shader.inputs["Emission Color"].default_value = (1, 0.45, 0.12, 1)
        shader.inputs["Emission Strength"].default_value = 1.6
        return mat
    albedo, normal, bump = nodes.new("ShaderNodeTexImage"), nodes.new("ShaderNodeTexImage"), nodes.new("ShaderNodeNormalMap")
    albedo.image = bpy.data.images.load(str(TEXTURES / (texture + "_albedo.png")))
    normal.image = bpy.data.images.load(str(TEXTURES / (texture + "_normal.png")))
    normal.image.colorspace_settings.name = "Non-Color"
    links.new(albedo.outputs[0], shader.inputs["Base Color"])
    links.new(normal.outputs[0], bump.inputs["Color"])
    links.new(bump.outputs[0], shader.inputs["Normal"])
    return mat


def hut():
    s = Sheet(11)
    walls(s)
    plinth(s)
    frame(s)
    openings(s)
    thatch(s)
    oar_and_bench(s)
    body = s.finish("Hut", material("Ch1_FerryHut", "Ch1_FerryHut"), math.radians(50))
    w0, w1, sill, head = WINDOW
    pane = Sheet(1)
    pane.box((w0, -HALF_Y - 0.01, sill), (w1, -HALF_Y + 0.01, head), PLANKS)
    return [body, pane.finish("Window", material("Ch1_FerryWindow", None), math.radians(50))]


WOOD_SCALE, WOOD_BAND = 1.6, (0.5, 1.0)
ROPE_BAND, END_BAND = (0.25, 0.5), (0.0, 0.25)
POST_RADIUS, POST_TOP, POST_FOOT = 0.13, 1.6, -0.6
ROPE_RADIUS = 0.024
LEAN = math.radians(6)


def tube(s, points, radii, sides, band, scale, caps=False):
    first = len(s.bm.faces)
    points = [Vector(p) for p in points]
    side = None
    rings, along = [], 0.0
    for i, p in enumerate(points):
        tangent = (points[min(i + 1, len(points) - 1)] - points[max(i - 1, 0)]).normalized()
        if side is None:
            side = tangent.orthogonal().normalized()
        side = (side - tangent * side.dot(tangent)).normalized()
        other = tangent.cross(side)
        if i:
            along += (p - points[i - 1]).length
        radius = radii[i] if isinstance(radii[i], (list, tuple)) else [radii[i]] * sides
        rings.append((along / scale, [p + (side * math.cos(t) + other * math.sin(t)) * radius[k]
                                      for k, t in enumerate(2 * math.pi * k / sides for k in range(sides))]))
    v = [band[0] + EDGE + (band[1] - band[0] - 2 * EDGE) * k / sides for k in range(sides + 1)]
    for (ua, a), (ub, b) in zip(rings, rings[1:]):
        for k in range(sides):
            n = (k + 1) % sides
            s.face([a[k], a[n], b[n], b[k]], [(ua, v[k]), (ua, v[k + 1]), (ub, v[k + 1]), (ub, v[k])])
    if caps:
        for _, ring in (rings[0], rings[-1]):
            s.face(ring, [(0.125 + 0.115 * math.cos(2 * math.pi * k / sides), 0.125 + 0.115 * math.sin(2 * math.pi * k / sides)) for k in range(sides)])
    s.weld(first)


def mooring():
    lean = Matrix.Rotation(-LEAN, 4, "X")
    s = Sheet(5)
    sides, rings = 14, 9
    bulge = [s.rng.uniform(0.92, 1.08) for _ in range(sides)]
    points, radii = [], []
    for i in range(rings):
        t = i / (rings - 1)
        points.append(lean @ Vector((0.012 * math.sin(t * 5), 0, POST_FOOT + (POST_TOP - POST_FOOT) * t)))
        radii.append([POST_RADIUS * (1.12 - 0.17 * t) * b * s.rng.uniform(0.98, 1.02) for b in bulge])
    points.append(lean @ Vector((0, 0, POST_TOP + 0.03)))
    radii.append([POST_RADIUS * 0.8 * b for b in bulge])
    tube(s, points, radii, sides, WOOD_BAND, WOOD_SCALE, True)
    peg = [lean @ Vector((x, 0, 1.36)) for x in (-0.32, -0.29, 0, 0.29, 0.32)]
    tube(s, peg, [0.022, 0.032, 0.036, 0.032, 0.022], 8, WOOD_BAND, WOOD_SCALE, True)
    mat = material("Ch1_FerryRope", "Ch1_FerryRope")
    post = s.finish("Post", mat, math.radians(50))

    r = Sheet(6)
    path, turns, per_turn = [], 5, 16
    for i in range(turns * per_turn + 1):
        t = i / per_turn
        angle = math.pi / 2 - (turns - t) * 2 * math.pi
        radius = POST_RADIUS + ROPE_RADIUS * 0.9 + 0.006 * math.sin(i * 1.7)
        path.append(lean @ Vector((math.cos(angle) * radius, math.sin(angle) * radius, 0.93 + t * ROPE_RADIUS * 2.05 + 0.006 * math.sin(i * 0.9))))
    start = path[-1]
    pull = Vector((-0.02, 0.0, 0.0))
    hang = [(0.07, 0.03, -0.01), (0.11, 0.09, -0.05), (0.13, 0.15, -0.13), (0.14, 0.19, -0.25), (0.135, 0.215, -0.4),
            (0.12, 0.225, -0.55), (0.105, 0.235, -0.7), (0.1, 0.25, -0.82)]
    path += [start + Vector((-x, y, z)) + pull for x, y, z in hang]
    radii = [ROPE_RADIUS] * (len(path) - 1) + [ROPE_RADIUS * 1.15]
    tube(r, path, radii, 8, ROPE_BAND, 1.0)
    fray(r, path[-1], (path[-1] - path[-2]).normalized())
    tail = [path[0], path[0] + Vector((0.03, 0.05, -0.04)), path[0] + Vector((0.05, 0.075, -0.13)), path[0] + Vector((0.045, 0.08, -0.24))]
    tube(r, tail, [ROPE_RADIUS] * 4, 8, ROPE_BAND, 1.0)
    fray(r, tail[-1], Vector((0, 0.05, -1)).normalized())
    return [post, r.finish("Rope", mat, math.radians(60))]


def fray(s, end, direction):
    for i in range(11):
        angle = i * 2.4
        out = direction.orthogonal().normalized()
        out.rotate(Matrix.Rotation(angle, 3, direction))
        spread, length = s.rng.uniform(0.1, 0.55), s.rng.uniform(0.09, 0.2)
        root = end + out * ROPE_RADIUS * 0.6 - direction * 0.02
        middle = root + (direction + out * spread * 0.5) * length * 0.5
        tip = middle + (direction * 0.8 + out * spread + Vector((0, 0, -0.35))) * length * 0.5
        tube(s, [root, middle, tip], [0.009, 0.007, 0.002], 4, ROPE_BAND, 1.0)


def export(name, objects):
    bpy.ops.object.select_all(action="DESELECT")
    for obj in objects:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = objects[0]
    bpy.ops.export_scene.fbx(filepath=str(OUT / (name + ".fbx")), use_selection=True, object_types={"MESH"}, add_leaf_bones=False,
                             bake_anim=False, mesh_smooth_type="FACE", path_mode="STRIP", embed_textures=False)
    for obj in objects:
        obj.data.calc_loop_triangles()
        low = [min(v.co[i] for v in obj.data.vertices) for i in range(3)]
        high = [max(v.co[i] for v in obj.data.vertices) for i in range(3)]
        print("BUILT", name, obj.name, len(obj.data.loop_triangles), "tris", [round(x, 2) for x in low], [round(x, 2) for x in high])


def shoot(name, target, position, lens=35):
    scene = bpy.context.scene
    camera = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    scene.collection.objects.link(camera)
    camera.data.lens = lens
    camera.location = position
    camera.rotation_euler = (Vector(target) - Vector(position)).to_track_quat("-Z", "Y").to_euler()
    scene.camera = camera
    scene.render.filepath = str(OUT / (name + ".png"))
    bpy.ops.render.render(write_still=True)


def stage():
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 12
    scene.render.resolution_x, scene.render.resolution_y = 880, 608
    scene.view_settings.view_transform = "Standard"
    scene.world = bpy.data.worlds.new("w")
    scene.world.use_nodes = True
    scene.world.node_tree.nodes["Background"].inputs[0].default_value = (0.55, 0.62, 0.7, 1)
    scene.world.node_tree.nodes["Background"].inputs[1].default_value = 1.0
    sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN"))
    sun.data.energy, sun.data.angle = 4, 0.05
    sun.rotation_euler = (math.radians(50), 0, math.radians(35))
    scene.collection.objects.link(sun)


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    stage()
    if ARGS[2] == "hut":
        export("Ch1_FerryHut", hut())
        shoot("hut_front", (0.3, 0, 1.7), (7, -11.5, 3.2))
        shoot("hut_back", (0, 0, 1.7), (-9, 10, 4.5))
    else:
        export("Ch1_FerryRope", mooring())
        shoot("rope_side", (0, 0.1, 0.8), (2.4, 1.4, 1.5), 40)


main()
