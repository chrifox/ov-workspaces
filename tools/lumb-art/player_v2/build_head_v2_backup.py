"""Stage 2: replace the body mesh's built-in head with the separate Tripo head pass (own mesh, own 4K material).
Usage: blender -b --python build_head.py -- config.json     (needs the stage 1 output <char>_rigged.blend)
Cuts the body at its narrowest neck, drops the body's old braid, aligns/scales the head bust to the body, morphs the head's neck tube to the body's ring,
keeps the bust's braid, copies skin weights from the old body head (seamless deformation), exports Body + Head meshes."""
import sys, json, os
import numpy as np, bpy, bmesh
from mathutils import Vector, kdtree
cfg = json.load(open(sys.argv[sys.argv.index("--") + 1])); OUT = cfg["out_dir"]; LOG = []
def log(*a):
    s = " ".join(str(x) for x in a); LOG.append(s); print("PV2", s)
def comps(bm):
    seen, out = set(), []
    for v in bm.verts:
        if v.index in seen: continue
        st, c = [v], []; seen.add(v.index)
        while st:
            x = st.pop(); c.append(x.index)
            for e in x.link_edges:
                w = e.other_vert(x)
                if w.index not in seen: seen.add(w.index); st.append(w)
        out.append(c)
    return out
def neck_min(V, xc, zlo, zhi, halfw, nmin=25, tol=0.004):
    """narrowest horizontal cross-section in [zlo, zhi]; centre y comes from the lateral (left/right) points so beard and braid do not bias it"""
    best = None
    for z in np.linspace(zlo, zhi, 80):
        m = (np.abs(V[:, 2] - z) < tol) & (np.abs(V[:, 0] - xc) < halfw)
        if m.sum() < nmin: continue
        p = V[m]; w = np.ptp(p[:, 0])
        if best is None or w < best[1]:
            side = p[np.abs(p[:, 0] - p[:, 0].mean()) > 0.38 * w]
            best = (z, w, side[:, 1].mean() if len(side) else p[:, 1].mean(), p[:, 0].mean())
    return best

bpy.ops.wm.open_mainfile(filepath=os.path.join(OUT, f'{cfg["char"]}_rigged.blend'))
arm = bpy.data.objects["Armature"]; body = bpy.data.objects["Body"]
src_mesh = body.data.copy()                                   # old body incl. head: weight source
bm = bmesh.new(); bm.from_mesh(body.data); bm.verts.ensure_lookup_table()
V = np.array([v.co[:] for v in bm.verts]); H = V[:, 2].max(); cs = comps(bm)
# drop the body's own braid: a narrow component reaching the top of the head
braid = [c for c in cs if V[c][:, 2].max() > 0.97 * H and np.ptp(V[c][:, 0]) < 0.1 * H and len(c) < 4000]
log("body components", len(cs), "braid comps removed", len(braid), [len(c) for c in braid])
main = np.concatenate([c for c in cs if len(c) > 5000]); Vm = V[main]
zb, wb, cy_b, cx_b = neck_min(Vm, 0.0, 0.845 * H, 0.885 * H, 0.075 * H, nmin=80, tol=0.004 * H)
log("body neck min z %.4f (%.3f H) width %.4f centre y %.4f x %.4f" % (zb, zb / H, wb, cy_b, cx_b))

before = set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=cfg["head_fbx"])
new = [o for o in bpy.data.objects if o not in before]
hd = max([o for o in new if o.type == "MESH"], key=lambda o: len(o.data.vertices))
for o in new:
    if o is not hd: bpy.data.objects.remove(o)
