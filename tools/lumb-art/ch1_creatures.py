import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bmesh
import bpy
import common
from mathutils import Matrix, Vector

BODY, ACCENT, XDARK, XLIGHT = 0, 1, 2, 3

PALETTES = {
    "balanced": [(0.04, 0.04, 0.045), (0.3, 0.26, 0.2), (0.02, 0.04, 0.04), (0.7, 0.6, 0.85)],
    "dark": [(0.015, 0.03, 0.035), (0.02, 0.06, 0.06), (0.01, 0.025, 0.025), (0.7, 0.6, 0.85)],
    "light": [(0.25, 0.18, 0.1), (0.85, 0.8, 0.65), (0.02, 0.04, 0.04), (0.8, 0.7, 0.95)],
}
BASE_BODY = {
    "Crow": (0.03, 0.03, 0.04),
    "Cur": (0.22, 0.2, 0.18),
    "Lamprey": (0.12, 0.14, 0.1),
    "Stag": (0.16, 0.11, 0.07),
}


class Builder:
    def __init__(self):
        self.bm = bmesh.new()
        self.info = []

    def _tag(self, verts, mat, tag, anchor):
        vs = set(verts)
        for f in self.bm.faces:
            if all(v in vs for v in f.verts):
                f.material_index = mat
        for v in vs:
            self.info.append((v, tag, anchor))

    def ellipsoid(self, c, r, mat=BODY, tag="", rot=None):
        m = Matrix.Translation(Vector(c))
        if rot:
            m = m @ Matrix.Rotation(rot[0], 4, rot[1])
        m = m @ Matrix.Diagonal((r[0], r[1], r[2], 1))
        ret = bmesh.ops.create_uvsphere(self.bm, u_segments=10, v_segments=7, radius=1.0, matrix=m)
        self._tag(ret["verts"], mat, tag, Vector(c))

    def limb(self, a, b, r1, r2, mat=BODY, tag="", seg=6, anchor=None):
        a, b = Vector(a), Vector(b)
        d = b - a
        up = "X" if abs(d.normalized().y) > 0.99 else "Y"
        rot = d.to_track_quat("Z", up).to_matrix().to_4x4()
        m = Matrix.Translation((a + b) / 2) @ rot
        ret = bmesh.ops.create_cone(self.bm, cap_ends=True, segments=seg, radius1=r1, radius2=r2, depth=d.length, matrix=m)
        self._tag(ret["verts"], mat, tag, anchor if anchor is not None else (a + b) / 2)

    def chain(self, pts, radii, mat=BODY, tag="", seg=6, anchor=None):
        for i in range(len(pts) - 1):
            self.limb(pts[i], pts[i + 1], radii[i], radii[i + 1], mat, tag, seg, anchor)

    def sym(self, fn):
        for s in (1, -1):
            fn(s)


def noise(i):
    return ((i * 2654435761) % 1000) / 1000.0


def finish(name, b, amp, swell, grid, extra_keys=()):
    b.bm.verts.index_update()
    tags = {v.index: (t, a) for v, t, a in b.info}
    mesh = bpy.data.meshes.new(name)
    b.bm.to_mesh(mesh)
    b.bm.free()
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    for col in PALETTES["balanced"]:
        mat = bpy.data.materials.new("%s_mat%d" % (name, len(mesh.materials)))
        mat.use_nodes = True
        mesh.materials.append(mat)
    n = len(mesh.vertices)
    full = [v.co.copy() for v in mesh.vertices]
    normals = [v.normal.copy() for v in mesh.vertices]

    def tag_of(i):
        return tags.get(i, ("", None))

    def collapsed(i):
        t, a = tag_of(i)
        if t.startswith("x_"):
            return a + (full[i] - a) * 0.001
        return full[i]

    def key_co(i, kind):
        t, a = tag_of(i)
        if t.startswith("x_"):
            return full[i] if t == "x_" + kind else collapsed(i)
        co = full[i].copy()
        if kind == "dark":
            return co + normals[i] * (amp * noise(i) + swell)
        if kind == "light":
            q = Vector((round(co.x / grid) * grid, round(co.y / grid) * grid, round(co.z / grid) * grid))
            return co.lerp(q, 0.6)
        if kind == "mutate" and t == "antler":
            return a + (co - a) * 1.3
        return co

    obj.shape_key_add(name="Basis", from_mix=False)
    for kind in ("dark", "light") + tuple(extra_keys):
        key = obj.shape_key_add(name=kind, from_mix=False)
        for i in range(n):
            key.data[i].co = key_co(i, kind)
    for i in range(n):
        obj.data.shape_keys.key_blocks["Basis"].data[i].co = collapsed(i)
    return obj


