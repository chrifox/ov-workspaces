import bpy, sys

a, b = sys.argv[sys.argv.index("--") + 1:][:2]


def dominant(path):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=path)
    mesh = [o for o in bpy.data.objects if o.type == "MESH"][0]
    names = {g.index: g.name for g in mesh.vertex_groups}
    return {v.index: names[max(v.groups, key=lambda g: g.weight).group] for v in mesh.data.vertices if v.groups}


da, db = dominant(a), dominant(b)
for side in ("Left", "Right"):
    hand = "mixamorig:%sHand" % side
    moved = [i for i, n in da.items() if n.startswith(hand) and n != hand and db.get(i) == hand]
    print("RELEASED", side, len(moved))
