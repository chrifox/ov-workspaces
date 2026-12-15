"""Fit the existing 65-bone mixamorig skeleton to a new Tripo body mesh, skin it, export a Unity-ready FBX.
Usage: blender -b --python build_body.py -- config.json
Config keys: char, old_fbx, new_fbx, target_h (Blender units: metres / Unity globalScale), out_dir, mat_name, textures (dir with <prefix>_albedo/normal/mask.png), prefix
Steps: orient and scale mesh -> measure silhouette landmarks on old and new -> warp the old armature onto the new proportions ->
snap joints to mesh cross-section centres -> automatic weights -> limit 4 / smooth / normalise -> export."""
import sys, json, os, math
import numpy as np, bpy
from mathutils import Vector

cfg = json.load(open(sys.argv[sys.argv.index("--") + 1]))
OUT = cfg["out_dir"]; os.makedirs(OUT, exist_ok=True)
LOG = []
def log(*a):
    s = " ".join(str(x) for x in a); LOG.append(s); print("PV2", s)

def mesh_world(objs):
    V, F, off = [], [], 0
    for o in objs:
        M = np.array(o.matrix_world); co = np.array([v.co[:] for v in o.data.vertices])
        V.append(co @ M[:3, :3].T + M[:3, 3])
        o.data.calc_loop_triangles()
        F.append(np.array([t.vertices[:] for t in o.data.loop_triangles]) + off); off += len(co)
    return np.concatenate(V), np.concatenate(F)

def silhouette(V, F, xc, zmin, H, ppu):
    """front (XZ) silhouette as a bool image, triangles filled with numpy barycentric tests"""
    W, Hh = int(1.3 * H * ppu), int(1.15 * H * ppu)
    img = np.zeros((Hh, W), bool)
    px = (V[:, 0] - xc + 0.65 * H) * ppu; py = Hh - (V[:, 2] - zmin + 0.05 * H) * ppu
    for t in F:
        xs, ys = px[t], py[t]
        x0, x1 = max(int(xs.min()), 0), min(int(xs.max()) + 1, W - 1); y0, y1 = max(int(ys.min()), 0), min(int(ys.max()) + 1, Hh - 1)
        if x1 < x0 or y1 < y0: continue
        gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + .5, np.arange(y0, y1 + 1) + .5)
        d = (ys[1] - ys[2]) * (xs[0] - xs[2]) + (xs[2] - xs[1]) * (ys[0] - ys[2])
        if abs(d) < 1e-9:
            img[y0:y1 + 1, x0:x1 + 1] |= False; continue
        a = ((ys[1] - ys[2]) * (gx - xs[2]) + (xs[2] - xs[1]) * (gy - ys[2])) / d
        b = ((ys[2] - ys[0]) * (gx - xs[2]) + (xs[0] - xs[2]) * (gy - ys[2])) / d
        img[y0:y1 + 1, x0:x1 + 1] |= (a >= -.02) & (b >= -.02) & (1 - a - b >= -.02)
    return img

def landmarks(V, F, name):
    mn, mx = V.min(0), V.max(0); H = mx[2] - mn[2]; xc = (mn[0] + mx[0]) / 2; ppu = 900 / H
    S = silhouette(V, F, xc, mn[2], H, ppu); Hh, W = S.shape
    ztoRow = lambda z: int(Hh - (z - mn[2] + 0.05 * H) * ppu)
    rowToZ = lambda r: mn[2] - 0.05 * H + (Hh - r) / ppu
    xtoCol = lambda x: int((x - xc + 0.65 * H) * ppu)
    cb = slice(xtoCol(xc - 0.012 * H), xtoCol(xc + 0.012 * H))
    r = ztoRow(0.55 * H + mn[2]); empty = 0
    while r < Hh:                                   # walk down the centre line until the gap between the legs opens
        empty = empty + 1 if not S[r, cb].any() else 0
        if empty >= 4: break
        r += 1
    z_crotch = rowToZ(r - 3)
    # arm centre line: silhouette rows at x = +-0.35H
    zs = []
    for sgn in (-1, 1):
        col = xtoCol(xc + sgn * 0.36 * H); rows = np.where(S[:, col])[0]
        zs.append(rowToZ(rows.mean()))
    z_arm = float(np.mean(zs))
    # torso half width just under the arm line
    row = ztoRow(z_arm - 0.075 * H); cols = np.where(S[row, xtoCol(xc - 0.25 * H):xtoCol(xc + 0.25 * H)])[0]
    hw = (cols.max() - cols.min()) / 2 / ppu
    f = V[V[:, 2] < mn[2] + 0.04 * H]
    lm = dict(H=H, zmin=mn[2], xc=xc, tip=(mx[0] - mn[0]) / 2, z_crotch=z_crotch, z_arm=z_arm, hw=hw,
              toe_y=f[:, 1].min(), heel_y=f[:, 1].max(), yc=V[(V[:, 2] > mn[2] + .5 * H) & (V[:, 2] < mn[2] + .7 * H)][:, 1].mean())
    log(name, {k: round(float(v), 4) for k, v in lm.items()})
    return lm