def crow():
    b = Builder()
    b.ellipsoid((0, 0, 0.22), (0.07, 0.15, 0.07))
    b.ellipsoid((0, 0.08, 0.23), (0.075, 0.09, 0.08))
    b.ellipsoid((0, 0.15, 0.33), (0.05, 0.06, 0.05))
    b.limb((0, 0.19, 0.33), (0, 0.3, 0.31), 0.03, 0.006, ACCENT)
    b.sym(lambda s: b.ellipsoid((s * 0.075, -0.02, 0.23), (0.02, 0.16, 0.055)))
    b.ellipsoid((0, -0.24, 0.17), (0.045, 0.13, 0.015))
    b.sym(lambda s: b.chain([(s * 0.03, 0.02, 0.16), (s * 0.03, 0.03, 0.0)], [0.01, 0.007], ACCENT, seg=4))
    b.sym(lambda s: b.ellipsoid((s * 0.035, 0.18, 0.345), (0.012, 0.012, 0.012), ACCENT))
    b.sym(lambda s: b.ellipsoid((s * 0.19, -0.02, 0.3), (0.012, 0.17, 0.07), XDARK, "x_dark"))
    for k in range(5):
        y = -0.12 + k * 0.06
        b.sym(lambda s, y=y: b.limb((s * 0.08, y, 0.26), (s * 0.15, y - 0.03, 0.4), 0.012, 0.002, XDARK, "x_dark", 4))
        b.sym(lambda s, y=y: b.limb((s * 0.09, y, 0.25), (s * 0.12, y - 0.04, 0.36), 0.015, 0.002, XLIGHT, "x_light", 4))
    return finish("Crow", b, 0.008, 0.006, 0.02)


def cur():
    b = Builder()
    b.ellipsoid((0, 0, 0.62), (0.14, 0.38, 0.17))
    b.ellipsoid((0, 0.22, 0.6), (0.16, 0.2, 0.2))
    b.ellipsoid((0, -0.25, 0.58), (0.15, 0.2, 0.18))
    b.limb((0, 0.38, 0.7), (0, 0.55, 0.86), 0.09, 0.07)
    b.ellipsoid((0, 0.62, 0.88), (0.07, 0.1, 0.07))
    b.limb((0, 0.68, 0.86), (0, 0.84, 0.82), 0.055, 0.03)
    b.ellipsoid((0, 0.85, 0.82), (0.03, 0.03, 0.025), ACCENT)
    b.sym(lambda s: b.limb((s * 0.045, 0.58, 0.93), (s * 0.05, 0.56, 1.03), 0.035, 0.005))
    b.limb((0, -0.42, 0.6), (0, -0.7, 0.3), 0.05, 0.03)
    b.ellipsoid((0, -0.72, 0.28), (0.04, 0.08, 0.06))
    b.sym(lambda s: b.chain([(s * 0.09, 0.25, 0.5), (s * 0.09, 0.3, 0.28), (s * 0.09, 0.28, 0.04)], [0.05, 0.035, 0.028]))
    b.sym(lambda s: b.chain([(s * 0.09, -0.28, 0.55), (s * 0.1, -0.4, 0.32), (s * 0.1, -0.36, 0.04)], [0.06, 0.04, 0.028]))
    b.sym(lambda s: b.ellipsoid((s * 0.09, 0.3, 0.025), (0.04, 0.06, 0.025), ACCENT))
    b.sym(lambda s: b.ellipsoid((s * 0.1, -0.35, 0.025), (0.04, 0.06, 0.025), ACCENT))
    for y in (0.2, 0.0, -0.2):
        b.sym(lambda s, y=y: b.chain([(s * 0.12, y, 0.6), (s * 0.4, y, 0.78), (s * 0.55, y, 0.05)], [0.022, 0.016, 0.006], XDARK, "x_dark", 4, Vector((s * 0.1, y, 0.6))))
    b.ellipsoid((0.1, 0.06, 0.64), (0.035, 0.035, 0.035), XDARK, "x_dark")
    for i, y in enumerate((0.35, 0.2, 0.05, -0.1, -0.25)):
        b.limb((0, y, 0.74), (0.04 * (-1) ** i, y - 0.06, 0.95 - 0.04 * i), 0.035, 0.004, XLIGHT, "x_light", 4)
        b.sym(lambda s, y=y: b.limb((s * 0.1, y, 0.7), (s * 0.18, y - 0.04, 0.85), 0.025, 0.004, XLIGHT, "x_light", 4))
    return finish("Cur", b, 0.03, 0.012, 0.05)


