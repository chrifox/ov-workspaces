import math
import sys

import bpy
import bmesh
from mathutils import Matrix, Vector

FLIP_BELOW = -0.02
SHOULDER_RADIUS = 0.03
TIDY_REPEAT = 0
TORSO_REPEAT = 0
SHARD_FACES = 25
CAP_INSET = 0.03
HOLE_SIDES = 40
WAIST_BAND = 0.02
WAIST_DROP = 0.05
WAIST_FIT = 0.9


def outwardness(me):
    c = sum((v.co for v in me.vertices), Vector()) / len(me.vertices)
    s = n = 0.0
    for p in me.polygons:
        s += p.normal.dot(p.center - c) * p.area
        n += p.area
    return s / n


def flip_inverted(meshes):
    for o in meshes:
        if outwardness(o.data) < FLIP_BELOW:
            bpy.context.view_layer.objects.active = o
            bpy.ops.object.select_all(action="DESELECT")
            o.select_set(True)
            bpy.ops.object.mode_set(mode="EDIT")
            bpy.ops.mesh.select_all(action="SELECT")
            bpy.ops.mesh.flip_normals()
            bpy.ops.object.mode_set(mode="OBJECT")
            print("FLIPPED", o.name)


def weight_orphans(o):
    me = o.data
    bad = [v.index for v in me.vertices if not any(g.weight > 0 for g in v.groups)]
    good = [v for v in me.vertices if v.index not in set(bad)]
    for i in bad:
        v = me.vertices[i]
        near = min(good, key=lambda g: (g.co - v.co).length_squared)
        for g in near.groups:
            o.vertex_groups[g.group].add([i], g.weight, "REPLACE")
    if bad:
        print("WEIGHTED", o.name, len(bad))


def smooth_weights(o, repeat):
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.select_all(action="DESELECT")
    o.select_set(True)
    bpy.ops.object.mode_set(mode="WEIGHT_PAINT")
    bpy.ops.object.vertex_group_smooth(group_select_mode="ALL", factor=0.5, repeat=repeat, expand=0.0)
    bpy.ops.object.mode_set(mode="OBJECT")


def drop_shards(o):
    bm = bmesh.new()
    bm.from_mesh(o.data)
    seen = set()
    shards = []
    for f in bm.faces:
        if f.index in seen:
            continue
        island = [f]
        seen.add(f.index)
        i = 0
        while i < len(island):
            for e in island[i].edges:
                for g in e.link_faces:
                    if g.index not in seen:
                        seen.add(g.index)
                        island.append(g)
            i += 1
        if len(island) < SHARD_FACES:
            shards += island
    if shards:
        bmesh.ops.delete(bm, geom=shards, context="FACES")
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
        bm.to_mesh(o.data)
        print("SHARDS", o.name, len(shards))
    bm.free()


def fill_holes(o):
    bm = bmesh.new()
    bm.from_mesh(o.data)
    edges = [e for e in bm.edges if e.is_boundary]
    result = bmesh.ops.holes_fill(bm, edges=edges, sides=HOLE_SIDES)
    print("HOLES", o.name, len(result["faces"]))
    bm.to_mesh(o.data)
    bm.free()


def bind_shoulder_caps(arm, torso):
    for side in ("Left", "Right"):
        bone = arm.data.bones["mixamorig:%sArm" % side]
        head = arm.matrix_world @ bone.head_local
        group = torso.vertex_groups.get(bone.name) or torso.vertex_groups.new(name=bone.name)
        for v in torso.data.vertices:
            p = torso.matrix_world @ v.co
            if abs(p.x) > abs(head.x) - CAP_INSET and p.x * head.x > 0:
                for g in v.groups:
                    torso.vertex_groups[g.group].remove([v.index])
                group.add([v.index], 1.0, "REPLACE")


def tidy_weights(o, repeat):
    if repeat:
        smooth_weights(o, repeat)
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.select_all(action="DESELECT")
    o.select_set(True)
    bpy.ops.object.mode_set(mode="WEIGHT_PAINT")
    bpy.ops.object.vertex_group_limit_total(group_select_mode="ALL", limit=4)
    bpy.ops.object.vertex_group_normalize_all(group_select_mode="ALL", lock_active=False)
    bpy.ops.object.mode_set(mode="OBJECT")


