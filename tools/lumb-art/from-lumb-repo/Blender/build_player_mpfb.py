import bpy, bmesh, sys, math, os
from mathutils import Vector, Matrix

VARIANT, OUT, PREV, GEAR_DIR = sys.argv[sys.argv.index('--') + 1:][:4]
FEMALE = VARIANT == 'female'
TARGET_HEIGHT = 1.68 if FEMALE else 1.80

bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.preferences.addon_enable(module='bl_ext.blender_org.mpfb')
from bl_ext.blender_org.mpfb.services.humanservice import HumanService
from bl_ext.blender_org.mpfb.services.targetservice import TargetService

macro = TargetService.get_default_macro_info_dict()
macro.update(gender=0.0 if FEMALE else 1.0, muscle=0.40 if FEMALE else 0.50, weight=0.40, proportions=0.5, age=0.5)
body = HumanService.create_human(mask_helpers=False, detailed_helpers=False, extra_vertex_groups=False, macro_detail_dict=macro, feet_on_ground=False)
rig = HumanService.add_builtin_rig(body, 'game_engine')
bpy.context.view_layer.objects.active = body
if body.data.shape_keys:
    bpy.ops.object.shape_key_remove(all=True, apply_mix=True)

ASSET_DIR = os.path.join(bpy.utils.user_resource('EXTENSIONS'), '.user', 'blender_org', 'mpfb', 'data')
HAIR = 'ponytail01' if FEMALE else 'short02'
FACE_ASSETS = (('Eyes', 'eyes/low-poly/low-poly', 'eyes/materials/brown_eye.png', False),
               ('Eyebrows', 'eyebrows/eyebrow001/eyebrow001', 'eyebrows/eyebrow001/eyebrow001.png', True),
               ('Eyelashes', 'eyelashes/eyelashes01/eyelashes01', 'eyelashes/eyelashes01/eyelashes01.png', True),
               ('Teeth', 'teeth/teeth_base/teeth_base', 'teeth/teeth_base/teeth.png', False),
               ('Tongue', 'tongue/tongue01/tongue01', 'tongue/tongue01/tongue01_diffuse.png', False),
               ('Hair', 'hair/%s/%s' % (HAIR, HAIR), 'hair/%s/%s_diffuse.png' % (HAIR, HAIR), True))
assets = []
for kind, mhclo, texture, alpha in FACE_ASSETS:
    obj = HumanService.add_mhclo_asset(os.path.join(ASSET_DIR, mhclo + '.mhclo'), body, asset_type=kind)
    obj.name = kind
    obj.data.materials.clear()
    m = bpy.data.materials.new('Player_' + kind)
    m.use_nodes = True
    bsdf = m.node_tree.nodes['Principled BSDF']
    img = m.node_tree.nodes.new('ShaderNodeTexImage')
    img.image = bpy.data.images.load(os.path.join(ASSET_DIR, texture))
    m.node_tree.links.new(img.outputs['Color'], bsdf.inputs['Base Color'])
    if alpha:
        m.node_tree.links.new(img.outputs['Alpha'], bsdf.inputs['Alpha'])
    bsdf.inputs['Roughness'].default_value = 0.8
    obj.data.materials.append(m)
    assets.append(obj)
bpy.context.view_layer.objects.active = body

vgi = {g.name: g.index for g in body.vertex_groups}
bm = bmesh.new()
bm.from_mesh(body.data)
lay = bm.verts.layers.deform.verify()
drop = [v for v in bm.verts if vgi['body'] not in v[lay]]
bmesh.ops.delete(bm, geom=drop, context='VERTS')
bm.to_mesh(body.data)
bm.free()
body.modifiers.clear()
body.parent = rig
body.matrix_parent_inverse.identity()
mod = body.modifiers.new('Armature', 'ARMATURE')
mod.object = rig
for n in ('HelperGeometry', 'JointCubes', 'body'):
    if n in body.vertex_groups:
        body.vertex_groups.remove(body.vertex_groups[n])