bpy.context.view_layer.objects.active = hd; bpy.ops.object.select_all(action="DESELECT"); hd.select_set(True)
bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
hb = bmesh.new(); hb.from_mesh(hd.data); hb.verts.ensure_lookup_table()
U = np.array([v.co[:] for v in hb.verts]); bw = np.ptp(U[:, 0]); bh = np.ptp(U[:, 2]); z0 = U[:, 2].min()
zh, wh, cy_h, cx_h = neck_min(U, 0.0, z0 + 0.22 * bh, z0 + 0.40 * bh, 0.22 * bw, nmin=60, tol=0.006)
log("bust neck min z %.4f width %.4f centre y %.4f x %.4f (bust h %.3f)" % (zh, wh, cy_h, cx_h, bh))
s = (H - zb) / (U[:, 2].max() - zh)                           # neck-min to crown distance matched
log("head scale %.4f  (neck width ratio would be %.3f)" % (s, wb / (wh * s)))
U2 = (U - np.array([cx_h, cy_h, zh])) * s + np.array([cx_b, cy_b, zb])        # aligned bust
cut_b = zb - cfg.get('cut_off', 0.0) * H; cut_h = cut_b; z_hi = cut_b + cfg.get('z_hi', 0.040) * H
# body neck surface as a table of radius-by-angle at successive heights (median per 10 degree bin, so a beard or braid cannot bias it)
NB = 36
def ring(z):
    m = (np.abs(Vm[:, 2] - z) < 0.004 * H) & (np.abs(Vm[:, 0] - cx_b) < 0.05 * H)
    if m.sum() < 30: return None
    q = Vm[m]; w = np.ptp(q[:, 0]); side = q[np.abs(q[:, 0] - q[:, 0].mean()) > 0.38 * w]
    cy = side[:, 1].mean() if len(side) else q[:, 1].mean()          # neck centre at this height (the neck leans, so it moves)
    m = (np.abs(Vm[:, 2] - z) < 0.004 * H) & (np.hypot(Vm[:, 0] - cx_b, Vm[:, 1] - cy) < cfg.get('ring_cap', 0.09) * H)
    p = Vm[m]; th = np.arctan2(p[:, 1] - cy, p[:, 0] - cx_b); r = np.hypot(p[:, 0] - cx_b, p[:, 1] - cy)
    bins = ((th + np.pi) / (2 * np.pi) * NB).astype(int) % NB; out = np.full(NB, np.nan)
    for k in range(NB):
        if (bins == k).sum() >= 2: out[k] = np.median(r[bins == k])
    ok = ~np.isnan(out)
    if ok.sum() < 6: return None
    idx = np.arange(NB); return np.interp(idx, idx[ok], out[ok], period=NB), cy
ZS = np.arange(cut_h - 0.006 * H, cut_b + 0.003 * H, 0.003 * H); TAB = [(z, ring(z)) for z in ZS]; TAB = [(z, r[0], r[1]) for z, r in TAB if r is not None]
log("ring table rows", len(TAB), "of", len(ZS))
def target(th_fn, z):
    z = min(max(z, TAB[0][0]), cut_b); zi = int(np.argmin([abs(z - t[0]) for t in TAB])); r, cy = TAB[zi][1], TAB[zi][2]
    th = th_fn(cy); f = (th + np.pi) / (2 * np.pi) * NB; i0 = int(np.floor(f)) % NB; w = f - np.floor(f); return r[i0] * (1 - w) + r[(i0 + 1) % NB] * w, cy
front_skip = not cfg.get("morph_front", True); moved_n = 0
for i, p in enumerate(U2):
    if p[2] >= z_hi: continue
    T, cy = target(lambda c: np.arctan2(p[1] - c, p[0] - cx_b), p[2]); th = np.arctan2(p[1] - cy, p[0] - cx_b); r = np.hypot(p[0] - cx_b, p[1] - cy)
    if front_skip and abs((th + np.pi / 2 + np.pi) % (2 * np.pi) - np.pi) < np.radians(70): continue
    if p[2] > cut_b and not (0.6 * T < r < 1.15 * T): continue
    t = 1.0 if p[2] <= cut_b else 1.0 - np.clip((p[2] - cut_b) / (z_hi - cut_b), 0, 1); t = t * t * (3 - 2 * t) if p[2] > cut_b else 1.0
    k = 0.99 if p[2] > cut_b else 0.90 + 0.09 * np.clip((p[2] - cut_h) / (cut_b - cut_h + 1e-9), 0, 1); rn = r + t * (k * T - r); U2[i, 0] = cx_b + rn * np.cos(th); U2[i, 1] = cy + rn * np.sin(th); moved_n += 1
log("neck morph: %d head vertices pulled onto the body's neck surface" % moved_n)
# braid hanging behind the neck below the cut (outside the body's back surface) is kept whole; the skin is cut with a clean straight plane
def back_y(z):
    m = (np.abs(Vm[:, 2] - z) < 0.006 * H) & (np.abs(Vm[:, 0]) < 0.03 * H); return Vm[m][:, 1].max() if m.any() else cy_b
