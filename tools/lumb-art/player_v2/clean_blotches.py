"""Remove pale blotches baked into a head albedo (skin only): pixels clearly lighter and less saturated than their skin neighbourhood are refilled from the surrounding skin.
Usage: python clean_blotches.py <head_albedo_orig.png> <out.png> [dL=9] ; eye whites / teeth (near-neutral chroma) are left alone."""
import sys, numpy as np
from PIL import Image, ImageFilter
sys.path.insert(0, __file__.rsplit("/", 1)[0] if "/" in __file__ else ".")
from tone_seam_lab import rgb2lab
src, out = sys.argv[1], sys.argv[2]; dL = float(sys.argv[3]) if len(sys.argv) > 3 else 9.0
im = Image.open(src).convert("RGBA"); a = np.asarray(im).astype(np.float32); rgb = a[..., :3]
small = np.asarray(im.convert("RGB").resize((1024, 1024), Image.LANCZOS)).astype(np.float32); lab = rgb2lab(small)
hue = np.degrees(np.arctan2(lab[..., 2], lab[..., 1])); chroma = np.hypot(lab[..., 1], lab[..., 2])
skin = (hue > 25) & (hue < 65) & (chroma > 7) & (chroma < 40) & (lab[..., 0] > 25)
def blur(x, r):
    H, W = x.shape; fy = np.fft.fftfreq(H)[:, None]; fx = np.fft.rfftfreq(W)[None, :]
    return np.fft.irfft2(np.fft.rfft2(x.astype(np.float32)) * np.exp(-2 * np.pi ** 2 * r ** 2 * (fx ** 2 + fy ** 2)), s=x.shape).astype(np.float32)
w = skin.astype(np.float32); Lloc = blur(lab[..., 0] * w, 14) / np.maximum(blur(w, 14), 1e-3); Cloc = blur(chroma * w, 14) / np.maximum(blur(w, 14), 1e-3)
pale = skin & ((lab[..., 0] - Lloc) > dL) & (chroma < Cloc - 2.0)
pale = np.asarray(Image.fromarray((pale * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(2))).astype(np.float32) / 255
print("pale blotch coverage %.3f%% of the texture" % (100 * (pale > 0.5).mean()))
P = np.asarray(Image.fromarray((pale * 255).astype(np.uint8)).resize(im.size, Image.BICUBIC)).astype(np.float32)[..., None] / 255
good = (1 - P) * np.asarray(Image.fromarray((skin * 255).astype(np.uint8)).resize(im.size, Image.NEAREST)).astype(np.float32)[..., None] / 255
fill = np.stack([blur(rgb[..., c] * good[..., 0], 22) / np.maximum(blur(good[..., 0], 22), 1e-3) for c in range(3)], -1)
res = rgb * (1 - P) + fill * P; a[..., :3] = res
Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGBA").save(out)