zs = [v.co.z for v in body.data.vertices]
FOOT_Z = min(zs)
SCALE = TARGET_HEIGHT / (max(zs) - FOOT_Z)
GROUND = Vector((0, 0, FOOT_Z))
for o in [body] + assets:
    for v in o.data.vertices:
        v.co = (v.co - GROUND) * SCALE
    o.parent = rig
    o.matrix_parent_inverse.identity()
bpy.context.view_layer.objects.active = rig
bpy.ops.object.mode_set(mode='EDIT')
for eb_ in rig.data.edit_bones:
    eb_.head = (eb_.head - GROUND) * SCALE
    eb_.tail = (eb_.tail - GROUND) * SCALE
bpy.ops.object.mode_set(mode='OBJECT')

# MPFB rests in an A-pose with splayed legs; Unity's Humanoid retarget assumes a T-pose with straight legs.
bpy.context.view_layer.objects.active = rig
bpy.ops.object.mode_set(mode='POSE')
for side, sign in (('l', 1), ('r', -1)):
    chain = [('upperarm', 'lowerarm', lambda v: Vector((sign, 0, 0))), ('lowerarm', 'hand', lambda v: Vector((sign, 0, 0))),
             ('hand', 'middle_01', lambda v: Vector((sign, 0, 0))), ('thigh', 'calf', lambda v: Vector((0, 0, -1))),
             ('calf', 'foot', lambda v: Vector((0, 0, -1))), ('foot', 'ball', lambda v: Vector((0, v.y, v.z)))]
    for bone_name, child_name, target in chain:
        pb = rig.pose.bones['%s_%s' % (bone_name, side)]
        child = rig.pose.bones['%s_%s' % (child_name, side)]
        cur = child.head - pb.head
        q = cur.rotation_difference(target(cur).normalized())
        pb.matrix = Matrix.Translation(pb.head) @ q.to_matrix().to_4x4() @ Matrix.Translation(-pb.head) @ pb.matrix
        bpy.context.view_layer.update()
bpy.ops.object.mode_set(mode='OBJECT')
for o in [body] + assets:
    bpy.context.view_layer.objects.active = o
    for md in [m for m in o.modifiers if m.type == 'ARMATURE']:
        bpy.ops.object.modifier_apply(modifier=md.name)
bpy.context.view_layer.objects.active = rig
bpy.ops.object.mode_set(mode='POSE')
bpy.ops.pose.armature_apply()
bpy.ops.object.mode_set(mode='OBJECT')
for o in [body] + assets:
    o.modifiers.new('Armature', 'ARMATURE').object = rig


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
body.data.materials.clear()
body.data.materials.append(M['Skin'])
body.name = 'Body'


def bone(n):
    b = rig.data.bones[n]
    return rig.matrix_world @ Vector(b.head_local), rig.matrix_world @ Vector(b.tail_local)


zpelvis = bone('pelvis')[0].z
zwaist = zpelvis + 0.08
zneck = bone('neck_01')[0].z
height = max(v.co.z for v in body.data.vertices)
leg = bone('thigh_l')[0].z
BOOT_TOP = leg * (0.13 if FEMALE else 0.31)
WRAP_TOP = leg * 0.44
SHOULDER = {s: bone('upperarm_' + s)[0] for s in 'lr'}
ELBOW = {s: bone('lowerarm_' + s)[0] for s in 'lr'}
WRIST = {s: bone('hand_' + s)[0] for s in 'lr'}
SLEEVE_END = 1.72
ARM_RADIUS = 0.075


def arm_param(c):
    best = None
    for s in 'lr':
        for base, a, b in ((0.0, SHOULDER[s], ELBOW[s]), (1.0, ELBOW[s], WRIST[s])):
            ab = b - a
            t = (c - a).dot(ab) / ab.length_squared
            if -0.02 < t < 1.02 and abs(c.x) > 0.12:
                dist = (c - (a + ab * max(0, min(1, t)))).length
                if dist < (0.11 if base == 0.0 else ARM_RADIUS) and (best is None or dist < best[1]):
                    best = (base + t, dist)
    if best is None and abs(c.x) > 0.3 and c.z < zneck:
        return 2.5
    return None if best is None else best[0]


