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
# straighten the body's neck column: smooth backward bend of the upper spine/neck (falloff into trapezius), bones follow; head stays at pitch 0
sh_y = float((arm.matrix_world @ arm.data.bones["mixamorig:LeftArm"].head_local)[1]); zmax = U2[:, 2].max()
crn = (U2[:, 2] > zb + 0.45 * (zmax - zb)) & (np.abs(U2[:, 0] - cx_b) < 0.1 * H)
d_need = sh_y + cfg.get("head_dy", 0.0) * H - U2[crn, 1].mean(); d_back = float(np.clip(d_need, 0.0, cfg.get("neck_back_max", 0.07)))
z_lo = zb - cfg.get("neck_span", 0.22) * H
def sm(t): t = np.clip(t, 0, 1); return t * t * (3 - 2 * t)
def bend(x, z):
    f = sm((z - z_lo) / (zb - z_lo)); lat = np.where(z >= zb, 1.0, 1.0 - sm((np.abs(x - cx_b) - 0.05) / 0.08)); return d_back * f * lat
log("neck straighten: need %.4f, applying %.4f backward over z %.3f..%.3f; cranium centre y %.4f vs shoulder joint y %.4f" % (d_need, d_back, z_lo, zb, U2[crn, 1].mean(), sh_y))
if d_back > 0:
    for me_ in (body.data, src_mesh):
        for v in me_.vertices: v.co[1] += float(bend(v.co[0], v.co[2]))
    V[:, 1] += bend(V[:, 0], V[:, 2]); Vm = V[main]; cy_b = cy_b + d_back; U2[:, 1] += d_back
    for i, v in enumerate(bm.verts): v.co = Vector(V[i].tolist())
    bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode="EDIT")
    for b_ in arm.data.edit_bones:
        L_ = max(b_.length, 1e-4); h_ = np.array(b_.head[:]); nh = Vector((h_[0], h_[1] + float(bend(h_[0], h_[2])), h_[2])); R_ = b_.matrix.to_3x3()
        b_.matrix = __import__("mathutils").Matrix.Translation(nh) @ R_.to_4x4(); b_.length = L_
    bpy.ops.object.mode_set(mode="OBJECT")
# align the head over the body's neck column: pitch about the neck pivot so the cranium centre (ear-canal height) sits over the shoulder joint
tgt = sh_y + cfg.get("head_dy", 0.0) * H
def pitched(th):
    c, s_ = np.cos(th), np.sin(th); return cy_b + (U2[crn, 1] - cy_b) * c - (U2[crn, 2] - zb) * s_
ths = np.radians(np.linspace(-cfg.get("max_pitch", 15), cfg.get("max_pitch", 15), 121)); th_best = ths[int(np.argmin([abs(pitched(t).mean() - tgt) for t in ths]))]
log("head pitch %.2f deg: cranium centre y %.4f -> %.4f (shoulder joint y %.4f)" % (np.degrees(th_best), U2[crn, 1].mean(), pitched(th_best).mean(), sh_y))
c, s_ = np.cos(th_best), np.sin(th_best); y_, z_ = U2[:, 1] - cy_b, U2[:, 2] - zb
U2[:, 1] = cy_b + y_ * c - z_ * s_; U2[:, 2] = zb + y_ * s_ + z_ * c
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
    k = 1.0 if p[2] > cut_b else 0.90 + 0.09 * np.clip((p[2] - cut_h) / (cut_b - cut_h + 1e-9), 0, 1); rn = r + t * (k * T - r); U2[i, 0] = cx_b + rn * np.cos(th); U2[i, 1] = cy + rn * np.sin(th); moved_n += 1
log("neck morph: %d head vertices pulled onto the body's neck surface" % moved_n)
# braid hanging behind the neck below the cut (outside the body's back surface) is kept whole; the skin is cut with a clean straight plane
def back_y(z):
    m = (np.abs(Vm[:, 2] - z) < 0.006 * H) & (np.abs(Vm[:, 0]) < 0.03 * H); return Vm[m][:, 1].max() if m.any() else cy_b