def lamprey():
    b = Builder()
    pts, rad = [], []
    n = 16
    for i in range(n + 1):
        t = i / n
        pts.append((0.1 * math.sin(t * math.pi * 3), -0.7 + 1.4 * t, 0.07))
        rad.append(0.028 + 0.03 * math.sin(min(t * 1.2, 1.0) * math.pi * 0.5) * (1 - 0.35 * t))
    b.chain(pts, rad, seg=8)
    hx, hy, hz = pts[-1]
    b.ellipsoid((hx, hy + 0.04, hz), (0.058, 0.035, 0.058), ACCENT)
    for k in range(10):
        a = k / 10 * math.tau
        b.limb((hx + 0.04 * math.cos(a), hy + 0.07, hz + 0.04 * math.sin(a)), (hx + 0.03 * math.cos(a), hy + 0.095, hz + 0.03 * math.sin(a)), 0.007, 0.001, ACCENT, "", 4)
    b.sym(lambda s: b.ellipsoid((hx + s * 0.05, hy - 0.04, hz + 0.02), (0.012, 0.012, 0.012), ACCENT))
    b.ellipsoid((pts[0][0], pts[0][1] - 0.04, hz), (0.008, 0.07, 0.04))
    for k in range(10):
        j = 9 + k % 7
        x, y, z = pts[j]
        ang = k * 1.1
        b.ellipsoid((x + 0.05 * math.cos(ang), y, z + 0.04 + 0.03 * abs(math.sin(ang))), (0.016, 0.016, 0.016), XDARK, "x_dark")
    for j in range(2, 15, 2):
        x, y, z = pts[j]
        b.limb((x, y, z + rad[j] * 0.8), (x, y - 0.03, z + rad[j] + 0.1), 0.02, 0.003, XLIGHT, "x_light", 4)
    return finish("Lamprey", b, 0.012, 0.03, 0.04)


def stag():
    b = Builder()
    head = Vector((0, 0.88, 1.82))
    b.ellipsoid((0, 0, 1.05), (0.22, 0.6, 0.28))
    b.ellipsoid((0, 0.35, 1.05), (0.22, 0.3, 0.3))
    b.ellipsoid((0, -0.45, 1.02), (0.2, 0.25, 0.26))
    b.limb((0, 0.6, 1.15), (0, 0.85, 1.65), 0.16, 0.09)
    b.ellipsoid((0, 0.92, 1.72), (0.08, 0.15, 0.09))
    b.limb((0, 0.98, 1.7), (0, 1.18, 1.6), 0.07, 0.04)
    b.ellipsoid((0, 1.19, 1.6), (0.04, 0.04, 0.035), ACCENT)
    b.sym(lambda s: b.limb((s * 0.09, 0.86, 1.8), (s * 0.2, 0.84, 1.92), 0.04, 0.008))
    b.limb((0, -0.68, 1.1), (0, -0.74, 0.95), 0.04, 0.02)
    b.sym(lambda s: b.chain([(s * 0.12, 0.4, 0.85), (s * 0.13, 0.45, 0.45), (s * 0.12, 0.42, 0.05)], [0.07, 0.04, 0.03]))
    b.sym(lambda s: b.chain([(s * 0.13, -0.5, 0.9), (s * 0.17, -0.6, 0.5), (s * 0.13, -0.55, 0.05)], [0.08, 0.04, 0.03]))
    b.sym(lambda s: b.ellipsoid((s * 0.12, 0.42, 0.03), (0.035, 0.05, 0.03), ACCENT))
    b.sym(lambda s: b.ellipsoid((s * 0.13, -0.55, 0.03), (0.035, 0.05, 0.03), ACCENT))

    def antler(s):
        beam = [(s * 0.05, 0.88, 1.84), (s * 0.2, 0.8, 2.1), (s * 0.4, 0.7, 2.4), (s * 0.55, 0.55, 2.68)]
        b.chain(beam, [0.05, 0.04, 0.032, 0.015], ACCENT, "antler", 5, head)
        for p in beam[1:]:
            b.limb(p, (p[0] + s * 0.05, p[1] + 0.25, p[2] + 0.28), 0.025, 0.004, ACCENT, "antler", 4, head)
        for p in beam[1:3]:
            b.limb(p, (p[0] + s * 0.18, p[1] - 0.05, p[2] + 0.3), 0.012, 0.003, XDARK, "x_mutate", 4, head)
            b.limb(p, (p[0] + s * 0.3, p[1] + 0.05, p[2] + 0.1), 0.012, 0.003, XDARK, "x_mutate", 4, head)

    b.sym(antler)

    def drips(s):
        for k, y in enumerate((0.7, 0.8)):
            b.limb((s * 0.4, y, 2.4 - k * 0.15), (s * 0.4, y, 1.9 - k * 0.2), 0.008, 0.002, XDARK, "x_dark", 4)

    b.sym(drips)
    b.chain([(0.2, 0.15, 0.9), (0.28, 0.2, 0.55), (0.25, 0.25, 0.15)], [0.04, 0.03, 0.02], XDARK, "x_dark", 5, Vector((0.2, 0.15, 0.95)))
    b.chain([(-0.2, -0.1, 0.9), (-0.3, -0.05, 0.6), (-0.26, 0.0, 0.2)], [0.04, 0.03, 0.02], XDARK, "x_dark", 5, Vector((-0.2, -0.1, 0.95)))
    for p in ((0.1, 0.0, 1.35), (-0.12, -0.2, 1.3), (0.05, 0.35, 1.32), (0.0, -0.4, 1.25)):
        b.ellipsoid(p, (0.1, 0.12, 0.09), XDARK, "x_dark")
    for k in range(8):
        y = 0.75 - k * 0.15
        z = 1.5 + 0.5 * max(0.0, (y - 0.4)) - 0.04 * k
        b.limb((0, y, z - 0.02), (0.06 * (-1) ** k, y - 0.08, z + 0.2), 0.03, 0.004, XLIGHT, "x_light", 4)
        b.sym(lambda s, y=y, z=z: b.limb((s * 0.1, y, z - 0.08), (s * 0.2, y - 0.05, z + 0.1), 0.02, 0.004, XLIGHT, "x_light", 4))
    return finish("Stag", b, 0.015, 0.012, 0.07, extra_keys=("mutate",))