def face_class(poly):
    c = sum((body.data.vertices[i].co for i in poly.vertices), Vector()) / len(poly.vertices)
    t = arm_param(c)
    if t is not None:
        return 'Shirt' if t < SLEEVE_END else 'Skin'
    if c.z < zwaist - 0.02 and abs(c.x) < 0.3:
        if c.z < BOOT_TOP:
            return 'Boots'
        if FEMALE and c.z < WRAP_TOP:
            return 'Wraps'
        return 'Pants'
    if zwaist - 0.02 <= c.z < zneck - 0.01:
        return 'Shirt'
    return 'Skin'


cls = [face_class(p) for p in body.data.polygons]


def noise(p, f=1.0):
    return math.sin(p.x * 47 * f + p.z * 31) * math.sin(p.z * 53 * f - p.y * 29) + 0.5 * math.sin(p.z * 97 + p.x * 61)


def smooth(a, b, x):
    t = max(0, min(1, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)


def offset_for(kind, co):
    z = co.z
    if kind == 'Shirt':
        d = 0.020 + 0.004 * noise(co)
        t = arm_param(co)
        if t is not None:
            d += 0.012 + 0.030 * smooth(SLEEVE_END - 0.12, SLEEVE_END - 0.02, t)
        else:
            d += 0.034 * smooth(zwaist + 0.12, zwaist - 0.04, z)
            d += 0.012 * smooth(zneck - 0.1, zwaist + 0.1, z) * (0 if FEMALE else 1)
        return d
    if kind == 'Pants':
        d = 0.016 + 0.004 * noise(co, 0.7)
        if 0.5 < z < 0.9:
            d += 0.006 if FEMALE else 0.012
        if FEMALE:
            d += 0.025 * smooth(WRAP_TOP + 0.15, WRAP_TOP + 0.03, z)
        else:
            d += 0.045 * smooth(BOOT_TOP + 0.12, BOOT_TOP + 0.02, z)
        return d
    if kind == 'Boots':
        top = 0.020 if FEMALE else 0.028
        return 0.014 + top * smooth(BOOT_TOP - 0.06, BOOT_TOP - 0.01, z)
    if kind == 'Wraps':
        return 0.012 + 0.008 * math.sin(z * 150 + co.y * 8)
    return 0.0


def spawn(name, filt, off, material):
    o = body.copy()
    o.data = body.data.copy()
    o.name = name
    bpy.context.scene.collection.objects.link(o)
    o.parent = rig
    o.data.materials.clear()
    o.data.materials.append(M[material])
    b = bmesh.new()
    b.from_mesh(o.data)
    b.faces.ensure_lookup_table()
    bmesh.ops.delete(b, geom=[f for f in b.faces if not filt(f)], context='FACES')
    b.verts.ensure_lookup_table()
    b.normal_update()
    for v in b.verts:
        v.co = v.co + v.normal * off(v.co)
    b.to_mesh(o.data)
    b.free()
    return o


def centroid(i):
    poly = body.data.polygons[i]
    return sum((body.data.vertices[j].co for j in poly.vertices), Vector()) / len(poly.vertices)


def in_kind(i, kind):
    # The trousers reach up under the shirt hem so no skin shows between them.
    return cls[i] == kind or (kind == 'Pants' and cls[i] == 'Shirt' and arm_param(centroid(i)) is None and centroid(i).z < zwaist + 0.04)


GEAR = {'cloth_shirt': [], 'cotton_trousers': [], 'basic_boots': []}
KIND_GEAR = {'Shirt': 'cloth_shirt', 'Pants': 'cotton_trousers', 'Boots': 'basic_boots', 'Wraps': 'basic_boots'}
for kind in ('Shirt', 'Pants', 'Boots', 'Wraps'):
    if kind == 'Wraps' and not FEMALE:
        continue
    GEAR[KIND_GEAR[kind]].append(spawn(kind, lambda f, k=kind: in_kind(f.index, k), lambda co, k=kind: offset_for(k, co), kind))

def attach(o, group, mk):
    o.data.materials.append(M[mk])
    o.parent = rig
    o.vertex_groups.new(name=group).add([v.index for v in o.data.vertices], 1.0, 'REPLACE')
    md = o.modifiers.new('Armature', 'ARMATURE')
    md.object = rig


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


def torso_extent(z, tol=0.03):
    pts = [v.co for v in body.data.vertices if abs(v.co.z - z) < tol and abs(v.co.x) < 0.3 and arm_param(v.co) is None]
    return ((max(p.x for p in pts) - min(p.x for p in pts)) / 2, (max(p.y for p in pts) - min(p.y for p in pts)) / 2,
            (max(p.y for p in pts) + min(p.y for p in pts)) / 2, min(p.y for p in pts))


zb = zwaist + 0.03
rx, ry, cy, fy = torso_extent(zb)
rx += 0.045
ry += 0.045
GEAR['cotton_trousers'] += [cyl('Belt', (0, cy, zb), rx, ry, 0.055, 'pelvis', 'Belt'),
                            box('BeltBuckle', (0, cy - ry - 0.004, zb), (0.020, 0.008, 0.026), 'pelvis', 'Lace'),
                            box('BeltTail', (0.04, cy - ry - 0.005, zb - 0.07), (0.014, 0.006, 0.08), 'pelvis', 'Belt')]
if FEMALE:
    GEAR['cloth_shirt'].append(cyl('Collar', (0, bone('neck_01')[0].y, zneck + 0.01), 0.058, 0.060, 0.05, 'neck_01', 'Shirt'))
else:
    zl = zneck - 0.09
    fy2 = torso_extent(zl, 0.04)[3] - 0.022
    GEAR['cloth_shirt'].append(box('LaceStrip', (0, fy2, zl), (0.010, 0.004, 0.06), 'spine_03', 'Lace'))
    for i in range(4):
        GEAR['cloth_shirt'].append(box('Lace%d' % i, (0, fy2 - 0.003, zl - 0.03 + 0.02 * i), (0.024, 0.004, 0.005), 'spine_03', 'Lace'))

FIST_PARTS = ('index', 'middle', 'ring', 'pinky')
FIST_LENGTH, FIST_DEPTH, FIST_BACK, FIST_DROP, FIST_SIDE_PAD = 0.027, 0.030, 0.012, -0.008, 0.002


def finger_verts(side):
    groups = {g.index for g in body.vertex_groups if g.name.split('_')[0] in FIST_PARTS and g.name.endswith('_' + side)}
    return lambda v, lay: bool(v[lay]) and max(v[lay].items(), key=lambda kv: kv[1])[0] in groups


def keep_finger_faces(obj, side, keep_fingers):
    is_finger = finger_verts(side)
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    lay = bm.verts.layers.deform.verify()
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if all(is_finger(v, lay) for v in f.verts) != keep_fingers], context='FACES')
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
    bm.to_mesh(obj.data)
    bm.free()


