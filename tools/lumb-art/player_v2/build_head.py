"""Stage 2: replace the body mesh's built-in head with the separate Tripo head pass (own mesh, own 4K material).
Usage: blender -b --python build_head.py -- config.json     (needs the stage 1 output <char>_rigged.blend)
Cuts the body at its narrowest neck, drops the body's old braid, aligns/scales the head bust to the body, morphs the head's neck tube to the body's ring,
keeps the bust's braid, copies skin weights from the old body head (seamless deformation), exports Body + Head meshes."""
import math, sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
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
if cfg.get("shard_z"):                                  # beard strand shards that end up as tiny loose pieces hanging at/under the chin cut
    hb.verts.ensure_lookup_table(); sh = [hb.verts[i] for c in comps(hb) if len(c) < cfg.get("shard_max", 80) and max(hb.verts[i].co[2] for i in c) < cut_h + cfg["shard_z"] * H for i in c]
    log("head: %d floating beard-shard vertices dropped below the chin cut" % len(sh))
    if sh: bmesh.ops.delete(hb, geom=sh, context="VERTS")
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
_cs = comps(bm); _main = max(_cs, key=len); small = [bm.verts[i] for c in _cs if len(c) < 60 for i in c]
if cfg.get("drop_body_braid"):                         # the body's own braid length (a narrow back component) goes; the head bust carries the whole braid
    _bb = [c for c in _cs if c is not _main and len(c) >= 60 and np.ptp([bm.verts[i].co.x for i in c]) < 0.04 and np.mean([bm.verts[i].co.y for i in c]) > 0.0]
    for c in _bb: small += [bm.verts[i] for i in c]
    log("body braid components dropped:", [len(c) for c in _bb])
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
SRC_V = np.array([v.co[:] for v in src_mesh.vertices]); SRC_G = [[(names[g.group], g.weight) for g in v.groups] for v in src_mesh.vertices]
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
bridge_vs = set(); seam_pairs = []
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
        bmx.verts.ensure_lookup_table(); seq = order(comp); P = np.array([bmx.verts[i].co[:] for i in seq])
        area = 0.5 * np.sum(P[:, 0] * np.roll(P[:, 1], -1) - np.roll(P[:, 0], -1) * P[:, 1])
        if area < 0: seq = seq[::-1]; P = P[::-1]
        k = int(np.argmax(P[:, 1])); seq = seq[k:] + seq[:k]; P = np.roll(P, -k, axis=0)
        L = np.linalg.norm(np.roll(P, -1, axis=0) - P, axis=1); t = np.concatenate([[0], np.cumsum(L)[:-1]]) / L.sum()
        c_ = (P[:, :2].min(0) + P[:, :2].max(0)) / 2; th = np.unwrap(np.arctan2(P[:, 1] - c_[1], P[:, 0] - c_[0])); ta = (th - th[0]) / (2 * np.pi)
        if np.all(np.diff(ta) > 1e-6) and 0.97 < ta[-1] + (ta[-1] - ta[-2]) < 1.03 + 0.5: t = np.clip(ta, 0, 0.999999)    # angle parameter when the loop is star-shaped about its centre (matches front-to-front, side-to-side between differently shaped loops)
        return seq, P, t
    def seg(t_arr, tv):
        i = int(np.searchsorted(t_arr, tv, side="right") - 1); i = min(max(i, 0), len(t_arr) - 1); t1 = t_arr[i + 1] if i + 1 < len(t_arr) else 1.0
        return i, (i + 1) % len(t_arr), (tv - t_arr[i]) / max(t1 - t_arr[i], 1e-12)
    def pos_at(P, t_arr, tv): i, j, f = seg(t_arr, tv); return P[i] * (1 - f) + P[j] * f
    def lab_arr(rgb):
        a = np.where(rgb > 0.04045, ((rgb + 0.055) / 1.055) ** 2.4, rgb / 12.92); xyz = a @ np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]]).T / np.array([0.95047, 1, 1.08883])
        f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116); return np.stack([116 * f[:, 1] - 16, 500 * (f[:, 0] - f[:, 1]), 200 * (f[:, 1] - f[:, 2])], 1)
    def pick_patch(Bs_):
        """a uniform skin patch of the body albedo near the neck: lowest local colour variance among body neck/shoulder UV samples whose mean matches the loop's skin"""
        img = next(i for i in bpy.data.images if i.name.startswith(cfg["prefix"] + "_albedo")); W_, H_ = img.size
        buf = np.empty(W_ * H_ * 4, np.float32); img.pixels.foreach_get(buf); buf = buf.reshape(H_, W_, 4)[:, :, :3]
        def samp(u, v, r=6):
            x = int((u % 1) * (W_ - 1)); y = int((v % 1) * (H_ - 1)); x0, x1, y0, y1 = max(x - r, 0), min(x + r + 1, W_), max(y - r, 0), min(y + r + 1, H_); return lab_arr(buf[y0:y1, x0:x1].reshape(-1, 3))
        loopl = np.array([samp(*bmx.verts[i].link_loops[0][uvl_].uv, r=2).mean(0) for i in Bs_]); ref = np.median(loopl, 0)
        cand = [v for v in bmx.verts if v.index < nb_v and cut_body - 0.14 * H < v.co[2] <= cut_body + 1e-4 and v.link_loops]
        step = max(len(cand) // 700, 1); best = None
        for v in cand[::step]:
            u, vv = v.link_loops[0][uvl_].uv; L = samp(u, vv)
            if len(L) < 100: continue
            de = float(np.linalg.norm(L.mean(0) - ref)); sd = float(L.std(0).sum())
            sc = sd + 0.6 * de
            if best is None or sc < best[0]: best = (sc, u, vv, de, sd)
        log("collar skin patch: uv (%.4f, %.4f) std %.2f, offset from loop skin dE %.2f" % (best[1], best[2], best[4], best[3])); return np.array([best[1], best[2]])
    def free_rect(wc, hc, G=1024, margin=4):
        """find an unused rectangle (wc x hc cells of a GxG grid) in the body texture: rasterise every body-material face's UV triangle, dilate, scan"""
        occ = np.zeros((G, G), bool); uvl2 = bmx.loops.layers.uv.active
        for f in bmx.faces:
            if f.material_index != 0 or len(f.loops) != 3: continue
            P = np.array([l[uvl2].uv[:] for l in f.loops]) * G
            if not np.isfinite(P).all(): continue
            x0, x1 = int(max(np.floor(P[:, 0].min()), 0)), int(min(np.ceil(P[:, 0].max()) + 1, G)); y0, y1 = int(max(np.floor(P[:, 1].min()), 0)), int(min(np.ceil(P[:, 1].max()) + 1, G))
            if x1 <= x0 or y1 <= y0: continue
            if (x1 - x0) * (y1 - y0) > 40000: occ[y0:y1, x0:x1] = True; continue
            X, Y = np.meshgrid(np.arange(x0, x1) + 0.5, np.arange(y0, y1) + 0.5); d = (P[1, 1] - P[2, 1]) * (P[0, 0] - P[2, 0]) + (P[2, 0] - P[1, 0]) * (P[0, 1] - P[2, 1])
            if abs(d) < 1e-9: occ[y0:y1, x0:x1] = True; continue
            a = ((P[1, 1] - P[2, 1]) * (X - P[2, 0]) + (P[2, 0] - P[1, 0]) * (Y - P[2, 1])) / d; b = ((P[2, 1] - P[0, 1]) * (X - P[2, 0]) + (P[0, 0] - P[2, 0]) * (Y - P[2, 1])) / d
            occ[y0:y1, x0:x1] |= (a >= -0.05) & (b >= -0.05) & (1 - a - b >= -0.05)
        for _ in range(margin): occ = occ | np.roll(occ, 1, 0) | np.roll(occ, -1, 0) | np.roll(occ, 1, 1) | np.roll(occ, -1, 1)
        S = np.zeros((G + 1, G + 1), np.int32); S[1:, 1:] = occ.cumsum(0).cumsum(1)
        for y in range(G - hc, -1, -4):
            for x in range(0, G - wc + 1, 4):
                if S[y + hc, x + wc] - S[y, x + wc] - S[y + hc, x] + S[y, x] == 0: return x / G, y / G
        return None
    hts = float(cfg.get("head_to_neck", 0.0))
    if hts > 0:                                       # stack the head's neck opening over the torso's neck opening: translate the whole head back, Head bones follow
        _, HP0, _ = prep(LH[0]); _, BP0, _ = prep(LB[0]); hm = (HP0.min(0) + HP0.max(0)) / 2; bm_ = (BP0.min(0) + BP0.max(0)) / 2
        dx = float(np.clip(bm_[0] - hm[0], -0.01, 0.01)) * hts; dy = float(bm_[1] - hm[1]) * hts
        for v in bmx.verts:
            if v.index >= nb_v: v.co.x += dx; v.co.y += dy
        bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode="EDIT")
        for nm_ in ("mixamorig:Head", "mixamorig:HeadTop_End"):
            eb = arm.data.edit_bones.get(nm_)
            if eb is not None: eb.translate(Vector((dx, dy, 0.0)))
        bpy.ops.object.mode_set(mode="OBJECT"); bpy.context.view_layer.objects.active = body
        log("head translated by (%.4f, %.4f) so its neck opening sits over the body's neck opening; Head/HeadTop_End bones moved with it" % (dx, dy))
    if cfg.get("neck_despike"):                          # the head bust's neck edge carries pointed lips (occiput corners at the cut): pull any head vertex in the lower neck band that sticks out of its neighbourhood back to the local mean radius
        _, HPd, _ = prep(LH[0]); cd_ = (HPd[:, :2].min(0) + HPd[:, :2].max(0)) / 2; zc = float(HPd[:, 2].mean())
        band = float(cfg.get("despike_band", 0.045)); rad_ = float(cfg.get("despike_rad", 0.011)); tol_ = float(cfg.get("despike_tol", 0.0025)); passes = int(cfg.get("despike_passes", 3))
        bv = [v for v in bmx.verts if v.index >= nb_v and zc - 0.004 <= v.co.z <= zc + band]
        if bv:
            Pz = np.array([v.co[:] for v in bv]); moved = 0
            for _ in range(passes):
                rel = Pz[:, :2] - cd_; r = np.hypot(rel[:, 0], rel[:, 1]); th = np.arctan2(rel[:, 1], rel[:, 0]); arc = np.stack([th * np.maximum(r.mean(), 1e-3), Pz[:, 2]], 1)
                d2 = ((arc[:, None, :] - arc[None, :, :]) ** 2).sum(-1); dth = np.abs((th[:, None] - th[None, :] + np.pi) % (2 * np.pi) - np.pi) * r.mean()
                nb = (dth ** 2 + (Pz[:, None, 2] - Pz[None, :, 2]) ** 2) < rad_ ** 2
                rmean = (nb * r[None, :]).sum(1) / np.maximum(nb.sum(1), 1)
                w = 1.0 - np.clip((Pz[:, 2] - zc) / band, 0, 1) ** 1.5; lim = rmean + tol_
                rn = np.where(r > lim, lim + (r - lim) * 0.15, r); rn = r + (rn - r) * w
                moved += int((rn < r - 1e-6).sum()); f_ = np.where(r > 1e-9, rn / np.maximum(r, 1e-9), 1.0)
                Pz[:, 0] = cd_[0] + rel[:, 0] * f_; Pz[:, 1] = cd_[1] + rel[:, 1] * f_
            for v, q in zip(bv, Pz): v.co.x, v.co.y = float(q[0]), float(q[1])
            log("neck despike: %d head verts in the lower neck band, %d radius corrections over %d passes" % (len(bv), moved, passes))
    if cfg.get("neck_morph"):                           # the head bust's neck section (oval, deeper than wide) and the body's neck base (wider than deep) do not match: morph the head's lowest neck band so its cut ring IS the body ring, easing back to the original shape higher up
        _, HPm, _ = prep(LH[0]); _, BPm, _ = prep(LB[0])
        def cr(P): return (P[:, :2].min(0) + P[:, :2].max(0)) / 2
        ch_, cb_ = cr(HPm), cr(BPm)
        def polar(P, c):
            rel = P[:, :2] - c; th = np.arctan2(rel[:, 1], rel[:, 0]); r = np.hypot(rel[:, 0], rel[:, 1]); o = np.argsort(th); return th[o], r[o]
        thh, rh_ = polar(HPm, ch_); thb, rb_ = polar(BPm, cb_)
        zc = float(HPm[:, 2].mean()); band = float(cfg.get("morph_band", 0.04)); alpha = float(cfg.get("morph_alpha", 0.9)); umax = float(cfg.get("morph_umax", 1.2)); balpha = float(cfg.get("morph_back_alpha", alpha)); bumax = float(cfg.get("morph_back_umax", umax))
        moved = 0
        for v in bmx.verts:
            if v.index < nb_v or not (zc - 0.004 <= v.co.z <= zc + band): continue
            rel = np.array([v.co.x - ch_[0], v.co.y - ch_[1]]); r = float(np.hypot(*rel))
            if r < 1e-6: continue
            th = float(np.arctan2(rel[1], rel[0])); Rh = float(np.interp(th, thh, rh_, period=2 * np.pi)); Rb = float(np.interp(th, thb, rb_, period=2 * np.pi)); u = r / max(Rh, 1e-6)
            bk = min(max((np.sin(th) - 0.2) / 0.6, 0.0), 1.0); bk = bk * bk * (3 - 2 * bk)      # 1 at the back (+y), 0 at the sides and front
            al = alpha + (balpha - alpha) * bk; um = umax + (bumax - umax) * bk
            t = min(max((v.co.z - zc) / band, 0.0), 1.0); w = al * (1 - t * t * (3 - 2 * t)) * (1.0 - min(max((u - 1.0) / (um - 1.0), 0.0), 1.0) ** 1) if u > 1.0 else al * (1 - t * t * (3 - 2 * t))
            tgt = np.array([cb_[0] + np.cos(th) * u * Rb, cb_[1] + np.sin(th) * u * Rb]); new_ = np.array([v.co.x, v.co.y]) * (1 - w) + tgt * w
            v.co.x, v.co.y = float(new_[0]), float(new_[1]); moved += 1
        log("neck morph: %d head verts in the lower %.3f band pulled toward the body neck ring (head ring %.3fx%.3f -> body ring %.3fx%.3f)" % (moved, band, np.ptp(HPm[:, 0]), np.ptp(HPm[:, 1]), np.ptp(BPm[:, 0]), np.ptp(BPm[:, 1])))
    if cfg.get("neck_panel_cut"):                       # a flat hair/shoulder panel of the head bust hangs behind the neck below the braid root: drop head faces in the lower neck band that sit well outside the neck ring
        _, HPp, _ = prep(LH[0]); cp_ = (HPp[:, :2].min(0) + HPp[:, :2].max(0)) / 2; rel_ = HPp[:, :2] - cp_; thp = np.arctan2(rel_[:, 1], rel_[:, 0]); rp = np.hypot(rel_[:, 0], rel_[:, 1]); op = np.argsort(thp); thp, rp = thp[op], rp[op]
        zc = float(HPp[:, 2].mean()); bandp = float(cfg.get("panel_band", 0.035)); kf = float(cfg.get("panel_factor", 1.3)); drop = []
        for f in bmx.faces:
            if f.material_index != 1: continue
            if not all(v.index >= nb_v for v in f.verts): continue
            c = f.calc_center_median()
            if not (zc + 0.001 <= c.z <= zc + bandp): continue
            rel = np.array([c.x - cp_[0], c.y - cp_[1]]); th = float(np.arctan2(rel[1], rel[0])); Rl = float(np.interp(th, thp, rp, period=2 * np.pi))
            if c.y > cp_[1] and np.hypot(*rel) > kf * Rl: drop.append(f)
        bmesh.ops.delete(bmx, geom=drop, context="FACES"); bmx.verts.ensure_lookup_table(); bmx.edges.ensure_lookup_table(); bmx.faces.ensure_lookup_table(); log("neck panel cut: %d head faces outside %.2fx the neck ring dropped in the lower %.3f band" % (len(drop), kf, bandp))
    def do_bridge(cH, cB, first):
        Hs, HP, Ht = prep(cH); Bs, BP, Bt = prep(cB); Hobj = [bmx.verts[i] for i in Hs]; Bobj = [bmx.verts[i] for i in Bs]
        log("  head loop bbox", np.round(HP.min(0), 4).tolist(), np.round(HP.max(0), 4).tolist(), " body loop bbox", np.round(BP.min(0), 4).tolist(), np.round(BP.max(0), 4).tolist())
        ctr = (HP[:, :2].mean(0) + BP[:, :2].mean(0)) / 2
        log("bridge loops: head %d verts, body %d verts; xy centre offset head-body (%.4f, %.4f), z gap %.4f" % (len(Hs), len(Bs), *(HP[:, :2].mean(0) - BP[:, :2].mean(0)), HP[:, 2].mean() - BP[:, 2].mean()))
        def wts_at(objs, t_arr, tv):
            i, j, f = seg(t_arr, tv); acc = {}
            for vo, ff in ((objs[i], 1 - f), (objs[j], f)):
                for g, w in vo[dl_].items(): acc[g] = acc.get(g, 0) + w * ff
            return acc
        gs = []; gdict = {}
        for i in Bs:
            bv = bmx.verts[i]; lows = [(e.other_vert(bv), e) for e in bv.link_edges if e.other_vert(bv).index < nb_v and e.other_vert(bv).co[2] < bv.co[2] - 1e-5]
            if not lows: continue
            o, e = min(lows, key=lambda x: x[0].co[2]); f = next((f for f in e.link_faces), None)
            if f is None: continue
            lb = next(l for l in f.loops if l.vert == bv); lo = next(l for l in f.loops if l.vert == o); d = (np.array(lo[uvl_].uv[:]) - np.array(lb[uvl_].uv[:])) / (o.co[2] - bv.co[2])
            if np.all(np.abs(d) < 50): gs.append(d); gdict[i] = d
        gg = np.median(np.array(gs), axis=0) if gs else np.zeros(2); log("bridge UV: dUV/dz from %d body loop samples, median (%.3f, %.3f)" % (len(gs), gg[0], gg[1]))
        gloc = np.array([gdict.get(i, gg) for i in Bs])
        # smooth the per-vertex gradients along the loop (3-tap), so one odd edge cannot tilt the sampling direction
        gloc = (np.roll(gloc, 1, 0) + gloc * 2 + np.roll(gloc, -1, 0)) / 4
        buv = {i: list(bmx.verts[i].link_loops[0][uvl_].uv) for i in Bs}
        patch = pick_patch(Bs) if (first and cfg.get('collar_patch', True)) else None
        def uv_at(tv):
            i, j, f = seg(Bt, tv)
            if np.hypot(buv[Bs[i]][0] - buv[Bs[j]][0], buv[Bs[i]][1] - buv[Bs[j]][1]) > 0.12: j = i if f < 0.5 else j; i = j if f >= 0.5 else i; f = 0.0
            return np.array([buv[Bs[i]][0] * (1 - f) + buv[Bs[j]][0] * f, buv[Bs[i]][1] * (1 - f) + buv[Bs[j]][1] * f])
        HPs = HP.copy()
        if cfg.get("collar_throat"):                  # the collar's inner rings leave the head loop at the THROAT skin, not at beard strands, and taper inward behind the beard
            hi_ = bpy.data.images.load(os.path.join(cfg["textures"], f'{cfg["prefix"]}_head_albedo.png'), check_existing=True); Wh_, Hh_ = hi_.size; hb2_ = np.empty(Wh_ * Hh_ * 4, np.float32); hi_.pixels.foreach_get(hb2_); hb2_ = hb2_.reshape(Hh_, Wh_, 4)
            cols = np.array([hb2_[int((v_.link_loops[0][uvl_].uv[1] % 1) * (Hh_ - 1)), int((v_.link_loops[0][uvl_].uv[0] % 1) * (Wh_ - 1)), :3] for v_ in Hobj]); lab_ = lab_arr(cols)
            hair_ = (np.degrees(np.arctan2(lab_[:, 2], lab_[:, 1])) > cfg.get("hair_hue", 63)) & (np.hypot(lab_[:, 1], lab_[:, 2]) > cfg.get("beard_chroma", 14))
            c_ = (HP[:, :2].min(0) + HP[:, :2].max(0)) / 2; rr = np.hypot(*(HP[:, :2] - c_).T); aa = np.arctan2(HP[:, 1] - c_[1], HP[:, 0] - c_[0]); rs = rr.copy()
            for k_ in np.where(hair_)[0]:
                nb_ = (~hair_) & (np.abs((aa - aa[k_] + np.pi) % (2 * np.pi) - np.pi) < np.radians(40))
                if nb_.any(): rs[k_] = min(rr[k_], float(np.median(rr[nb_])))
            tap = float(cfg.get("collar_taper", 0.92)); rs = rs * tap; sc_ = np.where(rr > 1e-9, rs / np.maximum(rr, 1e-9), 1.0); HPs[:, 0] = c_[0] + (HP[:, 0] - c_[0]) * sc_; HPs[:, 1] = c_[1] + (HP[:, 1] - c_[1]) * sc_
            log("collar throat: %d of %d head-loop verts are beard/hair; inner rings use the throat radius x %.2f" % (int(hair_.sum()), len(Hs), tap))
        N = max(len(Hs), len(Bs)); rings = [(Hobj, list(Ht))]; newv = []; vt_ = {Hobj[k]: Ht[k] for k in range(len(Hs))}; vt_.update({Bobj[k]: Bt[k] for k in range(len(Bs))})
        for k in range(1, Mrings + 1):
            sk = k / (Mrings + 1); ss = sk * sk * (3 - 2 * sk); ring = []; tl = []
            for i in range(N):
                tv = i / N; pos = pos_at(HPs, Ht, tv) * (1 - ss) + pos_at(BP, Bt, tv) * ss; v = bmx.verts.new(pos.tolist()); vt_[v] = tv
                wa, wb_ = wts_at(Hobj, Ht, tv), wts_at(Bobj, Bt, tv); acc = {}
                for g, w in wa.items(): acc[g] = acc.get(g, 0) + w * (1 - ss)
                for g, w in wb_.items(): acc[g] = acc.get(g, 0) + w * ss
                top = sorted(acc.items(), key=lambda kv: -kv[1])[:4]; tot = sum(w for _, w in top) or 1.0
                for g, w in top: v[dl_][g] = w / tot
                ring.append(v); tl.append(tv); newv.append(v)
            rings.append((ring, tl))
        rings.append((Bobj, list(Bt)))
        Hset = set(Hobj); nf = 0; nskip = 0; flips = 0; cf = []; cfc = {}
        for (U, tU), (L, tL) in zip(rings[:-1], rings[1:]):
            i = j = 0; nU, nL = len(U), len(L); ctr_pair = np.mean([v.co[:2] for v in list(U) + list(L)], axis=0)
            while i < nU or j < nL:
                if i == nU: adv_u = False
                elif j == nL: adv_u = True
                else: adv_u = (tU[i + 1] if i + 1 < nU else 1.0) <= (tL[j + 1] if j + 1 < nL else 1.0)
                try:
                    if adv_u: f = bmx.faces.new((U[i], L[j % nL], U[(i + 1) % nU])); i += 1
                    else: f = bmx.faces.new((L[j], L[(j + 1) % nL], U[i % nU])); j += 1
                    f.material_index = 0; f.smooth = True; nf += 1; cf.append(f); cfc[f.index if False else len(cf) - 1] = ctr_pair
                except ValueError:
                    nskip += 1
                    if adv_u: i += 1
                    else: j += 1
        for f in cf: f.normal_update()
        def n_inward(): return sum(1 for k_, f in enumerate(cf) if float((np.array(f.calc_center_median()[:2]) - cfc[k_]) @ np.array(f.normal[:2])) < 0 and abs(f.normal[2]) < 0.8)
        log("  collar orientation as built (loops CCW by construction): %d of %d faces point inward" % (n_inward(), len(cf)))
        if cfg.get("collar_recalc", False): bmesh.ops.recalc_face_normals(bmx, faces=cf)                      # one consistent winding across the collar strip (normals_make_consistent), then orient the whole strip outward
        for f in cf: f.normal_update()
        n0 = n_inward()
        if n0 > len(cf) // 2:
            for f in cf: f.normal_flip()
            flips = len(cf); n0 = n_inward()
        log("  collar orientation: %d of %d faces point inward after consistent winding (by radial test; faces at the chin overhang can legitimately fail it)" % (n0, len(cf)))
        strip = None
        if cfg.get("collar_strip", True) and first and cfg.get("collar_cont", True):
            W4 = 4096; Hc = float(HP[:, 2].mean() - BP[:, 2].mean())
            gh = {}; huvk = {}
            for k_, hv in enumerate(Hobj):
                ups = [(e.other_vert(hv), e) for e in hv.link_edges if e.other_vert(hv).index >= nb_v and e.other_vert(hv).co[2] > hv.co[2] + 1e-5]
                if not ups: continue
                o, e = max(ups, key=lambda x: x[0].co[2]); f = next((f for f in e.link_faces), None)
                if f is None: continue
                lh = next(l for l in f.loops if l.vert == hv); lo = next(l for l in f.loops if l.vert == o); d = (np.array(lo[uvl_].uv[:]) - np.array(lh[uvl_].uv[:])) / (o.co[2] - hv.co[2])
                if np.all(np.abs(d) < 50): gh[k_] = d; huvk[k_] = list(lh[uvl_].uv)
            ggh = np.median(np.array(list(gh.values())), axis=0) if gh else np.zeros(2)
            ghl = np.array([gh.get(k_, ggh) for k_ in range(len(Hs))]); ghl = (np.roll(ghl, 1, 0) + ghl * 2 + np.roll(ghl, -1, 0)) / 4
            huvl = {k_: huvk.get(k_, list(Hobj[k_].link_loops[0][uvl_].uv)) for k_ in range(len(Hs))}
            gm = float(np.median(np.linalg.norm(np.vstack([gloc, ghl]), axis=1))); circ = float(np.sum(np.linalg.norm(np.roll(BP, -1, 0) - BP, axis=1)))
            Ws = int(np.clip(round(circ * gm * W4 / 4) * 4, 256, 1024)); SHt = int(np.clip(round(Hc * gm * W4 / 4) * 4, 32, 96))
            fr = free_rect(Ws // 4 + 2, SHt // 4 + 2)
            if fr is None: Ws, SHt = 256, 32; fr = free_rect(Ws // 4 + 2, SHt // 4 + 2)
            log("collar continuation: Hc %.4f gradient %.2f UV/BU -> strip %dx%d px; head-gradient samples %d of %d" % (Hc, gm, Ws, SHt, len(gh), len(Hs)))
            if fr is not None:
                x0 = int(round(fr[0] * W4)) + 4; y0 = int(round(fr[1] * W4)) + 4
                def rd(path_or_img):
                    im = path_or_img if not isinstance(path_or_img, str) else bpy.data.images.load(path_or_img, check_existing=True)
                    Wi, Hi = im.size; b_ = np.empty(Wi * Hi * 4, np.float32); im.pixels.foreach_get(b_); return im, b_.reshape(Hi, Wi, 4)
                def bil(b, u, v):
                    Hh_, Ww_ = b.shape[:2]; x = (u % 1.0) * (Ww_ - 1); y = (v % 1.0) * (Hh_ - 1); xa = np.floor(x).astype(int); ya = np.floor(y).astype(int); xb = np.minimum(xa + 1, Ww_ - 1); yb = np.minimum(ya + 1, Hh_ - 1); fx = (x - xa)[..., None]; fy = (y - ya)[..., None]
                    return (b[ya, xa] * (1 - fx) + b[ya, xb] * fx) * (1 - fy) + (b[yb, xa] * (1 - fx) + b[yb, xb] * fx) * fy
                def col_uv(t, uvs, gr, T, S):
                    i_, j_, f_ = seg(T, t % 1.0); a_ = np.array(uvs[i_]); b2 = np.array(uvs[j_])
                    if np.hypot(*(a_ - b2)) > 0.12: j_ = i_ if f_ < 0.5 else j_; i_ = j_ if f_ >= 0.5 else i_; f_ = 0.0; a_ = np.array(uvs[i_]); b2 = np.array(uvs[j_])
                    return a_ * (1 - f_) + b2 * f_, gr[i_] * (1 - f_) + gr[j_] * f_
                cb_ = [col_uv(min(max((c - 1) / (Ws - 3), 0.0), 1.0), [buv[i] for i in Bs], gloc, Bt, Bs) for c in range(Ws)]
                ch_ = [col_uv(min(max((c - 1) / (Ws - 3), 0.0), 1.0), [huvl[k_] for k_ in range(len(Hs))], ghl, Ht, Hs) for c in range(Ws)]
                ub0 = np.array([a for a, _ in cb_]); gb = np.array([g for _, g in cb_]); uh0 = np.array([a for a, _ in ch_]); gh_ = np.array([g for _, g in ch_])
                wv = np.linspace(0.0, 1.0, SHt); hh_ = wv * Hc
                UB = ub0[:, None, :] - gb[:, None, :] * hh_[None, :, None]; UB0 = ub0[:, None, :] + 0 * hh_[None, :, None]       # body half: mirror the body interior; UB0 = the border sample itself
                UH = uh0[:, None, :] + gh_[:, None, :] * (Hc - hh_)[None, :, None]; UH0 = uh0[:, None, :] + 0 * hh_[None, :, None]
                sm = wv * wv * (3 - 2 * wv)
                dirs = {"B": gb / np.maximum(np.linalg.norm(gb, axis=1, keepdims=True), 1e-9), "H": gh_ / np.maximum(np.linalg.norm(gh_, axis=1, keepdims=True), 1e-9)}
                srcs = {"albedo": (None, os.path.join(cfg["textures"], f'{cfg["prefix"]}_head_albedo.png')), "mask": (None, os.path.join(cfg["textures"], f'{cfg["prefix"]}_head_mask.png')), "normal": (None, os.path.join(cfg["textures"], f'{cfg["prefix"]}_head_normal.png'))}
                res = {}; bimgs = {}; bhair = None
                for suf in ("albedo", "mask", "normal"):
                    bim = load_img_cont = next((i for i in bpy.data.images if i.name.startswith(cfg["prefix"] + "_" + suf) and "head" not in i.name), None) or bpy.data.images.load(os.path.join(cfg["textures"], f"{cfg['prefix']}_{suf}.png"))
                    bim, bb = rd(bim); him, hb = rd(srcs[suf][1]); bimgs[suf] = (bim, bb)
                    Bs_ = bil(bb, UB[..., 0], UB[..., 1]); Bb_ = bil(bb, UB0[..., 0], UB0[..., 1]); Hs_ = bil(hb, UH[..., 0], UH[..., 1]); Hb_ = bil(hb, UH0[..., 0], UH0[..., 1])
                    res[suf] = (Bs_, Bb_, Hs_, Hb_)
                    if suf != "albedo": del him
                # per-pixel guards on the albedo: island-edge garbage on the body half, hair/beard on the head half (both replaced by the nearest trusted sample)
                Bs_, Bb_, Hs_, Hb_ = res["albedo"]; lB = lab_arr(Bs_[..., :3].reshape(-1, 3)).reshape(Ws, SHt, 3); lBb = lab_arr(Bb_[..., :3].reshape(-1, 3)).reshape(Ws, SHt, 3); lH = lab_arr(Hs_[..., :3].reshape(-1, 3)).reshape(Ws, SHt, 3)
                badB = np.clip((np.linalg.norm(lB - lBb, axis=2) - 25) / 10, 0, 1)
                hue = np.degrees(np.arctan2(lH[..., 2], lH[..., 1])); chrm = np.hypot(lH[..., 1], lH[..., 2])
                hairH = np.clip((hue - 58) / 8, 0, 1) * np.clip((chrm - 10) / 6, 0, 1) * (1.0 if cfg.get("cont_hair", True) else 0.0)
                de_hb = np.linalg.norm(lH - lBb[:, :1, :].mean(1, keepdims=True), axis=2); farH = np.clip((de_hb - float(cfg.get("cont_far", 42))) / 15, 0, 1)
                hairW = np.maximum(hairH, farH)
                if cfg.get("cont_light") is not None:                                         # pale blotches baked into the head texture's neck edge: lightness outliers vs the row median are replaced too
                    Lm = np.median(lH[..., 0], axis=0, keepdims=True); hairW = np.maximum(hairW, np.clip((lH[..., 0] - (Lm + float(cfg["cont_light"]))) / 5, 0, 1))
                for _ in range(3): badB = (np.roll(badB, 1, 1) + 2 * badB + np.roll(badB, -1, 1)) / 4; hairW = (np.roll(hairW, 1, 0) + 2 * hairW + np.roll(hairW, -1, 0)) / 4
                log("  collar continuation guards: body-half replaced %.1f%%, head-half hair/outlier-replaced %.1f%%" % (100 * badB.mean(), 100 * hairW.mean()))
                S_ = sm[None, :, None]
                for suf in ("albedo", "mask", "normal"):
                    Bs_, Bb_, Hs_, Hb_ = res[suf]; Bm = Bs_ * (1 - badB[..., None]) + Bb_ * badB[..., None]; Hm = Hs_ * (1 - hairW[..., None]) + Bm * hairW[..., None]
                    sg_ = float(cfg.get("cont_sigma", 10)); ex_ = float(cfg.get("cont_fade", 3.0)); kk = np.arange(-int(3 * sg_), int(3 * sg_) + 1); kw = np.exp(-kk ** 2 / (2 * sg_ ** 2)); kw /= kw.sum()
                    def lowp(X): return sum(kw[q] * np.roll(X, int(kk[q]), axis=0) for q in range(len(kk)))              # circular blur along the arc: kills the radial streaks, keeps the colour field
                    LB_, LH_ = lowp(Bm), lowp(Hm); Bm = LB_ + (Bm - LB_) * ((1 - wv) ** ex_)[None, :, None]; Hm = LH_ + (Hm - LH_) * (float(cfg.get("cont_amp", 1.0)) * wv ** ex_)[None, :, None]       # texture detail only near the end it belongs to
                    if suf == "normal":
                        def refl(n, dr): nn = n[..., :2] * 2 - 1; pp = (nn * dr[:, None, :]).sum(-1, keepdims=True); out = n.copy(); out[..., :2] = (nn - 2 * pp * dr[:, None, :]) * 0.5 + 0.5; return out
                        Bm = refl(Bm, dirs["B"]); Hm = refl(Hm, dirs["H"])
                    o = Bm * (1 - S_) + Hm * S_
                    if suf == "normal":
                        v3 = o[..., :3] * 2 - 1; fl = (0.45 * np.sin(np.pi * wv))[None, :, None]; v3 = v3 * (1 - fl) + np.array([0, 0, 1.0]) * fl; v3 = v3 / np.maximum(np.linalg.norm(v3, axis=2, keepdims=True), 1e-9); o[..., :3] = v3 * 0.5 + 0.5; o[..., 3] = 1.0
                    res[suf] = o                                      # (Ws, SHt, 4): column, row(0 = body end)
                for suf in ("albedo", "mask", "normal"):
                    im, b_ = bimgs[suf]; Wi, Hi = b_.shape[1], b_.shape[0]; sc_ = Wi / W4; xx, yy, ww, hh = int(x0 * sc_), int(y0 * sc_), max(int(Ws * sc_), 2), max(int(SHt * sc_), 2)
                    ci = (np.arange(ww) * Ws // ww); ri = (np.arange(hh) * SHt // hh); blk = res[suf][ci][:, ri].transpose(1, 0, 2)
                    if b_.shape[2] == 4 and blk.shape[2] == 4: b_[yy:yy + hh, xx:xx + ww, :] = blk
                    im.pixels.foreach_set(b_.ravel()); im.update(); im.filepath_raw = os.path.join(cfg["textures"], f"{cfg['prefix']}_{suf}.png"); im.file_format = "PNG"; im.save()
                strip = (x0, y0, Ws, SHt, W4, float(BP[:, 2].mean()), float(HP[:, 2].mean())); log("collar continuation strip painted at px (%d, %d) size %dx%d (body-mirror to head-mirror, albedo/mask/normal)" % (x0, y0, Ws, SHt))
        if cfg.get("collar_strip", True) and strip is None:
            W4 = 4096; Ws = 256; SHt = 16; fr = free_rect(Ws // 4 + 2, SHt // 4 + 2)
            if fr is None: log("collar strip: NO free texture rectangle, falling back to mirrored UVs")
            else:
                x0 = int(round(fr[0] * W4)) + 4; y0 = int(round(fr[1] * W4)) + 4
                def load_img(suffix):
                    return next((i for i in bpy.data.images if i.name.startswith(cfg["prefix"] + "_" + suffix) and "head" not in i.name), None) or bpy.data.images.load(os.path.join(cfg["textures"], f"{cfg['prefix']}_{suffix}.png"))
                outs = {}
                for suf in ("albedo", "mask", "normal"):
                    im = load_img(suf); Wi, Hi = im.size; b_ = np.empty(Wi * Hi * 4, np.float32); im.pixels.foreach_get(b_); b_ = b_.reshape(Hi, Wi, 4); outs[suf] = (im, b_, Wi, Hi)
                    if Wi != W4 or Hi != W4: log("collar strip: %s texture is %dx%d, expected 4096" % (suf, Wi, Hi))
                def col_at(suf, uv, r=3):
                    im, b_, Wi, Hi = outs[suf]; x = int((uv[0] % 1) * (Wi - 1)); y = int((uv[1] % 1) * (Hi - 1)); return b_[max(y - r, 0):y + r + 1, max(x - r, 0):x + r + 1].reshape(-1, 4).mean(0)
                lc = {suf: np.array([col_at(suf, np.array(buv[Bs[k]]) - 0.004 * gloc[k]) for k in range(len(Bs))]) for suf in ("albedo", "mask")}
                himg2 = bpy.data.images.load(os.path.join(cfg["textures"], f'{cfg["prefix"]}_head_albedo.png')); Wh, Hh = himg2.size; hb_ = np.empty(Wh * Hh * 4, np.float32); himg2.pixels.foreach_get(hb_); hb_ = hb_.reshape(Hh, Wh, 4)
                def hcol(uv, r=3):
                    x = int((uv[0] % 1) * (Wh - 1)); y = int((uv[1] % 1) * (Hh - 1)); return hb_[max(y - r, 0):y + r + 1, max(x - r, 0):x + r + 1].reshape(-1, 4).mean(0)
                HC = np.array([hcol(v_.link_loops[0][uvl_].uv) for v_ in Hobj]); lcb = lc["albedo"]; bcol_at_h = np.array([lcb[min(range(len(Bs)), key=lambda q: abs(Bt[q] - Ht[k]))] for k in range(len(Hs))])
                bad = np.linalg.norm(lab_arr(HC[:, :3]) - lab_arr(bcol_at_h[:, :3]), axis=1) > 18; HC[bad & first] = bcol_at_h[bad & first]; log("  strip dbg first=%s body-loop mean rgb %s head-loop mean rgb %s uv range body %s" % (first, np.round(lcb[:, :3].mean(0), 3), np.round(HC[:, :3].mean(0), 3), np.round(np.array([buv[i] for i in Bs]).min(0).tolist() + np.array([buv[i] for i in Bs]).max(0).tolist(), 3))); log("collar strip: head-end colours from the head skin at the neck loop (%d of %d non-skin samples replaced by body skin)" % (int(bad.sum()), len(Hs)))
                for suf in ("albedo", "mask"):
                    C = lc[suf]; colv = np.zeros((Ws, 4))
                    for c in range(Ws):
                        t = min(max((c - 1) / (Ws - 3), 0.0), 1.0); i_, j_, f_ = seg(Bt, t % 1.0)
                        colv[c] = C[i_] * (1 - f_) + C[j_] * f_ if np.hypot(*(np.array(buv[Bs[i_]]) - np.array(buv[Bs[j_]]))) <= 0.12 else (C[i_] if f_ < 0.5 else C[j_])
                    if suf == "albedo": colv = 0.5 * colv + 0.5 * np.median(colv, 0)             # soften dark/light rays from baked shadows under the chin
                    for _ in range(6): colv = (np.roll(colv, 1, 0) + 2 * colv + np.roll(colv, -1, 0)) / 4
                    colv[0] = colv[1]; colv[-1] = colv[-2]; colv[0] = colv[-1] = (colv[1] + colv[-2]) / 2
                    im, b_, Wi, Hi = outs[suf]; sc_ = Wi / W4; xx, yy, ww, hh = int(x0 * sc_), int(y0 * sc_), max(int(Ws * sc_), 2), max(int(SHt * sc_), 2)
                    if suf == "albedo":
                        colh = np.zeros((Ws, 4))
                        for c in range(Ws):
                            t = min(max((c - 1) / (Ws - 3), 0.0), 1.0); i_, j_, f_ = seg(Ht, t % 1.0); colh[c] = HC[i_] * (1 - f_) + HC[j_] * f_
                        for _ in range(2): colh = (np.roll(colh, 1, 0) + 2 * colh + np.roll(colh, -1, 0)) / 4
                        colh[0] = colh[-1] = (colh[1] + colh[-2]) / 2
                        for r_ in range(hh):
                            w_ = r_ / max(hh - 1, 1); w_ = w_ * w_ * (3 - 2 * w_); b_[yy + r_, xx:xx + ww, :] = (colv * (1 - w_) + colh * w_)[(np.arange(ww) * Ws // ww)]
                    else:
                        if first and os.path.exists(os.path.join(cfg["textures"], f'{cfg["prefix"]}_head_mask.png')):
                            hm_ = bpy.data.images.load(os.path.join(cfg["textures"], f'{cfg["prefix"]}_head_mask.png'), check_existing=True); Wm_, Hm_ = hm_.size; hmb = np.empty(Wm_ * Hm_ * 4, np.float32); hm_.pixels.foreach_get(hmb); hmb = hmb.reshape(Hm_, Wm_, 4)
                            HM = np.array([hmb[int((v_.link_loops[0][uvl_].uv[1] % 1) * (Hm_ - 1)), int((v_.link_loops[0][uvl_].uv[0] % 1) * (Wm_ - 1))] for v_ in Hobj]); colm = np.zeros((Ws, 4))
                            for c in range(Ws):
                                t = min(max((c - 1) / (Ws - 3), 0.0), 1.0); i_, j_, f_ = seg(Ht, t % 1.0); colm[c] = HM[i_] * (1 - f_) + HM[j_] * f_
                            for _ in range(4): colm = (np.roll(colm, 1, 0) + 2 * colm + np.roll(colm, -1, 0)) / 4
                            for r_ in range(hh):
                                w_ = r_ / max(hh - 1, 1); w_ = w_ * w_ * (3 - 2 * w_); b_[yy + r_, xx:xx + ww, :] = (colv * (1 - w_) + colm * w_)[(np.arange(ww) * Ws // ww)]
                            continue
                        if not first: colv[:, 3] = 0.2                       # braid sleeve: rough like hair
                        b_[yy:yy + hh, xx:xx + ww, :] = colv[(np.arange(ww) * Ws // ww)][None, :, :]
                im, b_, Wi, Hi = outs["normal"]; sc_ = Wi / W4; b_[int(y0 * sc_):int(y0 * sc_) + max(int(SHt * sc_), 2), int(x0 * sc_):int(x0 * sc_) + max(int(Ws * sc_), 2), :] = np.array([0.5, 0.5, 1.0, 1.0])
                for suf in ("albedo", "mask", "normal"):
                    im, b_, Wi, Hi = outs[suf]; im.pixels.foreach_set(b_.ravel()); im.update(); im.filepath_raw = os.path.join(cfg["textures"], f"{cfg['prefix']}_{suf}.png"); im.file_format = "PNG"; im.save()
                strip = (x0, y0, Ws, SHt, W4, float(BP[:, 2].mean()), float(HP[:, 2].mean())); log("collar strip painted into free body-texture rectangle at px (%d, %d) size %dx%d; albedo/mask copied per arc column from the body loop skin, normal flat" % (x0, y0, Ws, SHt))
        gmirror = 0.3 if not first else float(cfg.get("collar_mirror", 1.0))                      # sample the skin BELOW the body loop (mirrored), never beyond the island edge
        for f in cf:
            uvs_ = []; tvs_c = []
            for l in f.loops:
                tv_ = vt_[l.vert]; dist = float(np.linalg.norm(np.array(l.vert.co[:]) - pos_at(BP, Bt, tv_)))
                if strip is not None: tt = tv_ if tv_ > 0 else 0.0; uvs_.append(np.array([(strip[0] + 1 + tt * (strip[2] - 3) + 0.5) / strip[4], (strip[1] + 1 + min(max((l.vert.co[2] - strip[5]) / (strip[6] - strip[5]), 0.0), 1.0) * (strip[3] - 3) + 0.5) / strip[4]])); tvs_c.append(tv_)
                elif patch is not None: uvs_.append(patch + np.array([(tv_ - 0.5) * 0.010, dist * 0.10]))    # uniform skin patch, texels all inside one flat region
                else: i_, j_, f_ = seg(Bt, tv_); uvs_.append(uv_at(tv_) - gmirror * (gloc[i_] * (1 - f_) + gloc[j_] * f_) * dist)
            if strip is not None and max(tvs_c) - min(tvs_c) > 0.5:       # face crosses the arc wrap: put the low corner at t+1 (strip has the duplicate end column)
                for k_, tv2 in enumerate(tvs_c):
                    if tv2 < 0.5: uvs_[k_] = np.array([(strip[0] + 1 + (tv2 + 1.0) * (strip[2] - 3) + 0.5) / strip[4], uvs_[k_][1]])
            for k_ in range(1, 3) if (patch is None and strip is None) else ():                                       # a face straddling a body-UV island seam stays inside one island
                if np.linalg.norm(uvs_[k_] - uvs_[0]) > 0.12: uvs_[k_] = uvs_[0] + (uvs_[k_] - uvs_[0]) * 0.02
            for l, u_ in zip(f.loops, uvs_):
                l[uvl_].uv = u_.tolist()
                if first and l.vert in Hset: seam_pairs.append(list(huv0[l.vert.index]) + u_.tolist())
        log("bridge collar: %d rings, %d faces, %d new verts, %d skipped, %d inward faces flipped" % (Mrings, nf, len(newv), nskip, flips))
        return set(newv) | set(Hobj) | set(Bobj)
    huv0 = {i: list(bmx.verts[i].link_loops[0][uvl_].uv) for c in LH[:1] for e in c for i in (e.verts[0].index, e.verts[1].index)}
    bridge_vs |= do_bridge(LH[0], LB[0], True)
    if cfg.get("braid_extend") and len(LH) > 1:         # the head bust's braid is cut off at the neck plane: carry it on down the old body braid's path by repeating its last plaits (head mesh, head texture, weights from the old body braid), then taper it to a real tip
        ring_ = []; sn_ = set()
        for e in LH[1]:
            for v in e.verts:
                if v.index not in sn_: sn_.add(v.index); ring_.append(v)
        P_ = np.array([v.co[:] for v in ring_]); cb_ = P_[:, :2].mean(0); zc_ = float(P_[:, 2].mean()); R_ = float(np.hypot(P_[:, 0] - cb_[0], P_[:, 1] - cb_[1]).max())
        SV = np.array([v.co[:] for v in src_mesh.vertices]) if False else SRC_V; z_end = float(cfg["braid_end_z"]); pts_ = []
        for zb in np.arange(z_end - 0.01, zc_ + 0.001, 0.005):
            zs_ = np.abs(SV[:, 2] - zb) < 0.0025; side_ = zs_ & (np.abs(SV[:, 0]) > 0.03) & (np.abs(SV[:, 0]) < 0.07)
            if side_.sum() < 4: continue
            yref = float(SV[side_, 1].max()); m_ = zs_ & (np.abs(SV[:, 0]) < 0.03) & (SV[:, 1] > yref + float(cfg.get("braid_off", 0.003)))
            if m_.sum() >= 4: pts_.append((zb, float(np.median(SV[m_, 0])), float(np.median(SV[m_, 1]))))
        PT = np.array(pts_); log("braid path: %d bins z %.3f..%.3f, x %.3f..%.3f, y %.3f..%.3f; ring c (%.3f,%.3f) z %.3f R %.4f" % (len(PT), PT[:, 0].min(), PT[:, 0].max(), PT[:, 1].min(), PT[:, 1].max(), PT[:, 2].min(), PT[:, 2].max(), cb_[0], cb_[1], zc_, R_))
        log("braid path bins: " + " ".join("%.3f:(%.3f,%.3f)" % tuple(r) for r in PT))
        PT = PT[np.abs(PT[:, 2] - np.median(PT[:, 2])) < float(cfg.get("braid_path_tol", 0.012))]; k_ = np.ones(3) / 3.0
        sm = lambda a_: np.convolve(np.pad(a_, 1, mode="edge"), k_, mode="valid")
        PX, PY = sm(PT[:, 1]), sm(PT[:, 2]); zlo_ = float(PT[:, 0].min())
        off_ = cb_ - np.array([np.interp(zc_, PT[:, 0], PX), np.interp(zc_, PT[:, 0], PY)])
        def path_raw(z): z = max(z, zlo_); return np.array([np.interp(z, PT[:, 0], PX), np.interp(z, PT[:, 0], PY)]) + off_
        BK = np.array([v.co[:] for v in bmx.verts if v.index < nb_v and abs(v.co.x) < 0.03 and zlo_ - 0.03 < v.co.z < zc_ + 0.02])           # the body's back, so the braid hangs clear of the skin instead of through it
        lz_ = np.arange(zlo_ - 0.02, zc_ + 0.001, 0.005); ly_ = []
        for zq in lz_:
            mq = np.abs(BK[:, 2] - zq) < 0.01
            need = (float(BK[mq, 1].max()) + float(cfg.get("braid_radius", 0.0085)) + float(cfg.get("braid_clear", 0.003))) if mq.any() else -9.0
            ly_.append(max(0.0, need - float(path_raw(zq)[1])))
        ly_ = np.array(ly_)
        for _ in range(3): ly_ = np.convolve(np.pad(ly_, 2, mode="edge"), np.ones(5) / 5.0, mode="valid")
        def path_xy(z):
            lift = float(np.interp(z, lz_, ly_)) * float(np.clip((zc_ - z) / 0.03, 0.0, 1.0))           # no lift at the root, full lift 3 cm below it
            return path_raw(z) + np.array([0.0, lift])
        log("braid lifted off the back by up to %.4f m" % float((ly_ * np.clip((zc_ - lz_) / 0.03, 0, 1)).max()))
        Ls = float(cfg.get("braid_seg", 0.03)); ov = float(cfg.get("braid_overlap", 0.005))
        segv = {v.index for v in bmx.verts if v.index >= nb_v and zc_ - 1e-4 <= v.co.z <= zc_ + Ls and np.hypot(v.co.x - cb_[0], v.co.y - cb_[1]) <= float(cfg.get("braid_rad", 1.25)) * R_}
        segf = [f for f in bmx.faces if all(v.index in segv for v in f.verts)]
        if cfg.get("braid_edge_filter"):                    # loose hair flaps beside the braid are long thin triangles: drop faces with an edge much longer than the segment's typical one
            mx_ = np.array([max(e.calc_length() for e in f.edges) for f in segf]); lim_ = float(cfg["braid_edge_filter"]) * float(np.median(mx_)); n0 = len(segf); segf = [f for f, m in zip(segf, mx_) if m <= lim_]
            log("braid edge filter: %d of %d faces kept (limit %.4f)" % (len(segf), n0, lim_))
        if cfg.get("braid_uv_filter", False):                # keep only faces from the braid's own texture island (neck-skin / loose-hair faces beside the braid use other islands)
            uvl2 = bmx.loops.layers.uv.active; core = [f for f in segf if all(np.hypot(v.co.x - cb_[0], v.co.y - cb_[1]) <= 0.95 * R_ for v in f.verts)]
            cu = np.array([np.mean([l[uvl2].uv[:] for l in f.loops], 0) for f in core]); lo_, hi_ = np.percentile(cu, 2, 0), np.percentile(cu, 98, 0); mg = float(cfg.get("braid_uv_margin", 0.01))
            n0 = len(segf); segf = [f for f in segf if all(lo_[i] - mg <= np.mean([l[uvl2].uv[i] for l in f.loops]) <= hi_[i] + mg for i in (0, 1))]
            log("braid uv filter: %d of %d faces kept (uv box %s..%s)" % (len(segf), n0, np.round(lo_, 3).tolist(), np.round(hi_, 3).tolist()))
        topv = [v.co.z for f in segf for v in f.verts if v.co.z > zc_ + Ls - 0.004]; zt_ = float(np.mean(topv)) if topv else zc_ + Ls; Leff = zt_ - zc_
        ct_ = np.array([np.mean([v.co[i] for f in segf for v in f.verts if v.co.z > zc_ + Ls - 0.004]) for i in (0, 1)])
        log("braid segment: ring %d verts, %d faces, height %.4f" % (len(ring_), len(segf), Leff))
        step = Leff - ov; ncp = int(np.ceil((zc_ - z_end) / step)); tl = float(cfg.get("braid_taper_len", 0.025)); tmin = float(cfg.get("braid_tip", 0.1))
        newv = []; base = {v.index: v.co.copy() for f in segf for v in f.verts}; dl_ = bmx.verts.layers.deform.verify(); gidx = {g.name: g.index for g in body.vertex_groups}; nnew = 0
        for k in range(1, ncp + 1):
            ret = bmesh.ops.duplicate(bmx, geom=segf); vm = ret["vert_map"]; last = (k == ncp); zbot_new = zc_ - k * step
            for vo, vn in vm.items():
                if not isinstance(vo, bmesh.types.BMVert) or vo.index not in base: continue
                o = base[vo.index]; h = (o.z - zc_) / Leff; zn = o.z - k * step
                ax_o = cb_ + (ct_ - cb_) * h; rs = 1.0 - float(cfg.get("braid_neck_in", 0.14)) * min(max((h - float(cfg.get("braid_neck_h", 0.55))) / (1.0 - float(cfg.get("braid_neck_h", 0.55))), 0.0), 1.0) ** 1.5
                if last: tt = min(max((zn - zbot_new) / tl, 0.0), 1.0); rs *= tmin + (1 - tmin) * tt * tt * (3 - 2 * tt)
                xy = path_xy(zn) + (np.array([o.x, o.y]) - ax_o) * rs; vn.co = (float(xy[0]), float(xy[1]), float(zn))
                acc = {}
                for _, idx, dist in tree.find_n(vn.co, 6):
                    wgt = 1.0 / (dist + 0.002) ** 2
                    for g in SRC_G[idx]: acc[g[0]] = acc.get(g[0], 0) + g[1] * wgt
                tot = sum(acc.values()) or 1.0; top = sorted(acc.items(), key=lambda kv: -kv[1])[:4]; tt_ = sum(w for _, w in top) or 1.0
                vn[dl_].clear()
                if cfg.get("braid_head_weights", True): vn[dl_][gidx["mixamorig:Head"]] = 1.0                 # the braid belongs to the head bone only, so it never follows the spine/hips (and corrodes from the hair)
                else:
                    for n_, w_ in top: vn[dl_][gidx[n_]] = w_ / tt_
                newv.append(vn); nnew += 1
            if last:
                tip = [vn for vo, vn in vm.items() if isinstance(vo, bmesh.types.BMVert) and vo.index in base and base[vo.index].z < zc_ + 1e-4]
                cx_ = np.mean([v.co.x for v in tip]); cy_ = np.mean([v.co.y for v in tip]); bmesh.ops.pointmerge(bmx, verts=tip, merge_co=(cx_, cy_, zbot_new - float(cfg.get("braid_tip_drop", 0.008))))
        bmx.verts.ensure_lookup_table(); bmx.faces.ensure_lookup_table()
        if cfg.get("braid_spike_r"):                         # the plait junctions throw out thin flaps (the 'centipede legs'): drop every face that reaches further from the braid axis than the plait itself
            sr_ = float(cfg["braid_spike_r"]); nv_ = {v for v in newv if v.is_valid}
            zb_ = {}
            for v in nv_: zb_.setdefault(int(round(v.co.z / 0.004)), []).append((v.co.x, v.co.y))
            cb2_ = {k: np.median(np.array(a_), axis=0) for k, a_ in zb_.items()}                   # the plait's real centre per 4 mm slice (it is not exactly on the path)
            def far_(v):
                if v not in nv_: return False
                c2 = cb2_[int(round(v.co.z / 0.004))]; return np.hypot((v.co.x - c2[0]) / float(cfg.get('braid_spike_rx', 1.3)), v.co.y - c2[1]) > sr_      # elliptical: the plait is wider across than front-to-back, and the flaps stick out front-to-back
            bad_ = [f for f in bmx.faces if any(far_(v) for v in f.verts)]
            bmesh.ops.delete(bmx, geom=bad_, context="FACES"); orph_ = [v for v in nv_ if v.is_valid and not v.link_faces]
            if orph_: bmesh.ops.delete(bmx, geom=orph_, context="VERTS")
            fs_ = [f for f in bmx.faces if f.is_valid and any(v in nv_ for v in f.verts)]; seen_ = set(); shard_ = []
            for f0 in fs_:                                   # what is left of a deleted flap is a few loose faces: drop every small piece cut off from its plait copy
                if f0.index in seen_: continue
                comp_ = [f0]; seen_.add(f0.index); st_ = [f0]
                while st_:
                    f1 = st_.pop()
                    for v in f1.verts:
                        for f2 in v.link_faces:
                            if f2.index not in seen_: seen_.add(f2.index); comp_.append(f2); st_.append(f2)
                if len(comp_) < int(cfg.get("braid_min_piece", 60)): shard_ += comp_
            if shard_: bmesh.ops.delete(bmx, geom=list({f for f in shard_ if f.is_valid}), context="FACES")
            orph_ += [v for v in bmx.verts if v.index >= nb_v and v.is_valid and not v.link_faces and v in nv_]
            if shard_: bmesh.ops.delete(bmx, geom=[v for v in {v for v in nv_ if v.is_valid and not v.link_faces}], context="VERTS")
            log("braid shards removed: %d faces" % len(shard_))
            bmx.verts.ensure_lookup_table(); bmx.faces.ensure_lookup_table(); log("braid spike filter: %d faces and %d loose verts removed (radius limit %.4f)" % (len(bad_), len(orph_), sr_))
        if cfg.get("braid_head_weights", True):             # and the head braid's own last stretch above the ring, so the join is all Head too
            nroot = 0
            for v in bmx.verts:
                if v.index >= nb_v and v.co.z < zc_ + 0.03 and np.hypot(v.co.x - path_xy(v.co.z)[0], v.co.y - path_xy(v.co.z)[1]) < 0.0125 and v.co.y > 0.049:
                    v[dl_].clear(); v[dl_][gidx["mixamorig:Head"]] = 1.0; nroot += 1
            log("braid root: %d verts set to Head only" % nroot)
        log("braid extended: %d copies of the last %.3f m (step %.3f), %d new verts, down to z %.3f (target %.3f)" % (ncp, Leff, step, nnew, zc_ - ncp * step, z_end))
    if cfg.get("drop_body_braid") and not cfg.get("braid_extend") and len(LH) > 1:     # close the head braid's open lower end: taper its last stretch and collapse the cut ring to a point
        vs_ = []; sn_ = set()
        for e in LH[1]:
            for v in e.verts:
                if v.index not in sn_: sn_.add(v.index); vs_.append(v)
        P_ = np.array([v.co[:] for v in vs_]); c_ = P_.mean(0); R_ = float(np.hypot(P_[:, 0] - c_[0], P_[:, 1] - c_[1]).max()); L_ = float(cfg.get("braid_taper_len", 0.04)); tmin = float(cfg.get("braid_tip", 0.12)); nt = 0
        for v in bmx.verts:
            if v.index < nb_v or v.co.z < c_[2] - 0.002 or v.co.z > c_[2] + L_: continue
            d = np.hypot(v.co.x - c_[0], v.co.y - c_[1])
            if d > 1.8 * R_: continue
            t = min(max((v.co.z - c_[2]) / L_, 0.0), 1.0); k = tmin + (1 - tmin) * t * t * (3 - 2 * t)
            v.co.x = c_[0] + (v.co.x - c_[0]) * k; v.co.y = c_[1] + (v.co.y - c_[1]) * k; nt += 1
        bmesh.ops.pointmerge(bmx, verts=[v for v in vs_ if v.is_valid], merge_co=(c_[0], c_[1], c_[2] - float(cfg.get("braid_tip_drop", 0.006))))
        log("head braid end tapered: %d verts over %.3f, ring of %d verts merged to a tip (ring radius %.4f)" % (nt, L_, len(vs_), R_))
    for k_ in range(1, 1 if cfg.get("drop_body_braid") else min(len(LH), len(LB), 2)):                          # second-largest loop pair = the braid: head braid stub to body braid
        if len(LH[k_]) >= 12 and len(LB[k_]) >= 12 and abs(len(LH[k_]) - len(LB[k_])) <= 0.5 * max(len(LH[k_]), len(LB[k_])): bridge_vs |= do_bridge(LH[k_], LB[k_], False)
    bmx.verts.index_update(); bridge_vs = {v.index for v in bridge_vs}
    bmx.to_mesh(me); bmx.free(); me.update()
    json.dump({"pairs": seam_pairs, "hair_uv": hair_uv if cfg.get("body_beard_clean") else []}, open(os.path.join(OUT, f'{cfg["char"]}_seam_uv.json'), "w"))
def neck_smooth():
    """Soften the ledge where the head's neck tube meets the body: radius-based position smoothing (the Tripo meshes are triangle soups, so mesh-connectivity Laplacian would tear them) over a band around the seam."""
    ns = cfg["neck_smooth"]; zc = float(ns["z"]); band = float(ns.get("band", 0.03)); rad = float(ns.get("r", 0.012)); its = int(ns.get("iter", 5)); k = float(ns.get("k", 0.6))
    hv = set()
    for pl in me.polygons:
        if pl.material_index == 1: hv.update(pl.vertices)
    V = np.array([v.co[:] for v in me.vertices]); dz = np.abs(V[:, 2] - zc)
    skip = np.array([(i in hv) and V[i, 1] > float(ns.get("hair_y", 0.06)) and abs(V[i, 0]) < float(ns.get("hair_x", 0.03)) for i in range(len(V))])
    sel = np.where((dz < band + rad) & ~skip)[0]
    w = np.clip(1.0 - np.clip((dz - 0.5 * band) / (0.5 * band), 0.0, 1.0), 0.0, 1.0); w = w * w * (3 - 2 * w)
    kd = kdtree.KDTree(len(sel))
    moved = 0.0
    for it in range(its):
        for j, i in enumerate(sel): kd.insert(Vector(V[i]), j)
        kd.balance(); newP = V.copy()
        for j, i in enumerate(sel):
            if w[i] <= 0: continue
            nb = [V[sel[jj]] for _, jj, _ in kd.find_range(Vector(V[i]), rad)]
            if len(nb) < 3: continue
            newP[i] = V[i] + w[i] * k * (np.mean(nb, axis=0) - V[i])
        moved = max(moved, float(np.abs(newP - V).max())); V = newP; kd = kdtree.KDTree(len(sel))
    for i in sel: me.vertices[i].co = Vector(V[i])
    me.update(); log("neck smooth: %d verts over z %.3f +- %.3f, r %.3f, %d iterations, max step %.4f" % (len(sel), zc, band, rad, its, moved))
if cfg.get("neck_smooth"): neck_smooth()
def ear_keep(P, xc=-0.004, cx=0.048, cy=0.042, cz=0.853, rx=0.014, ry=0.020, rz=0.035, fall=1.1):
    """0 inside an ellipsoid around each ear, 1 outside, smooth between: the ears must not be treated as part of the neck outline."""
    out = np.ones(len(P))
    for sg in (-1, 1):
        d = np.sqrt(((P[:, 0] - (xc + sg * cx)) / rx) ** 2 + ((P[:, 1] - cy) / ry) ** 2 + ((P[:, 2] - cz) / rz) ** 2)
        t = np.clip((d - 1.0) / fall, 0, 1); out = np.minimum(out, t * t * (3 - 2 * t))
    return out
def neck_loft():
    """Replace the shelf/flap/drum where the head's neck tube meets the body with a smooth radial loft between the neck outline just below the join and the (slimmed) outline above it. See neckloft.py."""
    import neckloft
    nl = cfg["neck_loft"]; V = np.array([v.co[:] for v in me.vertices]); xc, yc = float(nl.get("cx", -0.004)), float(nl.get("cy", 0.04))
    braid = (np.abs(V[:, 0] - xc) < float(nl.get("braid_x", 0.016))) & (V[:, 1] > float(nl.get("braid_y", 0.086)))
    P = neckloft.loft(V, z0=float(nl.get("z0", 0.77)), z1=float(nl.get("z1", 0.85)), r1_scale=float(nl.get("r1_scale", 0.84)), top=float(nl.get("top", 0.03)), c=(xc, yc), braid=braid, keep=ear_keep(V, xc=xc), verbose=False)
    for v, q in zip(me.vertices, P): v.co = Vector(q)
    me.update(); log("neck loft: %d verts moved, max shift %.4f" % (int((np.abs(P - V).max(1) > 1e-5).sum()), float(np.abs(P - V).max())))
    if nl.get("tip_edge"):                              # the scan leaves single vertices dragged out behind the neck (long thin skin triangles with one far corner = the 'spikes'): lay those corners back onto the neck surface; faces stay, so no holes
        zl, zh = float(nl.get("tip_z0", 0.775)), float(nl.get("tip_z1", 0.83)); yb = float(nl.get("tip_y", 0.0845)); le = float(nl["tip_edge"]); fix = set()
        for pl in me.polygons:
            if pl.material_index != 1: continue
            vs = [me.vertices[i] for i in pl.vertices]; c = sum((v.co for v in vs), Vector()) / len(vs)
            if not (zl <= c.z <= zh and abs(c.x - xc) < 0.06 and c.y > 0.07): continue
            if max((vs[i].co - vs[(i + 1) % len(vs)].co).length for i in range(len(vs))) > le: fix.update(v.index for v in vs if v.co.y > yb + 0.002)
        for i in fix: me.vertices[i].co.y = yb
        me.update(); log("neck loft: %d stray tip vertices laid back onto the neck surface (y <= %.4f)" % (len(fix), yb))
if cfg.get("neck_loft"): neck_loft()
def neck_slim():
    """Narrow the neck sideways (and a little front-to-back) behind the jaw: the scan's neck is wider than the jaw. Smooth falloff in z (full between z_full and z_hold, eased out above), away from the front (beard/jaw/throat), and away from the trapezius slope, so no ledges."""
    ns = cfg["neck_slim"]; xc, yc = float(ns.get("cx", -0.004)), float(ns.get("cy", 0.045))
    kx, ky = float(ns.get("kx", 0.70)), float(ns.get("ky", 0.85))
    zl, zf, zh, ze = (float(ns.get(k, d)) for k, d in (("z_lo", 0.755), ("z_full", 0.800), ("z_hold", 0.835), ("z_end", 0.900)))
    ya, yb = float(ns.get("y_a", -0.005)), float(ns.get("y_b", 0.035)); xa, xb = float(ns.get("ax_a", 0.068)), float(ns.get("ax_b", 0.098))
    ek = ear_keep(np.array([v.co[:] for v in me.vertices]), xc=xc)
    zsh, zse = float(ns.get("z_side_hold", 0.805)), float(ns.get("z_side_end", 0.830)); by0, by1 = float(ns.get("back_y0", 0.052)), float(ns.get("back_y1", 0.072))
    ss = lambda t: (lambda u: u * u * (3 - 2 * u))(min(max(t, 0.0), 1.0)); moved = 0
    for v in me.vertices:
        z = v.co.z
        if not (zl < z < ze): continue
        up = ss((z - zl) / (zf - zl)); dx = v.co.x - xc; dy = v.co.y - yc
        wz_all = up * (1 - ss((z - zsh) / (zse - zsh)))                       # the neck proper: everywhere, ends below the ears/jaw
        wz_back = up * (1 - ss((z - zh) / (ze - zh))) * ss((v.co.y - by0) / (by1 - by0))   # above that only the nape behind the ears, so ears and head sides keep their shape
        wf = ss((v.co.y - ya) / (yb - ya)); wl = 1 - ss((abs(dx) - xa) / (xb - xa)); w = max(wz_all, wz_back) * wf * wl * ek[v.index]
        if w < 1e-4: continue
        v.co.x = xc + dx * (1 - (1 - kx) * w)
        if v.co.y > yc: v.co.y = yc + dy * (1 - (1 - ky) * w)
        moved += 1
    me.update(); log("neck slim: %d verts narrowed (kx %.2f ky %.2f)" % (moved, kx, ky))
if cfg.get("neck_slim"): neck_slim()
def trap_weights():
    """The head-weight copy leaves the trapezius slope skinned heavily to Neck/Head well outside the neck column, so when the neck or head moves the slope pinches into a pointed ridge (the 'shoulder-blade spike'). Fade Neck/Head weight out with lateral distance from the neck axis and hand it to Spine2 and the shoulder bone."""
    tw = cfg["trap_weights"]; xc = float(tw.get("cx", -0.004)); x0 = float(tw.get("x0", 0.035)); x1 = float(tw.get("x1", 0.075)); zlo, zhi = float(tw.get("z0", 0.69)), float(tw.get("z1", 0.80)); kN = float(tw.get("neck_keep", 0.25)); kH = float(tw.get("head_keep", 0.0))
    gi = {g.name: g.index for g in body.vertex_groups}; gn = {i: n for n, i in gi.items()}; N, Hd, S2 = "mixamorig:Neck", "mixamorig:Head", "mixamorig:Spine2"; moved = 0
    for v in me.vertices:
        z = v.co.z; ax = abs(v.co.x - xc)
        if not (zlo <= z <= zhi) or ax <= x0 or v.co.y < 0.0: continue
        t = min(max((ax - x0) / (x1 - x0), 0.0), 1.0); g = t * t * (3 - 2 * t)
        w = {gn[q.group]: q.weight for q in v.groups}; sh = "mixamorig:" + ("LeftShoulder" if v.co.x > 0 else "RightShoulder")
        dn = w.get(N, 0.0) * (1 - kN) * g; dh = w.get(Hd, 0.0) * (1 - kH) * g; give = dn + dh
        if give < 1e-4: continue
        if N in w: w[N] -= dn
        if Hd in w: w[Hd] -= dh
        w[S2] = w.get(S2, 0.0) + give * 0.6; w[sh] = w.get(sh, 0.0) + give * 0.4
        top = sorted(((n, x) for n, x in w.items() if x > 1e-5), key=lambda kv: -kv[1])[:4]; tt = sum(x for _, x in top)
        for q in list(v.groups): body.vertex_groups[q.group].remove([v.index])
        for n, x in top: body.vertex_groups[n].add([v.index], x / tt, "REPLACE")
        moved += 1
    log("trap weights: %d trapezius/shoulder-top verts had Neck/Head weight faded out" % moved)
if cfg.get("trap_weights"): trap_weights()
def scapula_weights():
    """Scan weights give the scapula/shoulder-top skin (9-11 cm from the spine) ~45% UpperArm. When the arm swings back that skin is dragged up into a pointed peak. Fade UpperArm weight out toward the spine on the back side and hand it to Spine2 and the shoulder (clavicle) bone."""
    sw = cfg["scapula_weights"]; xc = float(sw.get("cx", -0.004)); a0, a1 = float(sw.get("x0", 0.08)), float(sw.get("x1", 0.17)); zlo, zhi = float(sw.get("z0", 0.62)), float(sw.get("z1", 0.79)); y0 = float(sw.get("y0", 0.0)); ksp = float(sw.get("spine_share", 0.5))
    gi = {g.name: g.index for g in body.vertex_groups}; gn = {i: n for n, i in gi.items()}; moved = 0
    for v in me.vertices:
        ax = abs(v.co.x - xc)
        if v.co.y < y0 or not (zlo <= v.co.z <= zhi) or ax >= a1: continue
        side = "Left" if v.co.x > xc else "Right"; A = "mixamorig:%sArm" % side; Sh = "mixamorig:%sShoulder" % side; S2 = "mixamorig:Spine2"
        w = {gn[q.group]: q.weight for q in v.groups}
        if w.get(A, 0.0) < 1e-3: continue
        t = min(max((ax - a0) / (a1 - a0), 0.0), 1.0); keep = t * t * (3 - 2 * t)
        # fade in the vertical direction too so the edge of the region doesn't leave a step
        e = min((v.co.z - zlo) / 0.025, (zhi - v.co.z) / 0.025, 1.0); keep = 1 - (1 - keep) * max(e, 0.0)
        give = w[A] * (1 - keep)
        if give < 1e-4: continue
        w[A] -= give; w[S2] = w.get(S2, 0.0) + give * ksp; w[Sh] = w.get(Sh, 0.0) + give * (1 - ksp)
        top = sorted(((n_, x) for n_, x in w.items() if x > 1e-5), key=lambda kv: -kv[1])[:4]; tt = sum(x for _, x in top)
        for q in list(v.groups): body.vertex_groups[q.group].remove([v.index])
        for n_, x in top: body.vertex_groups[n_].add([v.index], x / tt, "REPLACE")
        moved += 1
    log("scapula weights: %d verts had UpperArm weight faded out near the spine" % moved)
if cfg.get("scapula_weights"): scapula_weights()
def back_weight_smooth():
    """The upper-back skin weights change abruptly where the scapula/shoulder-bone skin meets the Spine2 skin, so when the shoulder rolls back in an animation the blade folds into a sharp straight crease (the 'pointy shoulder blade'). Blend the weights over a wider spatial neighbourhood, back-side only, away from the arm and the neck."""
    bw = cfg["back_weight_smooth"]; xc = float(bw.get("cx", -0.004)); r = float(bw.get("radius", 0.03)); it = int(bw.get("iterations", 3)); k = float(bw.get("strength", 0.85))
    ax0, ax1 = float(bw.get("ax0", 0.03)), float(bw.get("ax1", 0.16)); zlo, zhi = float(bw.get("z0", 0.60)), float(bw.get("z1", 0.80)); y0 = float(bw.get("y0", 0.02))
    gn = {g.index: g.name for g in body.vertex_groups}; n = len(me.vertices); tree_ = kdtree.KDTree(n)
    for v in me.vertices: tree_.insert(v.co, v.index)
    tree_.balance()
    W = [{gn[q.group]: q.weight for q in v.groups} for v in me.vertices]
    sel = [v.index for v in me.vertices if y0 <= v.co.y and zlo <= v.co.z <= zhi and ax0 <= abs(v.co.x - xc) <= ax1]
    nb = {i: [(j, d) for (_, j, d) in tree_.find_range(me.vertices[i].co, r)] for i in sel}
    for _ in range(it):
        new = {}
        for i in sel:
            acc = {}; tot = 0.0
            for j, d in nb[i]:
                g = math.exp(-(d / (0.5 * r)) ** 2); tot += g
                for b, x in W[j].items(): acc[b] = acc.get(b, 0.0) + g * x
            if tot <= 0: continue
            # edge falloff so the smoothed zone blends into untouched skin
            e = min((abs(me.vertices[i].co.x - xc) - ax0) / 0.02, (ax1 - abs(me.vertices[i].co.x - xc)) / 0.02, (me.vertices[i].co.z - zlo) / 0.02, (zhi - me.vertices[i].co.z) / 0.02, 1.0); a = k * max(e, 0.0)
            mix = {b: (1 - a) * W[i].get(b, 0.0) + a * acc.get(b, 0.0) / tot for b in set(W[i]) | set(acc)}
            top = sorted(((b, x) for b, x in mix.items() if x > 1e-4), key=lambda kv: -kv[1])[:4]; tt = sum(x for _, x in top)
            new[i] = {b: x / tt for b, x in top}
        for i, w in new.items(): W[i] = w
    for i in sel:
        v = me.vertices[i]
        for q in list(v.groups): body.vertex_groups[q.group].remove([i])
        for b, x in W[i].items(): body.vertex_groups[b].add([i], x, "REPLACE")
    log("back weight smooth: %d upper-back verts, radius %.3f x%d" % (len(sel), r, it))
if cfg.get("back_weight_smooth"): back_weight_smooth()
def finger_skin():
    """Tripo's source rig weights the whole hand to the Hand bone, so the finger bones deform nothing and hands can't close. Re-skin the hand vertices to the finger chains by distance to each bone segment."""
    gi = {g.name: g.index for g in body.vertex_groups}; wm = arm.matrix_world; total = 0
    def bpos(n): return np.array((wm @ arm.data.bones[n].head_local)[:])
    def sdist(a, b, p):
        ab = b - a; t = min(max(float((p - a) @ ab) / max(float(ab @ ab), 1e-12), 0.0), 1.0); return float(np.linalg.norm(p - (a + t * ab)))
    for side in ("Left", "Right"):
        P = "mixamorig:" + side + "Hand"
        if P not in gi: continue
        fingers = {}
        for fn in ("Thumb", "Index", "Middle", "Ring", "Pinky"):
            names = [P + fn + str(i) for i in (1, 2, 3, 4)]
            if all(n in arm.data.bones for n in names): fingers[fn] = (names, [bpos(n) for n in names])
        if len(fingers) < 5: continue
        for fn, (names, _) in fingers.items():
            for n in names[:3]:
                if n not in body.vertex_groups: body.vertex_groups.new(name=n)
        gname = {g.index: g.name for g in body.vertex_groups}
        for v in me.vertices:
            old = {gname[g.group]: g.weight for g in v.groups}
            if old.get(P, 0.0) < 0.3: continue
            p = np.array(v.co[:]); dfs = {}; dsegs = {}
            for fn, (names, pts) in fingers.items():
                ds = [sdist(pts[k], pts[k + 1], p) for k in range(3)]; dsegs[fn] = ds; dfs[fn] = min(ds)
            dmin = min(dfs.values())
            if dmin > FINGER_REACH: continue
            wf = {fn: math.exp(-(d - dmin) / 0.003) for fn, d in dfs.items()}; tw = sum(wf.values()); wf = {fn: w / tw for fn, w in wf.items()}
            hand_share = 0.0; acc = {}
            for fn, (names, pts) in fingers.items():
                if wf[fn] < 1e-3: continue
                dr = pts[1] - pts[0]; dr = dr / (np.linalg.norm(dr) + 1e-12); tf = float((p - pts[0]) @ dr)
                hw = min(max((0.010 - tf) / 0.020, 0.0), 1.0); hw = hw * hw * (3 - 2 * hw)
                hand_share += wf[fn] * hw
                ds = dsegs[fn]; dm = min(ds); sw = [math.exp(-(d - dm) / 0.0035) for d in ds]; st = sum(sw)
                for k in range(3): acc[names[k]] = acc.get(names[k], 0.0) + wf[fn] * (1 - hw) * sw[k] / st
            for n, w in old.items(): acc[n] = acc.get(n, 0.0) + w * hand_share
            top = sorted(acc.items(), key=lambda kv: -kv[1])[:4]; tt = sum(w for _, w in top) or 1.0
            for g in list(v.groups): body.vertex_groups[g.group].remove([v.index])
            for n, w in top: body.vertex_groups[n].add([v.index], w / tt, "REPLACE")
            total += 1
    log("finger skinning: %d hand vertices re-weighted to finger bones" % total)
def thumb_refit():
    """The rig's thumb chain overshoots the modelled thumb (it runs on along the arm axis and ends ~3 cm past the mesh tip), so the thumb tip skins to the wrong joints and stretches into a needle when the hand closes. Re-lay Thumb1..4 on a straight line from the existing Thumb1 head to the mesh's thumb tip (the most forward hand vertex)."""
    gi = {g.name: g.index for g in body.vertex_groups}; done = 0
    for side in ("Left", "Right"):
        P = "mixamorig:" + side + "Hand"; ns = [P + "Thumb" + str(i) for i in (1, 2, 3, 4)]
        if P not in gi or not all(n in arm.data.bones for n in ns): continue
        sgn = 1.0 if side == "Left" else -1.0; hv = []
        for v in me.vertices:
            if abs(v.co.x) > 0.3 and v.co.x * sgn > 0 and any(g.group == gi[P] and g.weight >= 0.3 for g in v.groups): hv.append(np.array(v.co[:]))
        if len(hv) < 50: continue
        H = np.array(hv); tip = H[np.argsort(H[:, 1])[:6]].mean(0)
        bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode="EDIT"); eb = arm.data.edit_bones
        old = [np.array(eb[n].head[:]) for n in ns] + [np.array(eb[ns[3]].tail[:])]; base = old[0]; lens = np.array([np.linalg.norm(old[k + 1] - old[k]) for k in range(4)]); fr = np.concatenate([[0.0], np.cumsum(lens) / lens.sum()])
        pts = [base + (tip - base) * f for f in fr]
        for k, n in enumerate(ns):
            eb[n].use_connect = False; eb[n].head = Vector(pts[k]); eb[n].tail = Vector(pts[k + 1])
        bpy.ops.object.mode_set(mode="OBJECT"); bpy.context.view_layer.objects.active = body; done += 1
        log("thumb refit %s: chain end moved %.4f -> %.4f from the mesh tip" % (side, float(np.linalg.norm(old[4] - tip)), 0.0))
    return done
if cfg.get("thumb_refit", True): thumb_refit()
FINGER_REACH = 0.03
if cfg.get("finger_skin", True): finger_skin()
def hand_fit():
    sys.path.insert(0, cfg["hand_fit"].get("unity_tools", "B:/Users/confo/repos/unity-tools"))
    from unity_tools.blender_lib import finger_fit
    from unity_tools.hand import config as hand_config
    fit = dict(hand_config.FIT_DEFAULTS, **cfg["hand_fit"].get("fit", {}))
    names = ("Thumb", "Index", "Middle", "Ring", "Pinky")
    for side, sign in (("Left", 1), ("Right", -1)):
        P = "mixamorig:" + side + "Hand"
        hand = hand_config.parse_hand(side, {"armature": arm.name, "mesh": body.name, "palm_bone": P, "palm_sign": sign,
                                             "fingers": {n.lower(): [P + n + str(i) for i in (1, 2, 3)] for n in names},
                                             "tips": {n.lower(): P + n + "4" for n in names}, "order": [n.lower() for n in names]})
        finger_fit.fit_hand(hand, fit)
    bpy.context.view_layer.objects.active = body
    log("hand fit: rest hand spaced and finger chains refitted for both hands")
if cfg.get("hand_fit"): hand_fit()
nfix = 0                                              # the body cut interpolates weights between two source verts (up to 8 groups): clamp every vertex to 4 influences, renormalised
for v in me.vertices:
    gl = [(g.group, g.weight) for g in v.groups if g.weight > 1e-5]
    if len(gl) > 4:
        top = sorted(gl, key=lambda x: -x[1])[:4]; tot = sum(w for _, w in top)
        for gi, _ in gl: body.vertex_groups[gi].remove([v.index])
        for gi, w in top: body.vertex_groups[gi].add([v.index], w / tot, "REPLACE")
        nfix += 1
log("weights: %d vertices clamped to 4 influences" % nfix)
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