# ---------------------------------------------------------------- import old rig + new mesh
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=cfg["old_fbx"])
arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
old_meshes = [o for o in bpy.data.objects if o.type == "MESH"]
Vo, Fo = mesh_world(old_meshes); lo = landmarks(Vo, Fo, "old")
vg_names = {}                                        # per old vertex: list of (bone name, weight), in the same global order as Vo
OW = []
for o in old_meshes:
    names = {g.index: g.name for g in o.vertex_groups}
    for v in o.data.vertices: OW.append([(names[g.group], g.weight) for g in v.groups if g.weight > 1e-4])
before = set(bpy.data.objects)
bpy.ops.import_scene.fbx(filepath=cfg["new_fbx"])
new = [o for o in bpy.data.objects if o not in before and o.type == "MESH"][0]
for o in [o for o in bpy.data.objects if o not in before and o.type != "MESH"]: bpy.data.objects.remove(o)
for o in old_meshes: bpy.data.objects.remove(o)

# orient / scale / centre the new mesh: height -> target, feet on z=0, arm span centred on x=0
bpy.context.view_layer.objects.active = new
Vn, _ = mesh_world([new]); s = cfg["target_h"] / (Vn[:, 2].max() - Vn[:, 2].min())
new.scale = (s, s, s); bpy.ops.object.select_all(action="DESELECT"); new.select_set(True)
bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
Vn, Fn = mesh_world([new]); new.location = (-(Vn[:, 0].min() + Vn[:, 0].max()) / 2, 0, -Vn[:, 2].min())
bpy.ops.object.transform_apply(location=True, rotation=False, scale=False)
Vn, Fn = mesh_world([new]); ln = landmarks(Vn, Fn, "new")
new.name = "Body"; new.data.name = "Body"

# ---------------------------------------------------------------- warp the armature
bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode="EDIT")
eb = arm.data.edit_bones
orig = {b.name: (np.array(b.head[:]), np.array(b.tail[:])) for b in eb}
orig_rot = {b.name: b.matrix.to_3x3().normalized() for b in eb}
sh_old = orig["mixamorig:LeftArm"][0][0] - lo["xc"]; sh_new = sh_old * ln["hw"] / lo["hw"]
zk_o = [lo["zmin"], lo["z_crotch"], lo["z_arm"], lo["zmin"] + lo["H"]]; zk_n = [ln["zmin"], ln["z_crotch"], ln["z_arm"], ln["zmin"] + ln["H"]]
xk_o = [0, sh_old, lo["tip"]]; xk_n = [0, sh_new, ln["tip"]]
def lin(v, ko, kn):
    return float(np.interp(v, ko, kn)) if ko[0] <= v <= ko[-1] else kn[-1] + (v - ko[-1]) * (kn[-1] - kn[-2]) / (ko[-1] - ko[-2])