braid_set = {i for i, p in enumerate(U2) if p[2] < cut_h + 0.02 * H and abs(p[0]) < 0.05 * H and p[1] > back_y(p[2]) + 0.006 * H}
for i, v in enumerate(hb.verts): v.co = U2[i]
hb2 = bmesh.new(); hb2.from_mesh(hd.data)                      # copy of the (unmoved) bust for the braid pieces; move it identically
hb2.verts.ensure_lookup_table()
for i, v in enumerate(hb2.verts): v.co = U2[i]
bmesh.ops.delete(hb2, geom=[hb2.verts[i] for i in range(len(U2)) if i not in braid_set], context="VERTS")
bmesh.ops.delete(hb, geom=[hb.verts[i] for i in braid_set if U2[i][2] < cut_h], context="VERTS")
bmesh.ops.bisect_plane(hb, geom=list(hb.verts) + list(hb.edges) + list(hb.faces), plane_co=(0, 0, cut_h), plane_no=(0, 0, 1), clear_inner=True, clear_outer=False)
hb.verts.ensure_lookup_table()
# loose bits of the bust's hair that sit behind the neck near the cut poke through the body surface: drop them
junk = [hb.verts[i] for c in comps(hb) if len(c) < 400 and np.mean([hb.verts[i].co[1] for i in c]) > cy_b + 0.01 * H and np.mean([hb.verts[i].co[2] for i in c]) < zb + 0.05 * H for i in c]
log("head: %d loose nape hair vertices dropped" % len(junk))
if junk: bmesh.ops.delete(hb, geom=junk, context="VERTS")
hb.to_mesh(hd.data); hb.free()
bm2 = bpy.data.meshes.new("braid"); hb2.to_mesh(bm2); hb2.free()
br = bpy.data.objects.new("braid", bm2); bpy.context.scene.collection.objects.link(br)
bpy.ops.object.select_all(action="DESELECT"); br.select_set(True); hd.select_set(True); bpy.context.view_layer.objects.active = hd; bpy.ops.object.join()
log("head verts %d (braid pieces kept below the cut: %d verts)" % (len(hd.data.vertices), len(braid_set)))

# cut the body (head + braid + upper neck go)
bmesh.ops.delete(bm, geom=[bm.verts[i] for c in braid for i in c], context="VERTS"); bm.verts.ensure_lookup_table()
geom = list(bm.verts) + list(bm.edges) + list(bm.faces)
bmesh.ops.bisect_plane(bm, geom=geom, plane_co=(0, 0, cut_b), plane_no=(0, 0, 1), clear_outer=True, clear_inner=False)
bm.to_mesh(body.data); bm.free()
bm = bmesh.new(); bm.from_mesh(body.data); bm.verts.ensure_lookup_table()
# drop fragments left floating above/below (tiny components)
bm = bmesh.new(); bm.from_mesh(body.data); bm.verts.ensure_lookup_table()
small = [bm.verts[i] for c in comps(bm) if len(c) < 60 for i in c]
if small: bmesh.ops.delete(bm, geom=small, context="VERTS")
bm.to_mesh(body.data); bm.free()
log("body verts after cut", len(body.data.vertices))
if cfg.get("body_beard_clean"):                       # leftover beard of the old body head (hair-coloured verts under the chin)
    bm = bmesh.new(); bm.from_mesh(body.data); bm.verts.ensure_lookup_table(); uvl = bm.loops.layers.uv.active
    img = next(i for i in bpy.data.images if i.name.startswith(cfg["prefix"] + "_albedo")); W_, H_ = img.size
    buf = np.empty(W_ * H_ * 4, np.float32); img.pixels.foreach_get(buf); buf = buf.reshape(H_, W_, 4); hair = set()
    def lab_hc(rgb):
        a = np.where(rgb > 0.04045, ((rgb + 0.055) / 1.055) ** 2.4, rgb / 12.92)
        xyz = a @ np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]]).T / np.array([0.95047, 1, 1.08883])
        f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116); A = 500 * (f[0] - f[1]); Bb = 200 * (f[1] - f[2]); return np.degrees(np.arctan2(Bb, A)), np.hypot(A, Bb)
    for f in bm.faces:
        for l in f.loops:
            v = l.vert
            if cut_b - 0.08 * H < v.co[2] <= cut_b + 0.002 * H and abs(v.co[0]) < 0.08 * H and v.co[1] < cy_b + 0.01 * H and v.index not in hair:
                u = l[uvl].uv; hu, ch = lab_hc(buf[int((u[1] % 1) * (H_ - 1)), int((u[0] % 1) * (W_ - 1))][:3])
                if hu > cfg.get("hair_hue", 63) and ch > 14: hair.add(v.index)
    hair_uv = []
    for f in bm.faces:
        for l in f.loops:
            if l.vert.index in hair: hair_uv.append(list(l[uvl].uv))
    log("body beard remnant uv samples (recoloured to skin in the texture, geometry kept):", len(hair_uv)); bm.free()
