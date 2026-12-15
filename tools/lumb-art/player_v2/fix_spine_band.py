"""Repair the strip of body skin that sat under the removed body braid (Alma). The back-skin UV islands carry a smeared vertical band along the spine: rebuild it row by row by interpolating between the skin just left and right of the band, with grain borrowed from beside it. Normal map is interpolated and renormalised.
Usage: python fix_spine_band.py <uv_npy> <tex_dir> <prefix>   (uv_npy from uvback.py: rows = x z u0 v0 u1 v1 u2 v2)"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
npy, tdir, pre = sys.argv[1:4]; d = np.load(npy)
def load(n): return Image.open(f"{tdir}/{pre}_{n}.png")
al = load("albedo"); W = al.size[0]
box = (0.125 * W, 0.19 * W, 0.43 * W, 0.50 * W)              # u0,v0(top),u1,v1 in px of the two back-skin panels
m = Image.new("L", al.size, 0); dr = ImageDraw.Draw(m); nf = 0
for r in d:
    if abs(r[0]) > float(sys.argv[4]) if len(sys.argv) > 4 else abs(r[0]) > 0.022: continue
    if r[1] < 0.60: continue
    pts = [(r[2 + 2 * k] * W, (1 - r[3 + 2 * k]) * W) for k in range(3)]
    cx = sum(p[0] for p in pts) / 3; cy = sum(p[1] for p in pts) / 3
    if not (box[0] <= cx <= box[2] and box[1] <= cy <= box[3]): continue
    dr.polygon(pts, fill=255); nf += 1
m = m.filter(ImageFilter.MaxFilter(5)); mk = np.asarray(m) > 128
print("band faces", nf, "pixels", int(mk.sum()))
rng = np.random.default_rng(1)
def fix(img, norm=False):
    a = np.asarray(img.convert("RGBA")).astype(np.float32); out = a.copy(); H, Wd = mk.shape
    ys = np.where(mk.any(1))[0]; k = 8
    for y in ys:
        xs = np.where(mk[y])[0]
        # contiguous runs on this row
        runs = np.split(xs, np.where(np.diff(xs) > 1)[0] + 1)
        for run in runs:
            x0, x1 = run[0], run[-1]
            if x0 - k < 0 or x1 + k >= Wd: continue
            L = a[y, x0 - k:x0 - 1, :3].mean(0); R = a[y, x1 + 2:x1 + k + 1, :3].mean(0)
            t = (np.arange(x0, x1 + 1) - x0 + 0.5) / (x1 - x0 + 1)
            base = L[None] * (1 - t[:, None]) + R[None] * t[:, None]
            if not norm:                                           # grain from beside the band, mean removed
                g = a[y, max(0, x0 - 3 * (x1 - x0 + 1) - k):x0 - k, :3]
                if len(g) >= 4:
                    gg = g[(np.arange(len(run)) * 7) % len(g)]; base = base + (gg - g.mean(0)) * 0.7
            out[y, x0:x1 + 1, :3] = base
    if norm:
        v = out[..., :3] / 255 * 2 - 1; l = np.linalg.norm(v, axis=2, keepdims=True); out[..., :3] = ((v / np.maximum(l, 1e-6)) * 0.5 + 0.5) * 255
    # soften the band edges slightly
    mf = np.asarray(m.filter(ImageFilter.GaussianBlur(2))).astype(np.float32)[..., None] / 255
    res = a * (1 - mf) + out * mf; res[..., 3] = a[..., 3]
    return Image.fromarray(np.clip(res, 0, 255).astype(np.uint8), "RGBA")
for n, nm in (("albedo", False), ("mask", False), ("normal", True)):
    im = load(n); fix(im, nm).save(f"{tdir}/{pre}_{n}.png"); print("fixed", n)