def warp(p, name):
    x, y, z = p; sg = 1 if x - lo["xc"] >= 0 else -1
    nx = ln["xc"] + sg * lin(abs(x - lo["xc"]), xk_o, xk_n)
    nz = lin(z, zk_o, zk_n)
    if "Foot" in name or "Toe" in name:
        ny = ln["heel_y"] - (lo["heel_y"] - y) * (ln["heel_y"] - ln["toe_y"]) / (lo["heel_y"] - lo["toe_y"])
    else: ny = y - lo["yc"] + ln["yc"]
    return np.array([nx, ny, nz])
for b in eb:
    h, t = orig[b.name]; b.head = warp(h, b.name); b.tail = warp(t, b.name)
warped_head = {b.name: np.array(b.head[:]) for b in eb}
log("warped armature onto new proportions; shoulder x old %.3f new %.3f" % (sh_old, sh_new))

# ---------------------------------------------------------------- snap joints to cross-section centres
H = ln["H"]; xc = ln["xc"]
def slab(axis, c, tol, extra=None):
    m = np.abs(Vn[:, axis] - c) < tol
    return m if extra is None else m & extra
moved = {}
def snap(name, newpos):
    b = eb[name]; old = np.array(b.head[:]); b.head = newpos; moved[name] = np.array(newpos) - old
for side, sg in (("Left", 1), ("Right", -1)):
    same = (Vn[:, 0] - xc) * sg > 0
    for jn in ("UpLeg", "Leg", "Foot"):
        n = f"mixamorig:{side}{jn}"; p = np.array(eb[n].head[:])
        m = slab(2, p[2], 0.015 * H, same & (np.abs(Vn[:, 0] - p[0]) < 0.09 * H))
        if m.sum() > 8: c = Vn[m].mean(0); snap(n, [c[0], c[1], p[2]])
    for jn, off in (("Arm", 0.045 * H), ("ForeArm", 0), ("Hand", 0)):
        n = f"mixamorig:{side}{jn}"; p = np.array(eb[n].head[:]); px = p[0] + sg * off
        m = slab(0, px, 0.012 * H, same & (np.abs(Vn[:, 2] - p[2]) < 0.06 * H))
        if m.sum() > 8: c = Vn[m].mean(0); snap(n, [p[0], c[1], c[2]])
for jn, tw in (("Hips", .08), ("Spine", .08), ("Spine1", .08), ("Spine2", .08), ("Neck", .045), ("Head", .06)):
    n = f"mixamorig:{jn}"; p = np.array(eb[n].head[:])
    m = slab(2, p[2], 0.015 * H, np.abs(Vn[:, 0] - xc) < tw * H)
    if m.sum() > 8: snap(n, [xc, Vn[m][:, 1].mean(), p[2]])
for side in ("Left", "Right"):                      # fingers follow the wrist
    d = moved.get(f"mixamorig:{side}Hand", np.zeros(3))
    for b in eb:
        if b.name.startswith(f"mixamorig:{side}Hand") and b.name != f"mixamorig:{side}Hand":
            b.head = np.array(b.head[:]) + d; b.tail = np.array(b.tail[:]) + d
for b in eb:                                         # keep chains joined: a parent's tail follows its (single) child's head
    kids = [c for c in b.children if np.linalg.norm(orig[c.name][0] - orig[b.name][1]) < 1e-4]
    if len(kids) >= 1: b.tail = kids[0].head
# restore the original Mixamo rest axes/roll (tail-to-child retargeting rotated them); keep new head + length
import mathutils
for b in eb: b.use_connect = False
for b in eb:
    h = mathutils.Vector(b.head); L = max(b.length, 1e-4)
    b.matrix = mathutils.Matrix.Translation(h) @ orig_rot[b.name].to_4x4()
    b.length = L
eb_final = {b.name: tuple(b.head[:]) for b in eb}
bpy.ops.object.mode_set(mode="OBJECT")
log("snapped", len(moved), "joints; max shift %.4f" % max(np.linalg.norm(v) for v in moved.values()))

