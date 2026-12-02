import bpy, bmesh, sys, math
from mathutils import Vector

VARIANT, OUT, PREV = sys.argv[sys.argv.index('--') + 1:][:3]
FEMALE = VARIANT == 'female'
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=r"B:\Users\confo\repos\lumb\Assets\Art\Player\Player.fbx")
m = bpy.data.objects['Mannequin']
rig = bpy.data.objects['Rig']
rig.data.pose_position = 'REST'
for o in bpy.data.objects:
    if o.animation_data:
        o.animation_data_clear()


def hexc(h):
    return tuple(((int(h[i:i + 2], 16) / 255) ** 2.2) for i in (0, 2, 4)) + (1,)


def mat(n, h, r=0.9):
    x = bpy.data.materials.new('Player_' + n)
    x.use_nodes = True
    b = x.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = hexc(h)
    b.inputs['Roughness'].default_value = r
    x.diffuse_color = hexc(h)
    return x


PAL = dict(Skin='c49478' if FEMALE else 'b98a6e', Shirt='b0a085' if FEMALE else '9a8870',
           Pants='4a3a2e' if FEMALE else '3b2d24', Boots='5a3a26', Belt='4a2e1c',
           Hair='3a2a20' if FEMALE else '2e2018', Wraps='a89878', Lace='5a3a26')
M = {k: mat(k, v) for k, v in PAL.items()}

vg = {g.index: g.name for g in m.vertex_groups}


def dom(v):
    return vg[max(v.groups, key=lambda g: g.weight).group] if v.groups else ''


dgrp = [dom(v) for v in m.data.vertices]


def bone(n):
    b = rig.data.bones[n]
    return Vector(b.head_local), Vector(b.tail_local)


zhips = bone('DEF-hips')[0].z
zwaist = zhips + 0.08
SLEEVE_END = 0.60
BOOT_TOP = 0.12 if FEMALE else 0.30
WRAP_TOP = 0.42


def face_class(poly):
    c = sum((m.data.vertices[i].co for i in poly.vertices), Vector()) / len(poly.vertices)
    ax = abs(c.x)
    if c.z < zwaist - 0.02 and ax < 0.4:
        if c.z < BOOT_TOP:
            return 'Boots'
        if FEMALE and c.z < WRAP_TOP:
            return 'Wraps'
        return 'Pants'
    if 1.3 < c.z < 1.49 + (0.0 if ax > 0.2 else 0.0) and ax >= 0.17 or (c.z >= zwaist - 0.02 and c.z < 1.49 and ax < 0.17):
        return 'Shirt' if ax < SLEEVE_END else 'Skin'
    return 'Skin'


cls = [face_class(p) for p in m.data.polygons]


def noise(p, f=1.0):
    return math.sin(p.x * 47 * f + p.z * 31) * math.sin(p.z * 53 * f - p.y * 29) + 0.5 * math.sin(p.z * 97 + p.x * 61)