def first_uv(me, vi):
    uvd = me.uv_layers.active.data
    for l in me.loops:
        if l.vertex_index == vi: return list(uvd[l.index].uv)
# one shared cut plane: snap every head ring vertex onto the nearest body ring vertex so the two meshes meet with zero gap
bring = [v for v in body.data.vertices if abs(v.co[2] - cut_b) < 1e-5 and first_uv(body.data, v.index) is not None]; hring = [v for v in hd.data.vertices if abs(v.co[2] - cut_b) < 1e-5]
rt = kdtree.KDTree(len(bring))
for i, v in enumerate(bring): rt.insert(v.co, i)
rt.balance()
pairs = []; snapped = 0
for v in hring:
    co, bi, dist = rt.find(v.co)
    if dist < 0.02 * H and first_uv(hd.data, v.index) is not None:
        pairs.append(first_uv(hd.data, v.index) + first_uv(body.data, bring[bi].index)); v.co = bring[bi].co.copy(); snapped += 1
log("seam: %d head ring verts (of %d) snapped onto %d body ring verts" % (snapped, len(hring), len(bring)))

# skin the head: copy weights from the old body surface (seamless with the neck below)
tree = kdtree.KDTree(len(src_mesh.vertices))
for i, v in enumerate(src_mesh.vertices): tree.insert(v.co, i)
tree.balance(); names = {g.index: g.name for g in body.vertex_groups}
bpy.ops.object.select_all(action="DESELECT"); hd.select_set(True); arm.select_set(True); bpy.context.view_layer.objects.active = arm
bpy.ops.object.parent_set(type="ARMATURE_NAME")
for b in arm.data.bones:
    if b.name not in hd.vertex_groups: hd.vertex_groups.new(name=b.name)
for v in hd.data.vertices:
    acc = {}
    for _, idx, dist in tree.find_n(v.co, 6):
        wgt = 1.0 / (dist + 0.002) ** 2
        for g in src_mesh.vertices[idx].groups: acc[names[g.group]] = acc.get(names[g.group], 0) + g.weight * wgt
    tot = sum(acc.values()) or 1.0
    for n, w in sorted(acc.items(), key=lambda kv: -kv[1])[:4]: hd.vertex_groups[n].add([v.index], w / tot, "REPLACE")
bpy.context.view_layer.objects.active = hd; bpy.ops.object.mode_set(mode="WEIGHT_PAINT")
bpy.ops.object.vertex_group_limit_total(group_select_mode="ALL", limit=4); bpy.ops.object.vertex_group_normalize_all(lock_active=False)
bpy.ops.object.mode_set(mode="OBJECT")
bpy.data.meshes.remove(src_mesh)

# materials
def mk(name, prefix):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    def tex(k, cs):
        n = nt.nodes.new("ShaderNodeTexImage"); n.image = bpy.data.images.load(os.path.join(cfg["textures"], f"{prefix}_{k}.png")); n.image.colorspace_settings.name = cs; return n
    a, nn, mk_ = tex("albedo", "sRGB"), tex("normal", "Non-Color"), tex("mask", "Non-Color"); nm = nt.nodes.new("ShaderNodeNormalMap"); inv = nt.nodes.new("ShaderNodeInvert")
    nt.links.new(a.outputs[0], b.inputs["Base Color"]); nt.links.new(nn.outputs[0], nm.inputs["Color"]); nt.links.new(nm.outputs[0], b.inputs["Normal"])
    nt.links.new(mk_.outputs["Alpha"], inv.inputs["Color"]); nt.links.new(inv.outputs[0], b.inputs["Roughness"]); return m
hd.name = "Head"; hd.data.name = "Head"; hd.data.materials.clear(); hd.data.materials.append(mk(cfg["head_mat_name"], cfg["prefix"] + "_head"))
# seam UV samples for tone matching
json.dump({"pairs": pairs, "hair_uv": hair_uv if cfg.get("body_beard_clean") else []}, open(os.path.join(OUT, f'{cfg["char"]}_seam_uv.json'), "w"))
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, f'{cfg["char"]}_rigged_head.blend'))
bpy.ops.object.select_all(action="DESELECT"); arm.select_set(True); body.select_set(True); hd.select_set(True)
bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, cfg["fbx_name"]), use_selection=True, object_types={"MESH", "ARMATURE"}, add_leaf_bones=False,
                         bake_anim=False, mesh_smooth_type="FACE", path_mode="STRIP", embed_textures=False)
open(os.path.join(OUT, f'{cfg["char"]}_build_head.log'), "w").write("\n".join(LOG)); print("PV2 DONE")
