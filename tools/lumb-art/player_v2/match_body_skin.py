"""Tone the INSTALLED body albedo to the locked head at the neck, and the hands to the forearm at the wrist. Heads are never written.
Usage: blender -b --python match_body_skin.py -- <Assets/Art/Player> <untouched_albedo_dir> <out_dir>"""
import sys, os, bpy
import numpy as np
from mathutils import kdtree

root, source, out = sys.argv[sys.argv.index("--") + 1:]
NECK_REACH = 0.03
WRIST_BAND = 0.035
MAX_DARKEN = 4.0
M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
WHITE = np.array([0.95047, 1, 1.08883])


def rgb2lab(a):
    a = a / 255.0
    a = np.where(a > 0.04045, ((a + 0.055) / 1.055) ** 2.4, a / 12.92)
    xyz = a @ M.T / WHITE
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def lab2rgb(l):
    fy = (l[..., 0] + 16) / 116
    f = lambda t: np.where(t ** 3 > 0.008856, t ** 3, (t - 16 / 116) / 7.787)
    xyz = np.stack([f(fy + l[..., 1] / 500), f(fy), f(fy - l[..., 2] / 200)], -1) * WHITE
    a = np.clip(xyz @ np.linalg.inv(M).T, 0, 1)
    a = np.where(a > 0.0031308, 1.055 * a ** (1 / 2.4) - 0.055, 12.92 * a)
    return np.clip(a, 0, 1) * 255


def load(path):
    img = bpy.data.images.load(os.path.abspath(path))
    w, h = img.size
    a = np.empty(w * h * 4, np.float32)
    img.pixels.foreach_get(a)
    return a.reshape(h, w, 4)


def save(a, path):
    img = bpy.data.images.new("out", a.shape[1], a.shape[0], alpha=True)
    img.pixels.foreach_set(np.ascontiguousarray(a, np.float32).ravel())
    img.filepath_raw = os.path.abspath(path)
    img.file_format = "PNG"
    img.save()


def sample(tex, uv, r):
    h, w = tex.shape[:2]
    x, y = int(uv[0] * w) % w, int(uv[1] * h) % h
    return tex[max(y - r, 0):y + r + 1, max(x - r, 0):x + r + 1, :3].reshape(-1, 3).mean(0) * 255


def raster(me, V, hand_w, size):
    pos = np.zeros((size, size, 3), np.float32)
    hand = np.zeros((size, size), np.float32)
    used = np.zeros((size, size), bool)
    uvs = me.uv_layers.active.data
    me.calc_loop_triangles()
    for tri in me.loop_triangles:
        if tri.material_index != 0:
            continue
        t = np.array([uvs[li].uv[:] for li in tri.loops]) * size - 0.5
        lo = np.maximum(np.floor(t.min(0)).astype(int) - 2, 0)
        hi = np.minimum(np.ceil(t.max(0)).astype(int) + 3, size)
        gx, gy = np.meshgrid(np.arange(lo[0], hi[0]), np.arange(lo[1], hi[1]))
        e1, e2 = t[1] - t[0], t[2] - t[0]
        den = e1[0] * e2[1] - e1[1] * e2[0]
        if abs(den) < 1e-9 or gx.size == 0:
            continue
        dx, dy = gx - t[0, 0], gy - t[0, 1]
        b1 = (dx * e2[1] - dy * e2[0]) / den
        b2 = (dy * e1[0] - dx * e1[1]) / den
        pad = 2.0 / max(np.linalg.norm(e1), np.linalg.norm(e2), 1.0)
        inside = (b1 >= -pad) & (b2 >= -pad) & (b1 + b2 <= 1 + pad)
        core = (b1 >= 0) & (b2 >= 0) & (b1 + b2 <= 1)
        pick = core | (inside & ~used[gy, gx])
        ids = list(tri.vertices)
        b = np.stack([1 - b1 - b2, b1, b2], -1)[pick]
        pos[gy[pick], gx[pick]] = b @ V[ids]
        hand[gy[pick], gx[pick]] = np.clip(b @ hand_w[ids], 0, 1)
        used[gy[pick], gx[pick]] = True
    return pos, hand, used


