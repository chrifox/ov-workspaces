import bpy, bmesh, sys
from mathutils import Vector
src, dst = sys.argv[-2], sys.argv[-1]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=src)
o = [x for x in bpy.data.objects if x.type == 'MESH'][0]
print("MATS", [m.name for m in o.data.materials], "OBJ", o.name, tuple(o.rotation_euler), tuple(o.scale))
bm = bmesh.new(); bm.from_mesh(o.data)
bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
before = len(bm.faces)
bnd = [e for e in bm.edges if e.is_boundary]
bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=1e-6)
for _ in range(3):
    bad = [e for e in bm.edges if not e.is_manifold and not e.is_boundary]
    badv = set(v for e in bm.edges if e.is_boundary for v in e.verts if sum(1 for x in v.link_edges if x.is_boundary) > 2)
    fs = set(f for e in bad for f in e.link_faces) | set(f for v in badv for f in v.link_faces)
    if not fs: break
    bmesh.ops.delete(bm, geom=list(fs), context='FACES')
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_edges], context='VERTS')
bnd = [e for e in bm.edges if e.is_boundary]
print("BND", len(bnd), "verts_deg>2", sum(1 for v in set(v for e in bnd for v in e.verts) if sum(1 for e in v.link_edges if e.is_boundary) != 2))
res = bmesh.ops.triangle_fill(bm, edges=bnd, use_beauty=True)
new = [f for f in res['geom'] if isinstance(f, bmesh.types.BMFace)]
if not new:
    res = bmesh.ops.holes_fill(bm, edges=bnd, sides=0); new = list(res['faces'])
print("NEWFACES", len(new))
uv = bm.loops.layers.uv.active
for f in new:
    ring = set(v for fv in f.verts for v in [fv])
    uvs = []
    for v in f.verts:
        for l in v.link_loops:
            if l.face not in new: uvs.append(l[uv].uv.copy())
    c = sum(uvs, Vector((0, 0))) / max(len(uvs), 1)
    for l in f.loops: l[uv].uv = c
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
nm = [e for e in bm.edges if not e.is_manifold]
print("FIXED added_faces", len(bm.faces) - before, "remaining_nonmanifold", len(nm))
bm.to_mesh(o.data); bm.free()
bpy.ops.object.select_all(action='SELECT')
bpy.ops.export_scene.fbx(filepath=dst, use_selection=True, object_types={'MESH'}, apply_scale_options='FBX_SCALE_ALL', axis_forward='-Z', axis_up='Y', path_mode='STRIP')