def waist_filler(arm, torso):
    bb = [torso.matrix_world @ Vector(c) for c in torso.bound_box]
    lo = Vector((min(p[i] for p in bb) for i in range(3)))
    hi = Vector((max(p[i] for p in bb) for i in range(3)))
    low = [torso.matrix_world @ v.co for v in torso.data.vertices if (torso.matrix_world @ v.co).z < lo.z + WAIST_BAND]
    xs = [v.x for v in low]
    ys = [v.y for v in low]
    center = Vector(((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2, lo.z - WAIST_DROP / 2 + WAIST_BAND / 2))
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=16, radius1=1.0, radius2=1.0, depth=WAIST_DROP + WAIST_BAND)
    for v in bm.verts:
        v.co = Vector((v.co.x * (max(xs) - min(xs)) / 2 * WAIST_FIT, v.co.y * (max(ys) - min(ys)) / 2 * WAIST_FIT, v.co.z)) + center
    me = bpy.data.meshes.new("SkinFiller")
    bm.to_mesh(me)
    bm.free()
    obj = bpy.data.objects.new("SkinFiller_Waist", me)
    bpy.context.scene.collection.objects.link(obj)
    mat = bpy.data.materials.get("skin_filler_material") or bpy.data.materials.new("skin_filler_material")
    me.materials.append(mat)
    group = obj.vertex_groups.new(name="mixamorig:Hips")
    group.add([v.index for v in me.vertices], 1.0, "REPLACE")
    obj.parent = arm
    mod = obj.modifiers.new("Armature", "ARMATURE")
    mod.object = arm
    return obj


def average_color(mesh_obj):
    mat = mesh_obj.data.materials[0]
    for n in mat.node_tree.nodes:
        if n.type == "TEX_IMAGE" and n.image:
            px = n.image.pixels[:]
            step = max(1, len(px) // 4 // 2000) * 4
            r = g = b = 0.0
            k = 0
            for i in range(0, len(px) - 3, step):
                r += px[i]; g += px[i + 1]; b += px[i + 2]; k += 1
            return (0.8 * r / k, 0.8 * g / k, 0.8 * b / k, 1.0)
    return (0.4, 0.3, 0.25, 1.0)


def joint_filler(arm, torso, bone_name, radius):
    center = arm.matrix_world @ arm.data.bones[bone_name].head_local
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=10, v_segments=8, radius=radius)
    for v in bm.verts:
        v.co += center
    me = bpy.data.meshes.new("SkinFiller")
    bm.to_mesh(me)
    bm.free()
    obj = bpy.data.objects.new("SkinFiller_" + bone_name.split(":")[1], me)
    bpy.context.scene.collection.objects.link(obj)
    mat = bpy.data.materials.new("skin_filler_material")
    mat.use_nodes = True
    mat.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = average_color(torso)
    me.materials.append(mat)
    group = obj.vertex_groups.new(name=bone_name)
    group.add([v.index for v in me.vertices], 1.0, "REPLACE")
    obj.parent = arm
    mod = obj.modifiers.new("Armature", "ARMATURE")
    mod.object = arm
    return obj


def main():
    args = sys.argv[sys.argv.index("--") + 1:]
    src, dst, filler = args[:3]
    scale = float(args[3]) if len(args) > 3 else 1.0
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=src)
    arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
    meshes = [o for o in bpy.data.objects if o.type == "MESH"]
    if scale != 1.0:
        for o in meshes:
            o.data.transform(Matrix.Scale(scale, 4))
        bpy.context.view_layer.objects.active = arm
        bpy.ops.object.mode_set(mode="EDIT")
        for eb in arm.data.edit_bones:
            eb.head *= scale
            eb.tail *= scale
        bpy.ops.object.mode_set(mode="OBJECT")
    flip_inverted(meshes)
    for o in meshes:
        weight_orphans(o)
        drop_shards(o)
        fill_holes(o)
        tidy_weights(o, TIDY_REPEAT)
    out = list(meshes)
    if filler != "-":
        torso = bpy.data.objects[filler]
        if TORSO_REPEAT:
            smooth_weights(torso, TORSO_REPEAT)

    bpy.ops.object.select_all(action="DESELECT")
    for o in [arm] + out:
        o.select_set(True)
    bpy.ops.export_scene.fbx(
        filepath=dst, use_selection=True, object_types={"MESH", "ARMATURE"}, add_leaf_bones=False,
        bake_anim=False, mesh_smooth_type="FACE", path_mode="STRIP", embed_textures=False,
    )
    print("OK")


main()
