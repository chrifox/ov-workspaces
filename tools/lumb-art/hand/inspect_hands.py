import bpy, sys, json, re
from mathutils import Vector

path = sys.argv[sys.argv.index("--") + 1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=path)
arms = [o for o in bpy.data.objects if o.type == "ARMATURE"]
meshes = [o for o in bpy.data.objects if o.type == "MESH"]
print("ARMATURES", [a.name for a in arms])
print("MESHES", [(m.name, len(m.data.vertices)) for m in meshes])
arm = arms[0]
FINGERS = ["thumb", "index", "middle", "ring", "pinky"]


def finger_of(name):
    n = name.lower()
    for f in FINGERS:
        if f in n or (f == "pinky" and "little" in n):
            return f
    return None


def side_of(name):
    n = name.lower()
    if "left" in n or n.endswith("_l") or ".l" in n:
        return "left"
    if "right" in n or n.endswith("_r") or ".r" in n:
        return "right"
    return None


chains = {}
for b in arm.data.bones:
    f, s = finger_of(b.name), side_of(b.name)
    if f and s and not b.name.lower().endswith("end"):
        chains.setdefault((s, f), []).append(b)
for k in chains:
    chains[k].sort(key=lambda b: len(b.parent_recursive))
report = {}


def dist_to_segment(p, a, b):
    ab = b - a
    t = max(0.0, min(1.0, (p - a).dot(ab) / max(ab.length_squared, 1e-12)))
    return (p - (a + ab * t)).length


for (s, f), bones in sorted(chains.items()):
    names = [b.name for b in bones]
    head = arm.matrix_world @ bones[0].head_local
    tail = arm.matrix_world @ bones[-1].tail_local
    sums, count = Vector((0, 0, 0)), 0
    for m in meshes:
        idx = {g.index: g.name for g in m.vertex_groups}
        for v in m.data.vertices:
            if not v.groups:
                continue
            top = max(v.groups, key=lambda g: g.weight)
            if idx.get(top.group) in names:
                sums += m.matrix_world @ v.co
                count += 1
    if count == 0:
        report[s + "_" + f] = {"bones": names, "verts": 0}
        continue
    c = sums / count
    report[s + "_" + f] = {"bones": names, "verts": count, "centroid_dist_mm": round(dist_to_segment(c, head, tail) * 1000, 2),
                           "length_mm": round((tail - head).length * 1000, 1)}
total = [r["centroid_dist_mm"] for r in report.values() if "centroid_dist_mm" in r]
print("REPORT", json.dumps(report))
print("MEAN_CENTROID_DIST_MM", round(sum(total) / max(1, len(total)), 2))
print("HAND_BONES", [b.name for b in arm.data.bones if "hand" in b.name.lower() and not finger_of(b.name)])
print("EXTRA_PARENT", [(b.name, b.parent.name if b.parent else None) for b in arm.data.bones if finger_of(b.name)][:6])