braid_set = {i for i, p in enumerate(U2) if p[2] < cut_h + 0.02 * H and abs(p[0]) < 0.05 * H and p[1] > back_y(p[2]) + 0.006 * H}
if cfg.get("keep_beard"):
    me_ = hd.data; nl = len(me_.loops); li = np.empty(nl, np.int32); me_.loops.foreach_get("vertex_index", li); uvs = np.empty(nl * 2, np.float32); me_.uv_layers.active.data.foreach_get("uv", uvs); uvs = uvs.reshape(-1, 2)
    himg = bpy.data.images.load(os.path.join(cfg["textures"], f'{cfg["prefix"]}_head_albedo.png')); Wi, Hi = himg.size
    hbuf = np.empty(Wi * Hi * 4, np.float32); himg.pixels.foreach_get(hbuf); hbuf = hbuf.reshape(Hi, Wi, 4)
    rgb = hbuf[((uvs[:, 1] % 1) * (Hi - 1)).astype(int), ((uvs[:, 0] % 1) * (Wi - 1)).astype(int)][:, :3]
    lin = np.where(rgb > 0.04045, ((rgb + 0.055) / 1.055) ** 2.4, rgb / 12.92); xyz = lin @ np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]]).T / np.array([0.95047, 1, 1.08883])
    f_ = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116); A_ = 500 * (f_[:, 0] - f_[:, 1]); B_ = 200 * (f_[:, 1] - f_[:, 2])
    lh = (np.degrees(np.arctan2(B_, A_)) > cfg.get("hair_hue", 63)) & (np.hypot(A_, B_) > cfg.get('beard_chroma', 14))
    cnt = np.bincount(li, minlength=len(U2)); hv = np.bincount(li, weights=lh.astype(float), minlength=len(U2)) / np.maximum(cnt, 1) > 0.5
    beard = {i for i, p in enumerate(U2) if hv[i] and p[2] < cut_h + 0.02 * H and abs(p[0]) < 0.12 * H and p[1] < cy_b}
    seen_b, keep_b = set(), set()
    for i0 in beard:
        if i0 in seen_b: continue
        st, comp = [i0], []; seen_b.add(i0)
        while st:
            x = st.pop(); comp.append(x)
            for e in hb.verts[x].link_edges:
                w = e.other_vert(hb.verts[x]).index
                if w in beard and w not in seen_b: seen_b.add(w); st.append(w)
        if len(comp) >= cfg.get("beard_min_comp", 150): keep_b.update(comp)
    log("beard/hair verts kept below the cut:", len(keep_b), "(of", len(beard), "flagged; small shards dropped)"); braid_set_extra = keep_b
else: braid_set_extra = set()
braid_set |= braid_set_extra
if cfg.get('drop_head_braid_stub'): braid_set = set(braid_set_extra); log('head braid stub below the cut dropped; body braid continues')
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
cut_body = cut_b - (cfg.get('bridge_h', 0.03) * H if cfg.get('bridge') else 0.0)
bmesh.ops.bisect_plane(bm, geom=geom, plane_co=(0, 0, cut_body), plane_no=(0, 0, 1), clear_outer=True, clear_inner=False)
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
bmb = bmesh.new(); bmb.from_mesh(body.data); bmb.verts.ensure_lookup_table()
ring_edges = [(e.verts[0].index, e.verts[1].index) for e in bmb.edges if e.is_boundary and abs(e.verts[0].co[2] - cut_b) < 1e-5 and abs(e.verts[1].co[2] - cut_b) < 1e-5 and (e.verts[0].co - e.verts[1].co).length < 0.03 * H]
bco = {i: body.data.vertices[i].co.copy() for e in ring_edges for i in e}
EA = np.array([bco[a][:] for a, b_ in ring_edges]).reshape(-1, 3); EB = np.array([bco[b_][:] for a, b_ in ring_edges]).reshape(-1, 3); ED = EB - EA; EL = (ED ** 2).sum(1) + 1e-18
hring = [] if cfg.get('bridge') else [v for v in hd.data.vertices if abs(v.co[2] - cut_b) < 1e-5]
pairs = []; seam = []; snapped = 0; maxmove = 0.0; dl = []
for v in hring:
    P = np.array(v.co[:]); t = np.clip(((P - EA) * ED).sum(1) / EL, 0, 1); Q = EA + ED * t[:, None]; d = np.linalg.norm(Q - P, axis=1); k = int(np.argmin(d))
    dl.append((d[k], v.co[0], v.co[1]))
    if d[k] < 0.02 * H:
        a_, b_ = ring_edges[k]; ua, ub, uh = first_uv(body.data, a_), first_uv(body.data, b_), first_uv(hd.data, v.index)
        if ua is None or ub is None or uh is None: continue
        maxmove = max(maxmove, d[k]); v.co = Vector(Q[k].tolist()); tk = float(t[k]); snapped += 1
        seam.append((v.index, a_, b_, tk)); pairs.append(uh + [ua[0] * (1 - tk) + ub[0] * tk, ua[1] * (1 - tk) + ub[1] * tk])