def smooth(a, b, x):
    t = max(0, min(1, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def offset_for(kind, co):
    z = co.z
    ax = abs(co.x)
    if kind == 'Shirt':
        d = 0.020 + 0.004 * noise(co)
        if ax > 0.2 and z > 1.3:
            d += 0.016 + 0.045 * smooth(SLEEVE_END - 0.07, SLEEVE_END - 0.02, ax)
        else:
            d += 0.025 * smooth(zwaist + 0.12, zwaist - 0.02, z)
            if z < 1.25:
                d += 0.020 * smooth(1.25, zwaist + 0.1, z)
        return d
    if kind == 'Pants':
        d = 0.022 + 0.004 * noise(co, 0.7)
        if 0.5 < z < 0.9:
            d += 0.008 if FEMALE else 0.014
        if FEMALE:
            d += 0.030 * smooth(WRAP_TOP + 0.15, WRAP_TOP + 0.03, z)
        else:
            d += 0.050 * smooth(BOOT_TOP + 0.12, BOOT_TOP + 0.02, z)
        return d
    if kind == 'Boots':
        top = 0.022 if FEMALE else 0.030
        return 0.020 + top * smooth(BOOT_TOP - 0.06, BOOT_TOP - 0.01, z)
    if kind == 'Wraps':
        return 0.016 + 0.010 * math.sin(z * 150 + co.y * 8)
    return 0.0


def spawn(name, filt, off, material):
    o = m.copy()
    o.data = m.data.copy()
    o.name = name
    bpy.context.scene.collection.objects.link(o)
    o.parent = rig
    o.data.materials.clear()
    o.data.materials.append(M[material])
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bm.faces.ensure_lookup_table()
    kill = [f for f in bm.faces if not filt(f)]
    bmesh.ops.delete(bm, geom=kill, context='FACES')
    bm.verts.ensure_lookup_table()
    bm.normal_update()
    for v in bm.verts:
        v.co = v.co + v.normal * off(v.co)
    for f in bm.faces:
        f.material_index = 0
    bm.to_mesh(o.data)
    bm.free()
    return o


for kind in ('Shirt', 'Pants', 'Boots', 'Wraps'):
    if kind == 'Wraps' and not FEMALE:
        continue
    spawn(kind, lambda f, k=kind: cls[f.index] == k, lambda co, k=kind: offset_for(k, co), kind)

m.data.materials.clear()
m.data.materials.append(M['Skin'])
for p in m.data.polygons:
    p.material_index = 0

hv = [v.co.copy() for v, g in zip(m.data.vertices, dgrp) if g == 'DEF-head']
hz0 = min(p.z for p in hv)
hz1 = max(p.z for p in hv)
hh = hz1 - hz0
hcy = (max(p.y for p in hv) + min(p.y for p in hv)) / 2


def hair_filter(f):
    poly = m.data.polygons[f.index]
    vs = [m.data.vertices[i] for i in poly.vertices]
    if any(dgrp[v.index] != 'DEF-head' for v in vs):
        return False
    c = sum((v.co for v in vs), Vector()) / len(vs)
    if c.z > hz0 + hh * (0.64 if FEMALE else 0.60):
        return True
    return c.y > hcy + 0.03 and c.z > hz0 + hh * (0.18 if FEMALE else 0.30)


def hair_off(co):
    t = (co.z - hz0) / hh
    return 0.020 + 0.014 * t + 0.010 * noise(co, 1.6) + (0.012 if co.y > hcy + 0.03 else 0)


spawn('Hair', hair_filter, hair_off, 'Hair')


def attach(o, group, mk):
    o.data.materials.append(M[mk])
    o.parent = rig
    o.vertex_groups.new(name=group).add([v.index for v in o.data.vertices], 1.0, 'REPLACE')
    mod = o.modifiers.new('Armature', 'ARMATURE')
    mod.object = rig


def box(name, loc, scale, group, mk):
    bpy.ops.mesh.primitive_cube_add(location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = scale
    bpy.ops.object.transform_apply(scale=True)
    attach(o, group, mk)
    return o


def cyl(name, loc, sx, sy, depth, group, mk, verts=28):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=1, depth=depth, location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = (sx, sy, 1)
    bpy.ops.object.transform_apply(scale=True)
    attach(o, group, mk)
    return o


def extent(z, groups, tol=0.03):
    pts = [v.co for v, g in zip(m.data.vertices, dgrp) if g in groups and abs(v.co.z - z) < tol]
    return ((max(p.x for p in pts) - min(p.x for p in pts)) / 2, (max(p.y for p in pts) - min(p.y for p in pts)) / 2,
            (max(p.y for p in pts) + min(p.y for p in pts)) / 2, min(p.y for p in pts))


rx, ry, cy, _ = extent(zwaist, ('DEF-hips', 'DEF-spine.001', 'DEF-spine.002'), 0.08)
rx += 0.055
ry += 0.065
cyl('Belt', (0, cy, zwaist + 0.04), rx, ry, 0.065, 'DEF-hips', 'Belt')
box('BeltBuckle', (0, cy - ry - 0.004, zwaist + 0.04), (0.022, 0.008, 0.030), 'DEF-hips', 'Lace')
box('BeltTail', (0.045, cy - ry - 0.005, zwaist - 0.06), (0.016, 0.006, 0.095), 'DEF-hips', 'Belt')
if FEMALE:
    cyl('Collar', (0, bone('DEF-neck')[0].y, 1.50), 0.075, 0.075, 0.05, 'DEF-neck', 'Shirt')
    bpy.ops.mesh.primitive_uv_sphere_add(segments=20, ring_count=12, location=(0, hcy + 0.095, hz0 + hh * 0.80))
    b = bpy.context.object
    b.name = 'Bun'
    b.scale = (0.055, 0.055, 0.05)
    bpy.ops.object.transform_apply(scale=True)
    attach(b, 'DEF-head', 'Hair')
else:
    fy = extent(1.40, ('DEF-spine.003', 'DEF-spine.002'), 0.04)[3] - 0.026
    box('LaceStrip', (0, fy, 1.43), (0.012, 0.005, 0.07), 'DEF-spine.003', 'Lace')
    for i in range(4):
        box('Lace%d' % i, (0, fy - 0.004, 1.39 + 0.035 * i), (0.028, 0.005, 0.006), 'DEF-spine.003', 'Lace')

bpy.ops.object.select_all(action='DESELECT')
for o in list(bpy.data.objects):
    if o.type in ('MESH', 'ARMATURE'):
        o.select_set(True)
bpy.ops.export_scene.fbx(filepath=OUT, use_selection=True, object_types={'ARMATURE', 'MESH'},
                         add_leaf_bones=False, bake_anim=False, path_mode='COPY',
                         apply_scale_options='FBX_SCALE_UNITS', global_scale=1.0, apply_unit_scale=True)

s = bpy.context.scene
s.render.engine = 'BLENDER_WORKBENCH'
s.display.shading.color_type = 'MATERIAL'
s.display.shading.light = 'STUDIO'
s.render.resolution_x = 500
s.render.resolution_y = 800
cam = bpy.data.cameras.new('c')
co = bpy.data.objects.new('c', cam)
s.collection.objects.link(co)
cam.type = 'ORTHO'
cam.ortho_scale = 2.0
s.camera = co
for name, loc, rot in (('front', (0, -6, 0.9), (90, 0, 0)), ('side', (6, 0, 0.9), (90, 0, 90))):
    co.location = loc
    co.rotation_euler = tuple(math.radians(a) for a in rot)
    s.render.filepath = PREV.replace('.png', '_%s.png' % name)
    bpy.ops.render.render(write_still=True)
