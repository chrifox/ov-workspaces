"""Flatten the head normal map around the eyes and lips. Usage: soften_face_normals.py <normal.png> <feature_uv.json> [strength=0.25] [preview.png]
The baked eyeball/lip-seam detail has near-90 degree tilts that read as white outlines under a directional light. feature_uv.json comes from featuv.py (UV triangles of faces in the eye / lip boxes)."""
import sys, json
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
src, feat = sys.argv[1], sys.argv[2]
k = float(sys.argv[3]) if len(sys.argv) > 3 else 0.25
im = Image.open(src).convert("RGB"); W, H = im.size
m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
for polys in json.load(open(feat)).values():
    for poly in polys:
        d.polygon([(u * W, (1 - v) * H) for u, v in poly], fill=255)
m = m.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(10))
a = np.asarray(im).astype(np.float32) / 255 * 2 - 1
w = (np.asarray(m).astype(np.float32) / 255)[..., None]
f = 1 - w * (1 - k)
a[..., 0] *= f[..., 0]; a[..., 1] *= f[..., 0]
a[..., 2] = np.sqrt(np.clip(1 - a[..., 0] ** 2 - a[..., 1] ** 2, 0, 1))
out = ((a * 0.5 + 0.5) * 255).round().clip(0, 255).astype(np.uint8)
Image.fromarray(out).save(src)
if len(sys.argv) > 4: Image.fromarray((w[..., 0] * 255).astype(np.uint8)).resize((1024, 1024)).save(sys.argv[4])
print("flattened", float((w > 0.5).mean()) * 100, "% of texture")