log("seam: %d of %d head ring verts projected onto %d body ring edges (max move %.5f)" % (snapped, len(hring), len(ring_edges), maxmove))
bmb.free()
gmax = 0.0; unsn = []
for v in hring:
    P = np.array(v.co[:]); t = np.clip(((P - EA) * ED).sum(1) / EL, 0, 1); dd_ = np.linalg.norm(EA + ED * t[:, None] - P, axis=1).min()
    if dd_ < 1e-4: gmax = max(gmax, dd_)
    else: unsn.append(dd_)
if hring: log("GAP CHECK: %d of %d head ring verts within 1e-4 of a body ring edge (max %.2e); %d NOT (max %.4f); vertical offset to cut plane max %.2e" % (len(hring) - len(unsn), len(hring), gmax, len(unsn), max(unsn) if unsn else 0.0, max(abs(v.co[2] - cut_b) for v in hring)))
dd = np.array(dl if dl else [(0, 0, 0)]); log("ring dist: median %.5f  p75 %.5f  p90 %.5f  max %.5f; far (>0.02H) verts at x/y:" % (np.median(dd[:, 0]), np.percentile(dd[:, 0], 75), np.percentile(dd[:, 0], 90), dd[:, 0].max()), [(round(float(x), 3), round(float(y), 3)) for d_, x, y in dl if d_ >= 0.02 * H][:12])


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
# seam weights: head ring vertices take the body ring's weights interpolated along the edge they were projected onto
bvg = {g.index: g.name for g in body.vertex_groups}; maxdiff = 0.0
for hi, a_, b_, t_ in seam:
    acc = {}
    for vi, f in ((a_, 1 - t_), (b_, t_)):
        for g in body.data.vertices[vi].groups: acc[bvg[g.group]] = acc.get(bvg[g.group], 0) + g.weight * f
    top = sorted(acc.items(), key=lambda kv: -kv[1])[:4]; tot = sum(w for _, w in top) or 1.0
    for g in list(hd.data.vertices[hi].groups): hd.vertex_groups[g.group].remove([hi])
    for n, w in top: hd.vertex_groups[n].add([hi], w / tot, "REPLACE")