def make_fist(side, fingers):
    heads = {n: rig.matrix_world @ rig.data.bones['%s_01_%s' % (n, side)].head_local for n in FIST_PARTS}
    along = (rig.matrix_world @ rig.data.bones['middle_02_%s' % side].head_local - heads['middle']).normalized()
    group = body.vertex_groups['middle_01_' + side].index
    proximal = [v.co for v in fingers.data.vertices if v.groups and max(v.groups, key=lambda g: g.weight).group == group]
    delta = sum(proximal, Vector()) / len(proximal) - (heads['middle'] + along * 0.5 * (rig.matrix_world @ rig.data.bones['middle_02_%s' % side].head_local - heads['middle']).length)
    print('FISTDELTA', side, len(proximal), delta)
    heads = {n: h + delta for n, h in heads.items()}
    palm = Vector((0, 0, -1))
    palm = (palm - along * palm.dot(along)).normalized()
    across = along.cross(palm)
    span = (heads['index'] - heads['pinky']).length
    centre = sum(heads.values(), Vector()) / 4 + along * (FIST_LENGTH - FIST_BACK) + palm * FIST_DROP
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=2)
    bmesh.ops.subdivide_edges(bm, edges=list(bm.edges), cuts=3, use_grid_fill=True)
    for v in bm.verts:
        v.co = v.co.lerp(v.co.normalized(), 0.6)
    basis = Matrix((along, across, palm)).transposed().to_4x4()
    scale = Matrix.Diagonal((FIST_LENGTH, span / 2 + FIST_SIDE_PAD, FIST_DEPTH, 1))
    bmesh.ops.transform(bm, matrix=Matrix.Translation(centre) @ basis @ scale, verts=bm.verts)
    me = bpy.data.meshes.new('Fist_' + side)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    obj = bpy.data.objects.new('Fist_' + side, me)
    body.users_collection[0].objects.link(obj)
    for m in body.data.materials:
        obj.data.materials.append(m)
    obj.vertex_groups.new(name='hand_' + side).add(list(range(len(me.vertices))), 1.0, 'REPLACE')
    obj.parent = rig
    obj.matrix_parent_inverse.identity()
    obj.modifiers.new('Armature', 'ARMATURE').object = rig
    return obj


