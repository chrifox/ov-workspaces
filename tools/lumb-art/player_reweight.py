import sys

import bpy
from mathutils import kdtree

blend, out = sys.argv[sys.argv.index("--") + 1:][:2]
bpy.ops.wm.open_mainfile(filepath=blend)
arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
pieces = [o for o in bpy.data.objects if o.type == "MESH"]


def select(*objs, active):
    bpy.ops.object.select_all(action="DESELECT")
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = active


dupes = []
for p in pieces:
    d = p.copy()
    d.data = p.data.copy()
    bpy.context.scene.collection.objects.link(d)
    d.modifiers.clear()
    d.vertex_groups.clear()
    d.parent = None
    dupes.append(d)
select(*dupes, active=dupes[0])
bpy.ops.object.join()
weld = bpy.context.view_layer.objects.active
bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.select_all(action="SELECT")
bpy.ops.mesh.remove_doubles(threshold=0.00001)
bpy.ops.object.mode_set(mode="OBJECT")
print("WELD verts", len(weld.data.vertices), "of", sum(len(p.data.vertices) for p in pieces))

select(weld, arm, active=arm)
bpy.ops.object.parent_set(type="ARMATURE_AUTO")
select(weld, active=weld)
bpy.ops.object.mode_set(mode="WEIGHT_PAINT")
bpy.ops.object.vertex_group_limit_total(group_select_mode="ALL", limit=4)
bpy.ops.object.vertex_group_smooth(group_select_mode="ALL", factor=0.5, repeat=1, expand=0.0)
bpy.ops.object.vertex_group_limit_total(group_select_mode="ALL", limit=4)
bpy.ops.object.vertex_group_normalize_all(lock_active=False)
bpy.ops.object.mode_set(mode="OBJECT")

good = [v for v in weld.data.vertices if sum(g.weight for g in v.groups) > 0.001]
tree = kdtree.KDTree(len(good))
for v in good:
    tree.insert(v.co, v.index)
tree.balance()
names = {g.index: g.name for g in weld.vertex_groups}
for p in pieces:
    p.vertex_groups.clear()
    for n in names.values():
        p.vertex_groups.new(name=n)
    for v in p.data.vertices:
        _, wi, dist = tree.find(v.co)
        for g in weld.data.vertices[wi].groups:
            if g.weight > 0.001:
                p.vertex_groups[names[g.group]].add([v.index], g.weight, "REPLACE")
bpy.data.objects.remove(weld)
select(arm, *pieces, active=arm)
bpy.ops.export_scene.fbx(
    filepath=out, use_selection=True, object_types={"MESH", "ARMATURE"}, add_leaf_bones=False,
    bake_anim=False, mesh_smooth_type="OFF", path_mode="STRIP", embed_textures=False,
)
print("DONE")