# ---------------------------------------------------------------- material (names must match the Unity material the FBX meta references)
for m in list(bpy.data.materials): bpy.data.materials.remove(m)   # drop the old model's materials so the new one keeps the exact name Unity maps
mat = bpy.data.materials.new(cfg["mat_name"]); mat.use_nodes = True; nt = mat.node_tree; bsdf = nt.nodes["Principled BSDF"]
def tex(name, cs):
    n = nt.nodes.new("ShaderNodeTexImage"); n.image = bpy.data.images.load(os.path.join(cfg["textures"], f'{cfg["prefix"]}_{name}.png'))
    n.image.colorspace_settings.name = cs; return n
a, nn, mk = tex("albedo", "sRGB"), tex("normal", "Non-Color"), tex("mask", "Non-Color")
nm = nt.nodes.new("ShaderNodeNormalMap"); inv = nt.nodes.new("ShaderNodeInvert")
nt.links.new(a.outputs[0], bsdf.inputs["Base Color"]); nt.links.new(nn.outputs[0], nm.inputs["Color"]); nt.links.new(nm.outputs[0], bsdf.inputs["Normal"])
nt.links.new(mk.outputs["Alpha"], inv.inputs["Color"]); nt.links.new(inv.outputs[0], bsdf.inputs["Roughness"])
new.data.materials.clear(); new.data.materials.append(mat)

# ---------------------------------------------------------------- skin: carry the old model's weights across.
# Bone heat weighting fails on this Tripo mesh (not manifold), so: warp the OLD mesh onto the new proportions with the same map
# plus a skinned displacement field (each old vertex follows its bones' snap shifts), then copy weights from the nearest old vertices.
from mathutils import kdtree
snap_d = {n: np.array(eb_final[n]) - warped_head[n] for n in warped_head}
Vw = np.array([warp(v, "") for v in Vo])
for i, ws in enumerate(OW):
    tot = sum(w for _, w in ws) or 1.0
    Vw[i] += sum(w * snap_d.get(n, np.zeros(3)) for n, w in ws) / tot
tree = kdtree.KDTree(len(Vw))
for i, v in enumerate(Vw): tree.insert(Vector(v), i)
tree.balance()
bpy.ops.object.select_all(action="DESELECT"); new.select_set(True); arm.select_set(True); bpy.context.view_layer.objects.active = arm
bpy.ops.object.parent_set(type="ARMATURE_NAME")
for bone in arm.data.bones:
    if bone.name not in new.vertex_groups: new.vertex_groups.new(name=bone.name)
K = 6
for v in new.data.vertices:
    near = tree.find_n(v.co, K); acc = {}
    for _, idx, dist in near:
        wgt = 1.0 / (dist + 0.002) ** 2
        for n, w in OW[idx]: acc[n] = acc.get(n, 0) + w * wgt
    tot = sum(acc.values()) or 1.0
    for n, w in sorted(acc.items(), key=lambda kv: -kv[1])[:4]:
        if w / tot > 0.01: new.vertex_groups[n].add([v.index], w / tot, "REPLACE")
bpy.context.view_layer.objects.active = new
bpy.ops.object.mode_set(mode="WEIGHT_PAINT")
bpy.ops.object.vertex_group_smooth(group_select_mode="ALL", factor=0.5, repeat=2, expand=0.0)
bpy.ops.object.vertex_group_limit_total(group_select_mode="ALL", limit=4)
bpy.ops.object.vertex_group_normalize_all(lock_active=False)
bpy.ops.object.mode_set(mode="OBJECT")
unw = sum(1 for v in new.data.vertices if sum(g.weight for g in v.groups) < 0.5)
log("vertices %d  tris %d  unweighted(<0.5) %d" % (len(new.data.vertices), sum(len(p.vertices) - 2 for p in new.data.polygons), unw))
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, f'{cfg["char"]}_rigged.blend'))
bpy.ops.object.select_all(action="DESELECT"); arm.select_set(True); new.select_set(True)
bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, cfg["fbx_name"]), use_selection=True, object_types={"MESH", "ARMATURE"}, add_leaf_bones=False,
                         bake_anim=False, mesh_smooth_type="FACE", path_mode="STRIP", embed_textures=False)
open(os.path.join(OUT, f'{cfg["char"]}_build.log'), "w").write("\n".join(LOG))
print("PV2 DONE")
