import bpy, sys, math
from mathutils import Matrix

args = sys.argv[sys.argv.index("--") + 1:]
side = args[1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=args[0])
arm = [o for o in bpy.data.objects if o.type == "ARMATURE"][0]
mesh = [o for o in bpy.data.objects if o.type == "MESH" and o.data.vertices][0]
names = {g.index: g.name for g in mesh.vertex_groups}
hand = "mixamorig:%sHand" % side
head = lambda n: arm.matrix_world @ arm.data.bones[n].head_local
h = head(hand)
fwd = (head(hand + "Middle1") - h).normalized()
across = head(hand + "Pinky1") - head(hand + "Index1")
across = (across - fwd * across.dot(fwd)).normalized()
sign = 1 if side == "Left" else -1
bpy.context.view_layer.objects.active = arm
bpy.ops.object.mode_set(mode="POSE")
for finger in ("Index", "Middle", "Ring", "Pinky"):
    for i in (1, 2, 3):
        pb = arm.pose.bones["%s%s%d" % (hand, finger, i)]
        axis = (arm.matrix_world.inverted().to_3x3() @ across) * sign
        rot = Matrix.Translation(pb.head) @ Matrix.Rotation(math.radians(55), 4, axis) @ Matrix.Translation(-pb.head)
        pb.matrix = rot @ pb.matrix
        bpy.context.view_layer.update()
bpy.ops.object.mode_set(mode="OBJECT")
dg = bpy.context.evaluated_depsgraph_get()
ev = mesh.evaluated_get(dg).to_mesh()
knuckle = max((head(hand + f + "1") - h).dot(fwd) for f in ("Index", "Middle", "Ring", "Pinky"))
rows = []
for v, e in zip(mesh.data.vertices, ev.vertices):
    p = mesh.matrix_world @ e.co
    if (p - h).length > 0.2:
        continue
    reach = (p - h).dot(fwd)
    if reach > knuckle + 0.012:
        w = sorted(((names[g.group].replace("mixamorig:", ""), round(g.weight, 2)) for g in v.groups), key=lambda x: -x[1])[:3]
        rows.append((round((reach - knuckle) * 1000, 1), v.index, w))
rows.sort(reverse=True)
print("SPIKES", side, len(rows))
for r in rows[:12]:
    print("SPIKE", r)
