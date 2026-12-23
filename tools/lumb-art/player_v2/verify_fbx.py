"""Offline checks mirroring Lumb.Player.Tests.PlayerModelRigTests plus skinning sanity. Usage: blender -b --python verify_fbx.py -- file.fbx"""
import sys, bpy
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=sys.argv[-1])
arm = next(o for o in bpy.data.objects if o.type == "ARMATURE"); meshes = [o for o in bpy.data.objects if o.type == "MESH"]
names = [b.name for b in arm.data.bones if b.name.startswith("mixamorig:")]
req = ["Hips","Spine","Spine1","Spine2","Neck","Head","LeftArm","LeftForeArm","LeftHand","RightArm","RightForeArm","RightHand","LeftUpLeg","LeftLeg","LeftFoot","RightUpLeg","RightLeg","RightFoot","LeftHandThumb4","RightHandThumb4"]
print("VERIFY bones", len(names), "== 67:", len(names) == 67," required present:", all("mixamorig:" + r in names for r in req))
for o in meshes:
    mx = max(len([g for g in v.groups if g.weight > 1e-4]) for v in o.data.vertices)
    bad = sum(1 for v in o.data.vertices if abs(sum(g.weight for g in v.groups) - 1) > 0.02)
    print("VERIFY mesh", o.name, "tris", sum(len(p.vertices) - 2 for p in o.data.polygons), "mats", [m.name for m in o.data.materials], "max influences", mx, "verts not summing to 1:", bad, "uv layers", len(o.data.uv_layers))
# --- seam checks (single joined mesh, 2 slots)
import numpy as np
from mathutils import kdtree
o = next(m for m in meshes if "_Mesh" in m.name); me = o.data; print("VERIFY objects: meshes", len(meshes), "armatures", len([x for x in bpy.data.objects if x.type == "ARMATURE"]), "slots", [m.name for m in me.materials], "custom normals", me.has_custom_normals)
mi = np.array([p.material_index for p in me.polygons]); hv = set(); bv = set()
for p in me.polygons: (hv if p.material_index == 1 else bv).update(p.vertices)
shared = hv & bv; V = np.array([v.co[:] for v in me.vertices]); hz = V[list(hv)][:, 2].min()
ring = [i for i in hv if abs(V[i][2] - hz) < 1e-4]; kd = kdtree.KDTree(len(bv)); bl = list(bv)
for k, i in enumerate(bl): kd.insert(me.vertices[i].co, k)
kd.balance(); gn = {g.index: g.name for g in o.vertex_groups}
def wd(i): return {gn[g.group]: g.weight for g in me.vertices[i].groups}
diffs = []; gaps = []
for i in ring:
    co, k, d = kd.find(me.vertices[i].co); gaps.append(d); a, b = wd(i), wd(bl[k]); diffs.append(sum(abs(a.get(n, 0) - b.get(n, 0)) for n in set(a) | set(b)))
print("VERIFY seam: head ring verts", len(ring), "nearest-body-vertex gap median %.5f max %.5f" % (np.median(gaps), max(gaps)), "| weight L1 diff to nearest body ring vertex median %.3f p90 %.3f" % (np.median(diffs), np.percentile(diffs, 90)))
deg = sum(1 for p in me.polygons if len(p.vertices) == 3 and np.linalg.norm(np.cross(V[p.vertices[1]] - V[p.vertices[0]], V[p.vertices[2]] - V[p.vertices[0]])) < 1e-10)
print("VERIFY zero-area tris:", deg, "of", len(me.polygons))