log("seam weights copied onto %d head ring vertices" % len(seam))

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
# one mesh object, two material slots, one armature
nb_v = len(body.data.vertices)
bpy.ops.object.select_all(action="DESELECT"); hd.select_set(True); body.select_set(True); bpy.context.view_layer.objects.active = body; bpy.ops.object.join()
body.name = "Player" + cfg["char"].capitalize() + "_Mesh"; body.data.name = body.name
me = body.data
bridge_vs = set()
if cfg.get("bridge"):
    bmx = bmesh.new(); bmx.from_mesh(me); bmx.verts.ensure_lookup_table(); bmx.edges.ensure_lookup_table()
    dl_ = bmx.verts.layers.deform.verify(); uvl_ = bmx.loops.layers.uv.active; Mrings = cfg.get("bridge_rings", 3)
    def loops_at(sel):
        es = [e for e in bmx.edges if e.is_boundary and sel(e)]; vadj = {}
        for e in es:
            for v in e.verts: vadj.setdefault(v.index, []).append(e)
        seen, out = set(), []
        for e in es:
            if e.index in seen: continue
            st, comp = [e], []; seen.add(e.index)
            while st:
                x = st.pop(); comp.append(x)
                for v in x.verts:
                    for e2 in vadj[v.index]:
                        if e2.index not in seen: seen.add(e2.index); st.append(e2)
            out.append(comp)
        return sorted(out, key=len, reverse=True)
    def order(comp):
        adj = {}
        for e in comp:
            a, b = e.verts; adj.setdefault(a.index, []).append(b.index); adj.setdefault(b.index, []).append(a.index)
        seq = [next(iter(adj))]; prev = None; cur = seq[0]; inseq = {cur}
        while True:
            nx = [w for w in adj[cur] if w != prev and w not in inseq]
            if not nx: break
            prev, cur = cur, nx[0]; seq.append(cur); inseq.add(cur)
        return seq
    LH = loops_at(lambda e: all(v.index >= nb_v and abs(v.co[2] - cut_b) < 1e-4 for v in e.verts))
    LB = loops_at(lambda e: all(v.index < nb_v and abs(v.co[2] - cut_body) < 1e-4 for v in e.verts))
    log("bridge: head boundary loops (edges):", [len(c) for c in LH[:6]], " body boundary loops:", [len(c) for c in LB[:6]])
    def prep(comp):
        seq = order(comp); P = np.array([bmx.verts[i].co[:] for i in seq]); c = P[:, :2].mean(0)
        area = 0.5 * np.sum(P[:, 0] * np.roll(P[:, 1], -1) - np.roll(P[:, 0], -1) * P[:, 1])
        if area < 0: seq = seq[::-1]; P = P[::-1]
        k = int(np.argmax(P[:, 1])); seq = seq[k:] + seq[:k]; P = np.roll(P, -k, axis=0)
        L = np.linalg.norm(np.roll(P, -1, axis=0) - P, axis=1); t = np.concatenate([[0], np.cumsum(L)[:-1]]) / L.sum(); return seq, P, t
    Hs, HP, Ht = prep(LH[0]); Bs, BP, Bt = prep(LB[0])
    log("bridge loops: head %d verts (%d edges), body %d verts (%d edges)" % (len(Hs), len(LH[0]), len(Bs), len(LB[0])))
    def seg(t_arr, tv):
        i = int(np.searchsorted(t_arr, tv, side="right") - 1); i = min(max(i, 0), len(t_arr) - 1); t1 = t_arr[i + 1] if i + 1 < len(t_arr) else 1.0
        return i, (i + 1) % len(t_arr), (tv - t_arr[i]) / max(t1 - t_arr[i], 1e-12)
    def pos_at(P, t_arr, tv): i, j, f = seg(t_arr, tv); return P[i] * (1 - f) + P[j] * f
    def wts_at(seq, t_arr, tv):
        i, j, f = seg(t_arr, tv); acc = {}; objs = Hobj if seq is Hs else Bobj
        for vo, ff in ((objs[i], 1 - f), (objs[j], f)):
            for g, w in vo[dl_].items(): acc[g] = acc.get(g, 0) + w * ff
        return acc
    # UV for the collar: body-loop UV at the same arc position plus the body's local dUV/dz (measured on the body skin just below the loop), so the collar continues the neck skin texture
    gs = []
    for i in Bs:
        bv = bmx.verts[i]; lows = [(e.other_vert(bv), e) for e in bv.link_edges if e.other_vert(bv).index < nb_v and e.other_vert(bv).co[2] < bv.co[2] - 1e-5]
        if not lows: continue
        o, e = min(lows, key=lambda x: x[0].co[2]); f = next((f for f in e.link_faces), None)
        if f is None: continue
        lb = next(l for l in f.loops if l.vert == bv); lo = next(l for l in f.loops if l.vert == o); d = (np.array(lo[uvl_].uv[:]) - np.array(lb[uvl_].uv[:])) / (o.co[2] - bv.co[2])
        if np.all(np.abs(d) < 50): gs.append(d)
    gg = np.median(np.array(gs), axis=0); log("bridge UV: dUV/dz from %d body loop samples = (%.3f, %.3f)" % (len(gs), gg[0], gg[1]))
    huv = {i: list(bmx.verts[i].link_loops[0][uvl_].uv) for i in Hs}; buv = {i: list(bmx.verts[i].link_loops[0][uvl_].uv) for i in Bs}
    def uv_at(seq, t_arr, d, tv):
        i, j, f = seg(t_arr, tv)
        if np.hypot(d[seq[i]][0] - d[seq[j]][0], d[seq[i]][1] - d[seq[j]][1]) > 0.12: j = i if f < 0.5 else j; i = j if f >= 0.5 else i; f = 0.0
        return [d[seq[i]][0] * (1 - f) + d[seq[j]][0] * f, d[seq[i]][1] * (1 - f) + d[seq[j]][1] * f]
    pairs = [huv[Hs[k]] + uv_at(Bs, Bt, buv, Ht[k]) for k in range(len(Hs))]
    json.dump({"pairs": pairs, "hair_uv": hair_uv if cfg.get("body_beard_clean") else []}, open(os.path.join(OUT, f'{cfg["char"]}_seam_uv.json'), "w"))
    N = max(len(Hs), len(Bs)); rings = [(None, list(Ht))]; newv = []; vt_ = {bmx.verts[i]: Ht[k] for k, i in enumerate(Hs)}; vt_.update({bmx.verts[i]: Bt[k] for k, i in enumerate(Bs)})
    Hobj = [bmx.verts[i] for i in Hs]; Bobj = [bmx.verts[i] for i in Bs]
    for k in range(1, Mrings + 1):
        sk = k / (Mrings + 1); ss = sk * sk * (3 - 2 * sk); ring = []; tl = []
        for i in range(N):
            tv = i / N; pos = pos_at(HP, Ht, tv) * (1 - ss) + pos_at(BP, Bt, tv) * ss; v = bmx.verts.new(pos.tolist()); vt_[v] = tv
            wa, wb_ = wts_at(Hs, Ht, tv), wts_at(Bs, Bt, tv); acc = {}
            for g, w in wa.items(): acc[g] = acc.get(g, 0) + w * (1 - ss)
            for g, w in wb_.items(): acc[g] = acc.get(g, 0) + w * ss
            top = sorted(acc.items(), key=lambda kv: -kv[1])[:4]; tot = sum(w for _, w in top) or 1.0
            for g, w in top: v[dl_][g] = w / tot
            ring.append(v.index if False else v); tl.append(tv); newv.append(v)
        rings.append(([v for v in ring], tl))
    rings.append((Bobj, list(Bt)))
    rings[0] = (Hobj, list(Ht))
    def vert(x): return x
    nf = 0
    for (U, tU), (L, tL) in zip(rings[:-1], rings[1:]):
        i = j = 0; nU, nL = len(U), len(L)
        while i < nU or j < nL:
            if i == nU: adv_u = False
            elif j == nL: adv_u = True
            else: adv_u = (tU[i + 1] if i + 1 < nU else 1.0) <= (tL[j + 1] if j + 1 < nL else 1.0)
            try:
                if adv_u: f = bmx.faces.new((vert(U[i]), vert(L[j % nL]), vert(U[(i + 1) % nU]))); i += 1
                else: f = bmx.faces.new((vert(L[j]), vert(L[(j + 1) % nL]), vert(U[i % nU]))); j += 1
                f.material_index = 0; f.smooth = True; nf += 1
                uvs_ = []
                for l in f.loops:
                    tv_ = vt_[l.vert]; uvs_.append(np.array(uv_at(Bs, Bt, buv, tv_)) + gg * float(np.linalg.norm(np.array(l.vert.co[:]) - pos_at(BP, Bt, tv_))))
                for k_ in range(1, 3):                       # a face straddling a body-UV island seam stays inside one island
                    if np.linalg.norm(uvs_[k_] - uvs_[0]) > 0.12: uvs_[k_] = uvs_[0] + (uvs_[k_] - uvs_[0]) * 0.02
                for l, u_ in zip(f.loops, uvs_): l[uvl_].uv = u_.tolist()
            except ValueError:
                nskip = locals().get('nskip', 0) + 1
                if adv_u: i += 1
                else: j += 1
    bmx.verts.index_update(); bridge_vs = {v.index for v in newv} | set(Hs) | set(Bs)
    bmx.to_mesh(me); bmx.free(); me.update(); log("bridge collar: %d rings, %d faces, %d new verts, %d faces skipped; boundary edges left in head/body loops: %d/%d" % (Mrings, nf, len(newv), locals().get("nskip", 0), sum(1 for e in me.edges if False), 0))
