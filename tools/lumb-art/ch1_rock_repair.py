import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bmesh
import bpy
import loopfill

ASSETS = "B:/Users/confo/repos/lumb/Assets/"
MODELS = (
    "Art/MenuVignette/Models/Ch1_Rock_040.fbx",
    "Art/MenuVignette/Models/Ch1_Rock_100.fbx",
    "Art/MenuVignette/Models/Ch1_Rock_150.fbx",
    "Art/MenuVignette/Models/Ch1_Cairn.fbx",
    "Scenery/Resources/Ch1/Waymark/Waymark.fbx",
)
MAX_SIDES = 4
TEMP_SUFFIX = ".repair.tmp"


def open_edges(bm):
    return [e for e in bm.edges if e.is_boundary]


def rim_loops(bm):
    directed = []
    for edge in open_edges(bm):
        corner = edge.link_loops[0]
        directed.append((corner.link_loop_next.vert.index, corner.vert.index))
    return [loop for loop in loopfill.loops(directed) if len(loop) >= 3 and len(set(loop)) == len(loop)]


def taken_chords(bm, loop):
    place = {index: k for k, index in enumerate(loop)}
    taken = set()
    for index, k in place.items():
        for edge in bm.verts[index].link_edges:
            other = place.get(edge.other_vert(bm.verts[index]).index)
            if other is not None and abs(other - k) not in (1, len(loop) - 1):
                taken.add(frozenset((k, other)))
    return frozenset(taken)


def cap(bm, uv, loop):
    verts = [bm.verts[i] for i in loop]
    like = verts[0].link_faces[0]
    texel = {v.index: next(c for c in v.link_loops)[uv].uv.copy() for v in verts} if uv else {}
    triangles, forced, crossed = loopfill.fill([v.co[:] for v in verts], taken_chords(bm, loop))
    for a, b, c in triangles:
        face = bm.faces.new((verts[a], verts[b], verts[c]))
        face.material_index = like.material_index
        face.smooth = like.smooth
        for corner in face.loops:
            if uv:
                corner[uv].uv = texel[corner.vert.index]
    return forced, crossed


def repair(obj):
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    uv = bm.loops.layers.uv.active
    wide = [f for f in bm.faces if len(f.verts) > MAX_SIDES]
    before = (len(wide), len(open_edges(bm)))
    bmesh.ops.delete(bm, geom=wide, context="FACES_ONLY")
    bm.verts.index_update()
    bm.verts.ensure_lookup_table()
    forced = crossed = 0
    for loop in rim_loops(bm):
        f, c = cap(bm, uv, loop)
        forced += f
        crossed += c
    bm.normal_update()
    after = (sum(1 for f in bm.faces if len(f.verts) > MAX_SIDES), len(open_edges(bm)))
    bm.to_mesh(obj.data)
    bm.free()
    print("REPAIRED %s wide faces %d -> %d, open edges %d -> %d, forced ears %d, crossed loops %d" % ((obj.name,) + tuple(x for pair in zip(before, after) for x in pair) + (forced, crossed)))


def rebuild(path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=path)
    meshes = [o for o in bpy.context.scene.objects if o.type == "MESH"]
    for obj in meshes:
        repair(obj)
    bpy.ops.object.select_all(action="DESELECT")
    for obj in meshes:
        obj.select_set(True)
    bpy.context.view_layer.objects.active = meshes[0]
    bpy.ops.export_scene.fbx(
        filepath=path + TEMP_SUFFIX, use_selection=True, object_types={"MESH"}, add_leaf_bones=False,
        bake_anim=False, mesh_smooth_type="FACE", path_mode="STRIP", embed_textures=False,
    )


def main():
    paths = [ASSETS + m for m in MODELS]
    for path in paths:
        rebuild(path)
    for path in paths:
        os.replace(path + TEMP_SUFFIX, path)
    print("OK")


main()