for sex, label in (("male", "Male"), ("female", "Female")):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=os.path.abspath(f"{root}/Player{label}.fbx"))
    o = next(o for o in bpy.data.objects if o.name.startswith(f"Player{label}_Mesh"))
    me = o.data
    V = np.array([(o.matrix_world @ v.co)[:] for v in me.vertices])
    groups = {g.index: g.name for g in o.vertex_groups}
    hand_w = np.array([sum(g.weight for g in v.groups if "Hand" in groups[g.group]) for v in me.vertices])
    body = load(f"{source}/{sex}_albedo.png")
    head = load(f"{root}/{label}/{sex}_head_albedo.png")
    uvs = me.uv_layers.active.data
    sides = [{}, {}]
    vert_uv = {}
    for p in me.polygons:
        for vi, li in zip(p.vertices, p.loop_indices):
            sides[p.material_index].setdefault(tuple(np.round(V[vi], 4)), []).append(tuple(uvs[li].uv))
            if p.material_index == 0:
                vert_uv[vi] = tuple(uvs[li].uv)
    seam = sorted(set(sides[0]) & set(sides[1]))
    residual = np.array([
        rgb2lab(np.mean([sample(head, u, 3) for u in sides[1][k]], 0)) - rgb2lab(np.mean([sample(body, u, 3) for u in sides[0][k]], 0))
        for k in seam])
    ring = kdtree.KDTree(len(seam))
    for i, k in enumerate(seam):
        ring.insert(k, i)
    ring.balance()
    near = np.array(seam)
    residual[:, 0] = np.clip(residual[:, 0], -MAX_DARKEN, 8)
    residual = np.array([residual[np.linalg.norm(near - p, axis=1) < 0.025].mean(0) for p in near])

    wrist = {}
    for name, keep in (("hand", lambda w: w > 0.95), ("arm", lambda w: w < 0.05)):
        edge = V[(hand_w > 0.2) & (hand_w < 0.8)]
        kd = kdtree.KDTree(len(edge))
        for i, p in enumerate(edge):
            kd.insert(p, i)
        kd.balance()
        labs = [rgb2lab(sample(body, vert_uv[i], 2)) for i in vert_uv if keep(hand_w[i]) and kd.find(V[i])[2] < WRIST_BAND]
        wrist[name] = np.median(labs, 0)
    hand_delta = wrist["arm"] - wrist["hand"]

    size = body.shape[0]
    pos, hand, used = raster(me, V, hand_w, size)
    ys, xs = np.where(used)
    P = pos[ys, xs]
    delta = hand[ys, xs, None] * hand_delta
    box = np.all((P > near.min(0) - 3 * NECK_REACH) & (P < near.max(0) + 3 * NECK_REACH), 1)
    for at in range(0, int(box.sum()), 200000):
        idx = np.where(box)[0][at:at + 200000]
        d = np.full(len(idx), 1e9)
        best = np.zeros(len(idx), int)
        for i, s in enumerate(near):
            dist = ((P[idx] - s) ** 2).sum(1)
            closer = dist < d
            d[closer], best[closer] = dist[closer], i
        delta[idx] += residual[best] * np.exp(-d / NECK_REACH ** 2)[:, None]
    lab = rgb2lab(body[ys, xs, :3] * 255)
    chroma = np.hypot(lab[:, 1], lab[:, 2])
    skin = np.clip((chroma - 4) / 4, 0, 1) * np.clip((lab[:, 0] - 8) / 8, 0, 1)
    body[ys, xs, :3] = lab2rgb(lab + delta * skin[:, None]) / 255
    save(body, f"{out}/{sex}_albedo.png")
    print(f"MATCH {sex} neck residual {residual.mean(0).round(1)} wrist delta {hand_delta.round(1)}")