bmj = bmesh.new(); bmj.from_mesh(me); dz = [f for f in bmj.faces if f.calc_area() < 1e-10]; log("removing", len(dz), "zero-area faces")
if dz: bmesh.ops.delete(bmj, geom=dz, context="FACES_ONLY")
bmj.to_mesh(me); bmj.free(); me.update()
for p in me.polygons: p.use_smooth = True
cn = np.array([n.vector[:] for n in me.corner_normals]); vl = {}
for l in me.loops: vl.setdefault(l.vertex_index, []).append(l.index)
def vnorm(vi):
    n = cn[vl[vi]].mean(0); return n / (np.linalg.norm(n) + 1e-12)
acc_b = {}
for hi, a_, b_, t_ in seam:
    if (nb_v + hi) not in vl or a_ not in vl or b_ not in vl: continue
    nh = vnorm(nb_v + hi); nbi = vnorm(a_) * (1 - t_) + vnorm(b_) * t_; nbi /= np.linalg.norm(nbi) + 1e-12; na = nh + nbi; na /= np.linalg.norm(na) + 1e-12
    cn[vl[nb_v + hi]] = na
    for vi, f in ((a_, 1 - t_), (b_, t_)): acc_b.setdefault(vi, []).append(na * f)
for vi, lst in acc_b.items():
    n = vnorm(vi) + np.sum(lst, 0) / max(sum(np.linalg.norm(x) for x in lst), 1e-9); n /= np.linalg.norm(n) + 1e-12; cn[vl[vi]] = n
for vi in bridge_vs:
    if vi in vl: cn[vl[vi]] = np.array(me.vertices[vi].normal[:])
me.normals_split_custom_set([tuple(x) for x in cn]); log("custom split normals written (seam averaged), has_custom_normals:", me.has_custom_normals)
vt = np.array([v.co[:] for v in me.vertices]); degen = 0
for p in me.polygons:
    q = vt[list(p.vertices)]
    if len(q) == 3 and np.linalg.norm(np.cross(q[1] - q[0], q[2] - q[0])) < 1e-10: degen += 1
log("zero-area triangles in joined mesh:", degen)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, f'{cfg["char"]}_rigged_head.blend'))
bpy.ops.object.select_all(action="DESELECT"); arm.select_set(True); body.select_set(True)
bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, cfg["fbx_name"]), use_selection=True, object_types={"MESH", "ARMATURE"}, add_leaf_bones=False,
                         bake_anim=False, mesh_smooth_type="OFF", path_mode="STRIP", embed_textures=False)
open(os.path.join(OUT, f'{cfg["char"]}_build_head.log'), "w").write("\n".join(LOG)); print("PV2 DONE")
