import math
import os

import bpy
from mathutils import Vector, noise

SEED = 1
UV_TILE = 6.0


def to_blender(u):
    return (-u[0], -u[2], u[1])


def fbm(x, y, z):
    o = SEED * 17.3
    v = Vector((x + o, y + o, z + o))
    return noise.noise(v) * 0.6 + noise.noise(v * 2.1) * 0.3 + noise.noise(v * 4.3) * 0.1


def ridged(x, y, z):
    return 1.0 - abs(fbm(x, y, z)) * 1.6


def norm(v):
    n = math.hypot(v[0], v[1])
    return (v[0] / n, v[1] / n) if n > 1e-9 else (0.0, 1.0)


def smooth(a, b, x):
    t = max(0.0, min(1.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


class Mesh:
    """Vertices are Unity world coordinates (x east, y up, z north); to_object converts them for the Unity FBX import."""

    def __init__(self):
        self.v = []
        self.f = []

    def add(self, u):
        self.v.append(u)
        return len(self.v) - 1

    def quad(self, a, b, c, d):
        self.f.append((a, b, c, d))

    def tri(self, a, b, c):
        self.f.append((a, b, c))

    def rings(self, rings, closed=True):
        for k in range(len(rings) - 1):
            a, b = rings[k], rings[k + 1]
            n = len(a)
            for j in range(n if closed else n - 1):
                j2 = (j + 1) % n
                self.quad(a[j], a[j2], b[j2], b[j])

    def to_object(self, name):
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata([to_blender(u) for u in self.v], [], self.f)
        mesh.update()
        mesh.validate()
        for p in mesh.polygons:
            p.use_smooth = True
        box_project(mesh)
        obj = bpy.data.objects.new(name, mesh)
        bpy.context.scene.collection.objects.link(obj)
        return obj


def box_project(mesh):
    """World-scale box-projected UVs (UV_TILE metres per texture repeat) so any tileable set maps without authoring UVs."""
    layer = mesh.uv_layers.new(name="UVMap")
    for poly in mesh.polygons:
        n = poly.normal
        axis = max(range(3), key=lambda i: abs(n[i]))
        for li in poly.loop_indices:
            v = mesh.vertices[mesh.loops[li].vertex_index].co
            u, w = [(v.y, v.z), (v.x, v.z), (v.x, v.y)][axis]
            layer.data[li].uv = (u / UV_TILE, w / UV_TILE)


def spike(mesh, base, length, radius, up, lean=0.0, sides=7):
    rings = []
    steps = 5
    for k in range(steps):
        t = k / steps
        r = radius * (1 - t) ** 1.4
        y = base[1] + up * length * t
        cx = base[0] + lean * t * t
        cz = base[2] + lean * 0.5 * t * t
        ring = []
        for s in range(sides):
            a = 2 * math.pi * s / sides
            w = 1 + 0.25 * fbm(base[0] + math.cos(a), y * 0.5, base[2] + math.sin(a))
            ring.append(mesh.add((cx + math.cos(a) * r * w, y, cz + math.sin(a) * r * w)))
        rings.append(ring)
    tip = mesh.add((base[0] + lean, base[1] + up * length, base[2] + lean * 0.5))
    mesh.rings(rings)
    for s in range(sides):
        mesh.tri(rings[-1][s], rings[-1][(s + 1) % sides], tip)


def blob(mesh, centre, rx, ry, rz, yaw=0.0):
    rings = []
    lat = 5
    for k in range(1, lat):
        phi = math.pi * k / lat
        ring = []
        for s in range(8):
            a = 2 * math.pi * s / 8
            w = 1 + 0.3 * fbm(centre[0] + math.cos(a) * 3, centre[1] + k, centre[2] + math.sin(a) * 3)
            x = math.sin(phi) * math.cos(a + yaw) * rx * w
            z = math.sin(phi) * math.sin(a + yaw) * rz * w
            ring.append(mesh.add((centre[0] + x, centre[1] + math.cos(phi) * ry, centre[2] + z)))
        rings.append(ring)
    mesh.rings(rings)
    top = mesh.add((centre[0], centre[1] + ry, centre[2]))
    bottom = mesh.add((centre[0], centre[1] - ry, centre[2]))
    for s in range(8):
        mesh.tri(rings[0][s], rings[0][(s + 1) % 8], top)
        mesh.tri(rings[-1][(s + 1) % 8], rings[-1][s], bottom)


def tube(mesh, points, radius):
    rings = []
    for i, p in enumerate(points):
        a = points[max(i - 1, 0)]
        b = points[min(i + 1, len(points) - 1)]
        d = Vector((b[0] - a[0], b[1] - a[1], b[2] - a[2])).normalized()
        ref = Vector((0, 1, 0)) if abs(d.y) < 0.9 else Vector((1, 0, 0))
        s = d.cross(ref).normalized()
        t = d.cross(s).normalized()
        ring = []
        for k in range(4):
            ang = math.pi / 2 * k
            off = s * math.cos(ang) * radius + t * math.sin(ang) * radius
            ring.append(mesh.add((p[0] + off.x, p[1] + off.y, p[2] + off.z)))
        rings.append(ring)
    mesh.rings(rings)


def export_fbx(folder, name, objs):
    bpy.ops.object.select_all(action="DESELECT")
    for obj, _ in objs:
        obj.select_set(True)
    path = os.path.join(folder, name + ".fbx")
    bpy.ops.export_scene.fbx(filepath=path, use_selection=True, object_types={"MESH"}, apply_unit_scale=True, global_scale=1.0,
                             bake_space_transform=False, mesh_smooth_type="FACE", add_leaf_bones=False, use_mesh_modifiers=False)
    return path


def render_shots(folder, objs, classes, shots, world=(0.006, 0.012, 0.014, 1), exposure=2.2, lights=()):
    """objs: [(object, class)], classes: {class: (rgba, roughness)}, shots: [(name, eye_unity, target_unity)], lights: [(type, unity_pos, rot_euler, energy, color, spot_deg)]."""
    scene = bpy.context.scene
    mats = {}
    for cls, (color, rough) in classes.items():
        mat = bpy.data.materials.new(cls)
        mat.use_nodes = True
        mat.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = color
        mat.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = rough
        mats[cls] = mat
    for obj, cls in objs:
        obj.data.materials.append(mats[cls])
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.resolution_x, scene.render.resolution_y = 1280, 720
    scene.render.image_settings.file_format = "PNG"
    scene.view_settings.exposure = exposure
    w = bpy.data.worlds.new("World")
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = world
    scene.world = w
    cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
    cam.data.lens = 18
    cam.data.clip_end = 600
    scene.collection.objects.link(cam)
    scene.camera = cam
    glow = bpy.data.objects.new("Glow", bpy.data.lights.new("Glow", "POINT"))
    glow.data.energy = 3000
    glow.data.color = (1.0, 0.82, 0.62)
    scene.collection.objects.link(glow)
    for kind, pos, rot, energy, color, spot in lights:
        light = bpy.data.objects.new(kind, bpy.data.lights.new(kind, kind))
        light.data.energy = energy
        light.data.color = color
        if kind == "SPOT":
            light.data.spot_size = math.radians(spot)
            light.data.spot_blend = 0.4
        light.location = to_blender(pos)
        light.rotation_euler = rot
        scene.collection.objects.link(light)
    os.makedirs(os.path.join(folder, "previews"), exist_ok=True)
    for name, eye_u, target_u in shots:
        eye, target = to_blender(eye_u), to_blender(target_u)
        cam.location = eye
        glow.location = (eye[0], eye[1], eye[2] + 0.4)
        cam.rotation_euler = (Vector(target) - Vector(eye)).to_track_quat("-Z", "Y").to_euler()
        scene.render.filepath = os.path.join(folder, "previews", name + ".png")
        bpy.ops.render.render(write_still=True)