def set_state(obj, state):
    keys = obj.data.shape_keys.key_blocks
    for k in keys:
        if k.name != "Basis":
            k.value = 0.0
    if state in keys:
        keys[state].value = 1.0
    name = obj.name
    pal = PALETTES[state]
    for i, mat in enumerate(obj.data.materials):
        col = pal[i]
        if i == BODY:
            base = BASE_BODY[name]
            col = base if state == "balanced" else tuple(c * 0.3 for c in base) if state == "dark" else tuple(min(1, c * 1.8 + 0.05) for c in base)
        mat.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*col, 1)


def setup_render():
    scene = bpy.context.scene
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x = scene.render.resolution_y = 512
    scene.world = bpy.data.worlds.new("w")
    scene.world.color = (0.35, 0.35, 0.37)
    cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam"))
    cam.data.type = "ORTHO"
    scene.collection.objects.link(cam)
    scene.camera = cam
    sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN"))
    sun.data.energy = 4
    sun.rotation_euler = (0.9, 0.2, 0.6)
    scene.collection.objects.link(sun)
    return cam


def preview(obj, cam, out):
    pts = [obj.matrix_world @ v.co for v in obj.data.vertices]
    ys = [p.y for p in pts]
    zs = [p.z for p in pts]
    cam.data.ortho_scale = max(max(ys) - min(ys), max(zs) - min(zs)) * 1.6
    center = Vector((0, (max(ys) + min(ys)) / 2, 0.55 * (max(zs) + min(zs))))
    top = obj.name == "Lamprey"
    cam.location = center + Vector((0, 0, 10) if top else (10, 0, 0))
    cam.rotation_euler = (center - cam.location).to_track_quat("-Z", "Y").to_euler()
    for state in ("balanced", "dark", "light"):
        set_state(obj, state)
        bpy.context.scene.render.filepath = os.path.join(out, "%s_%s.png" % (obj.name, state))
        bpy.ops.render.render(write_still=True)
    if "mutate" in obj.data.shape_keys.key_blocks:
        set_state(obj, "dark")
        obj.data.shape_keys.key_blocks["mutate"].value = 1.0
        bpy.context.scene.render.filepath = os.path.join(out, "%s_mutate.png" % obj.name)
        bpy.ops.render.render(write_still=True)


def main():
    out = common.out_dir()
    for fn in (crow, cur, lamprey, stag):
        common.clear_scene()
        cam = setup_render()
        obj = fn()
        set_state(obj, "balanced")
        bpy.ops.object.select_all(action="DESELECT")
        obj.select_set(True)
        bpy.context.view_layer.objects.active = obj
        bpy.ops.export_scene.fbx(
            filepath=os.path.join(out, "Ch1_%s.fbx" % obj.name),
            use_selection=True,
            object_types={"MESH"},
            add_leaf_bones=False,
            bake_anim=False,
            mesh_smooth_type="FACE",
        )
        preview(obj, cam, out)


if __name__ == "__main__":
    main()