for side in ('l', 'r'):
    fingers = body.copy()
    fingers.data = body.data.copy()
    fingers.name = 'Fingers_' + side
    body.users_collection[0].objects.link(fingers)
    keep_finger_faces(fingers, side, True)
    assets += [fingers, make_fist(side, fingers)]
for side in ('l', 'r'):
    keep_finger_faces(body, side, False)


bpy.context.view_layer.objects.active = rig
bpy.ops.object.mode_set(mode='EDIT')
eb = rig.data.edit_bones
# MPFB rolls each finger differently, so the clips' finger curls twist the mesh; give them one palm-down bend plane. The hand keeps its roll: the clips and the weapon sockets are authored against it.
for b in eb:
    if b.name.split('_')[0] in ('index', 'middle', 'ring', 'pinky'):
        b.align_roll((0, 0, -1))
leaf = eb.new('head_leaf')
leaf.parent = eb['head']
leaf.head = eb['head'].tail
leaf.tail = leaf.head + Vector((0, 0, 0.05))
SOCKET_ORIENT = {'r': ((0, -1, 0), (0, 0, -1), (1, 0, 0)), 'l': ((0, 1, 0), (0, 0, -1), (-1, 0, 0))}
SOCKET_OFFSET = {'r': -0.0245, 'l': 0.0245}
for side, name in (('r', 'socket_mainhand'), ('l', 'socket_offhand')):
    h = eb['hand_' + side]
    sb = eb.new(name)
    sb.parent = h
    axes = Matrix(SOCKET_ORIENT[side])
    sb.head = h.head + Vector((SOCKET_OFFSET[side], 0, 0))
    sb.tail = sb.head + axes.col[1] * 0.0924
    sb.align_roll(axes.col[2])
bpy.ops.object.mode_set(mode='OBJECT')

def export(path, objs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in [rig] + objs:
        o.select_set(True)
    bpy.ops.export_scene.fbx(filepath=path, use_selection=True, object_types={'ARMATURE', 'MESH'},
                             add_leaf_bones=False, bake_anim=False, path_mode='COPY',
                             apply_scale_options='FBX_SCALE_UNITS', global_scale=1.0, apply_unit_scale=True)


export(OUT, [body] + assets)
for gear_id, objs in GEAR.items():
    export('%s/%s_%s.fbx' % (GEAR_DIR, gear_id, VARIANT), objs)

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
cam.ortho_scale = 2.1
s.camera = co
for name, loc, rot in (('front', (0, -6, 0.95), (90, 0, 0)), ('side', (6, 0, 0.95), (90, 0, 90))):
    co.location = loc
    co.rotation_euler = tuple(math.radians(a) for a in rot)
    s.render.filepath = PREV.replace('.png', '_%s.png' % name)
    bpy.ops.render.render(write_still=True)
