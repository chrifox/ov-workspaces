"""Tripo PBR set -> Unity set: albedo 4096, normal 4096, mask 2048 (RGB 0, alpha = smoothness = 1 - roughness, matching the old male_mask.png layout).
Usage: python prep_textures.py <basecolor> <normal> <roughness> <metallic> <out_dir> <prefix>"""
import sys, numpy as np
from PIL import Image
base, nrm, rough, metal, out, prefix = sys.argv[1:7]
a = Image.open(base).convert("RGB")
if a.size != (4096, 4096): a = a.resize((4096, 4096), Image.LANCZOS)
a.convert("RGBA").save(f"{out}/{prefix}_albedo.png")
n = Image.open(nrm).convert("RGB")
if n.size != (4096, 4096): n = n.resize((4096, 4096), Image.LANCZOS)
n.convert("RGBA").save(f"{out}/{prefix}_normal.png")
r = np.asarray(Image.open(rough).convert("L").resize((2048, 2048), Image.LANCZOS)).astype(float) / 255
m = np.asarray(Image.open(metal).convert("L").resize((2048, 2048), Image.LANCZOS)).astype(float) / 255
print(prefix, "roughness mean %.3f  metallic mean %.3f max %.3f  (metallic is dropped: skin and cloth are non-metal)" % (r.mean(), m.mean(), m.max()))
mask = np.zeros((2048, 2048, 4), np.uint8)
mask[..., 3] = np.clip((1 - r) * 255 + 0.5, 0, 255).astype(np.uint8)
Image.fromarray(mask, "RGBA").save(f"{out}/{prefix}_mask.png")
print("wrote", prefix)
