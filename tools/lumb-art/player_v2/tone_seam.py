"""Match the head albedo's skin to the body's skin AT THE SEAM: sample body and head textures at the neck-ring UVs (from <char>_seam_uv.json),
shift the head's skin pixels in Lab by the difference (hair, eyes untouched). Usage: python tone_seam.py <build_dir> <char> [strength=1.0]"""
import sys, json, numpy as np
from PIL import Image
def rgb2lab(a):
    a = a / 255.0; a = np.where(a > 0.04045, ((a + 0.055) / 1.055) ** 2.4, a / 12.92)
    M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = a @ M.T / np.array([0.95047, 1, 1.08883]); f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)
def lab2rgb(l):
    fy = (l[..., 0] + 16) / 116; fx = fy + l[..., 1] / 500; fz = fy - l[..., 2] / 200
    f = lambda t: np.where(t ** 3 > 0.008856, t ** 3, (t - 16 / 116) / 7.787)
    xyz = np.stack([f(fx) * 0.95047, f(fy), f(fz) * 1.08883], -1)
    M = np.linalg.inv(np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]]))
    a = np.clip(xyz @ M.T, 0, 1); a = np.where(a > 0.0031308, 1.055 * a ** (1 / 2.4) - 0.055, 12.92 * a)
    return (np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8)
d, ch = sys.argv[1], sys.argv[2]; strength = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
uv = json.load(open(f"{d}/{ch}_seam_uv.json"))
def sample(png, pts, r=10):
    im = np.asarray(Image.open(png).convert("RGB")).astype(float); H, W = im.shape[:2]; out = []
    for u, v in pts:
        x, y = int(u * W) % W, int((1 - v) * H) % H; out.append(im[max(y - r, 0):y + r + 1, max(x - r, 0):x + r + 1].reshape(-1, 3).mean(0))
    return np.array(out)
def skin_median(png):
    im = np.asarray(Image.open(png).convert("RGB").resize((1024, 1024), Image.LANCZOS)).astype(float); lab = rgb2lab(im).reshape(-1, 3)
    hue = np.degrees(np.arctan2(lab[:, 2], lab[:, 1])); chroma = np.hypot(lab[:, 1], lab[:, 2])
    m = (hue > 30) & (hue < 62) & (chroma > 12) & (chroma < 40) & (lab[:, 0] > 25) & (lab[:, 0] < 75)
    return np.median(lab[m], 0), m.mean()
import os, shutil
if uv.get("hair_uv") and not os.path.exists(f"{d}/{ch}_albedo_pre_beard.png"):
    shutil.copyfile(f"{d}/{ch}_albedo.png", f"{d}/{ch}_albedo_pre_beard.png")
if uv.get("hair_uv"):                                    # old body-head beard remnants under the chin -> skin colour (texture only)
    src = np.asarray(Image.open(f"{d}/{ch}_albedo_pre_beard.png").convert("RGB")).astype(float); Hh, Ww = src.shape[:2]; lb = rgb2lab(src)
    hue_ = np.degrees(np.arctan2(lb[..., 2], lb[..., 1])); chr_ = np.hypot(lb[..., 1], lb[..., 2])
    near = np.zeros((Hh, Ww), bool); R_ = 26
    for u, v in uv["hair_uv"]:
        x, y = int(u * Ww) % Ww, int((1 - v) * Hh) % Hh; near[max(y - R_, 0):y + R_, max(x - R_, 0):x + R_] = True
    hairpx = near & (hue_ > 56) & (chr_ > 12)
    skinpx = (~hairpx) & (hue_ > 25) & (hue_ < 54) & (chr_ > 6) & (chr_ < 30)
    ys, xs = np.where(near); y0, y1, x0, x1 = ys.min() - 60, ys.max() + 60, xs.min() - 60, xs.max() + 60
    sk = lb[max(y0, 0):y1, max(x0, 0):x1][skinpx[max(y0, 0):y1, max(x0, 0):x1]]
    med = np.median(sk, 0); print("beard remnant px", int(hairpx.sum()), "-> skin Lab", med.round(1))
    new = lb.copy(); new[hairpx] = med + (lb[hairpx] - lb[hairpx].mean(0)) * 0.25
    Image.fromarray(lab2rgb(new)).save(f"{d}/{ch}_albedo.png")
mb, cb = skin_median(f"{d}/{ch}_albedo.png"); mh, ch_ = skin_median(f"{d}/{ch}_head_albedo_orig.png")
# match hue and chroma fully-ish, lightness only halfway (body neck texture carries baked dark shading that the face should not copy)
delta = (mb - mh) * np.array([0.5, 0.85, 0.85]) * strength
print("skin median body Lab", mb.round(1), "(%.0f%% of texture)" % (100 * cb), "head Lab", mh.round(1), "(%.0f%%)" % (100 * ch_), "-> shift", delta.round(1))
im = np.asarray(Image.open(f"{d}/{ch}_head_albedo_orig.png").convert("RGB")).astype(float); lab = rgb2lab(im)
hue = np.degrees(np.arctan2(lab[..., 2], lab[..., 1])); chroma = np.hypot(lab[..., 1], lab[..., 2])
w = np.clip((66 - hue) / 8, 0, 1) * np.clip((hue - 18) / 10, 0, 1) * np.clip((chroma - 8) / 6, 0, 1) * np.clip((lab[..., 0] - 15) / 10, 0, 1)
# local correction: at each seam vertex pair the head texture is pulled to the body texture; the correction fades with UV distance from the seam
import os as _os
pairs = np.array(uv["pairs"]) if ("pairs" in uv and not _os.environ.get("NOLOCAL")) else np.zeros((0, 4))   # NOLOCAL=1: global tone shift only (the collar strip now continues the head texture itself)
if len(pairs):
    hl = rgb2lab(sample(f"{d}/{ch}_head_albedo_orig.png", pairs[:, :2])); bl = rgb2lab(sample(f"{d}/{ch}_albedo.png", pairs[:, 2:]))
    loc = bl - hl - delta                                   # what is still missing after the global shift
    loc = np.clip(loc, -25, 25); print("seam pairs", len(pairs), "mean residual Lab", loc.mean(0).round(1))
    R = 1024; gy, gx = np.mgrid[0:R, 0:R]; px = (gx + 0.5) / R; py = 1 - (gy + 0.5) / R; P = np.stack([px.ravel(), py.ravel()], 1)
    field = np.zeros((R * R, 3)); wsum = np.zeros(R * R); dmin = np.full(R * R, 9.0); sig = 0.05
    for i in range(len(pairs)):
        d2 = ((P - pairs[i, :2]) ** 2).sum(1); g = np.exp(-d2 / (2 * (0.012) ** 2)) + 1e-9
        field += g[:, None] * loc[i]; wsum += g; dmin = np.minimum(dmin, np.sqrt(d2))
    field = field / wsum[:, None] * np.exp(-(dmin / sig) ** 2)[:, None]
    F = Image.fromarray(((field.reshape(R, R, 3) + 40) * 3).clip(0, 255).astype(np.uint8)).resize(lab.shape[1::-1], Image.BICUBIC)
    local = np.asarray(F).astype(float) / 3 - 40
else: local = 0
out = lab + w[..., None] * (delta + local)
Image.fromarray(lab2rgb(out)).convert("RGBA").save(f"{d}/{ch}_head_albedo.png")
print("skin weight coverage %.0f%%" % (100 * w.mean()))
