import bpy, sys
from mathutils import Matrix, Vector
src, dst, name, target = sys.argv[-4], sys.argv[-3], sys.argv[-2], float(sys.argv[-1])
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=src)
for o in list(bpy.data.objects):
    if o.type not in ('ARMATURE', 'MESH') or o.name == 'Icosphere':
        bpy.data.objects.remove(o)
for a in list(bpy.data.actions):
    if a.name.startswith("AnimalArmature|"):
        bpy.data.actions.remove(a)
KEEP = {"Idle": "Idle", "Walk": "Walk", "Gallop": "Run", "Attack_Headbutt": "Attack", "Idle_HitReact_Left": "Hit", "Death": "Death", "Eating": "Graze"}
for a in list(bpy.data.actions):
    if a.name in KEEP: a.name = KEEP[a.name]
    else: bpy.data.actions.remove(a)
arm = next(o for o in bpy.data.objects if o.type == 'ARMATURE')
meshes = [o for o in bpy.data.objects if o.type == 'MESH']
def world_top():
    return max((m.matrix_world @ Vector(c)).z for m in meshes for c in m.bound_box)
body = [m for m in meshes if 'Horn' not in m.name and 'Antler' not in m.name][0]
ws = [(body.matrix_world @ Vector(c)) for c in body.bound_box]
height = max(w.z for w in ws) - min(w.z for w in ws)
f = target / height * arm.scale[0]
g = target / height
info = {}
for m in meshes:
    info[m.name] = (m.parent_type, m.parent_bone, m.matrix_world.copy())
    m.parent = None
    m.matrix_basis = Matrix.Identity(4)
bpy.context.view_layer.objects.active = arm
arm.scale = (1, 1, 1)
bpy.ops.object.mode_set(mode='EDIT')
for eb in arm.data.edit_bones:
    eb.head *= f; eb.tail *= f
bpy.ops.object.mode_set(mode='OBJECT')
for a in bpy.data.actions:
    for fc in a.fcurves if hasattr(a, 'fcurves') else []:
        if fc.data_path.endswith('location'):
            for k in fc.keyframe_points:
                k.co.y *= f; k.handle_left.y *= f; k.handle_right.y *= f
for m in meshes:
    ptype, pbone, mw = info[m.name]
    m.data.transform(Matrix.Scale(g, 4) @ mw)
    m.parent = arm
    mod = next((x for x in m.modifiers if x.type == 'ARMATURE'), None)
    if mod is None:
        vg = m.vertex_groups.new(name=pbone)
        vg.add([v.index for v in m.data.vertices], 1.0, 'REPLACE')
        mod = m.modifiers.new('Armature', 'ARMATURE')
    mod.object = arm
arm.name = name + "_Armature"
print("F", f, "HEIGHT", height)
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.fbx(filepath=dst, use_selection=True, object_types={'ARMATURE','MESH'},
    add_leaf_bones=False, bake_anim=True, bake_anim_use_all_actions=True, bake_anim_use_nla_strips=False,
    bake_anim_simplify_factor=0.0, apply_scale_options='FBX_SCALE_ALL', axis_forward='-Z', axis_up='Y', path_mode='COPY')
print("DONE", dst)
