"""Tileable PBR texture sets for Unity URP Lit: <Name>_Albedo, <Name>_Normal, <Name>_Mask (R metallic, G occlusion, A smoothness).

Usage: python texgen.py <out_dir> [size] [--procedural]  (default: Cave_Rock is the delivered Kit_Wall set from refs/area1/inbox)
Everything is periodic by construction (FFT noise), so tiles repeat without seams. Replace any set with authored textures of the same names."""
import os
import shutil
import sys

import numpy as np
from PIL import Image


def pnoise(n, beta, seed):
    rng = np.random.default_rng(seed)
    white = rng.normal(size=(n, n))
    f = np.fft.fftfreq(n)
    fx, fy = np.meshgrid(f, f)
    r = np.sqrt(fx * fx + fy * fy)
    r[0, 0] = 1.0
    amp = 1.0 / r ** beta
    amp[0, 0] = 0.0
    img = np.fft.ifft2(np.fft.fft2(white) * amp).real
    img -= img.min()
    return img / img.max()


def blur(img, sigma):
    n = img.shape[0]
    f = np.fft.fftfreq(n)
    fx, fy = np.meshgrid(f, f)
    kernel = np.exp(-2 * (np.pi * sigma) ** 2 * (fx * fx + fy * fy))
    return np.fft.ifft2(np.fft.fft2(img) * kernel).real


def smoothstep(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1)
    return t * t * (3 - 2 * t)


def ridged(n, beta, seed):
    return 1.0 - np.abs(pnoise(n, beta, seed) * 2 - 1)


def normal_map(height, strength):
    dx = (np.roll(height, -1, 1) - np.roll(height, 1, 1)) * strength
    dy = (np.roll(height, -1, 0) - np.roll(height, 1, 0)) * strength
    nz = np.ones_like(height)
    length = np.sqrt(dx * dx + dy * dy + nz * nz)
    return np.stack([-dx / length, -dy / length, nz / length], axis=-1)


def srgb(linear):
    return np.clip(linear, 0, 1) ** (1 / 2.2)


def save(folder, name, albedo, normal, smooth, occlusion):
    to8 = lambda a: (np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8)
    Image.fromarray(to8(srgb(albedo)), "RGB").save(os.path.join(folder, name + "_Albedo.png"))
    Image.fromarray(to8(normal * 0.5 + 0.5), "RGB").save(os.path.join(folder, name + "_Normal.png"))
    mask = np.stack([np.zeros_like(smooth), occlusion, np.zeros_like(smooth), smooth], axis=-1)
    Image.fromarray(to8(mask), "RGBA").save(os.path.join(folder, name + "_Mask.png"))


def worley(n, cells, seed):
    rng = np.random.default_rng(seed)
    jitter = rng.random((cells, cells, 2))
    ys, xs = np.mgrid[0:n, 0:n] / n * cells
    cx, cy = np.floor(xs).astype(int), np.floor(ys).astype(int)
    dists = []
    for oy in (-1, 0, 1):
        for ox in (-1, 0, 1):
            gx, gy = (cx + ox) % cells, (cy + oy) % cells
            px = cx + ox + jitter[gy, gx, 0]
            py = cy + oy + jitter[gy, gx, 1]
            dists.append(np.hypot(xs - px, ys - py))
    d = np.sort(np.stack(dists), axis=0)
    return d[0], d[1] - d[0]


def warp(img, amount, seed):
    n = img.shape[0]
    dx = (pnoise(n, 2.2, seed) - 0.5) * amount
    dy = (pnoise(n, 2.2, seed + 1) - 0.5) * amount
    ys, xs = np.mgrid[0:n, 0:n]
    return img[(ys + dy).astype(int) % n, (xs + dx).astype(int) % n]


def rock_height(n, seed):
    f1, _ = worley(n, 5, seed)
    blocks = warp(1.0 - np.clip(f1, 0, 1), 160, seed + 20)
    mid = pnoise(n, 1.7, seed)
    chips = ridged(n, 1.5, seed + 4)
    grain = pnoise(n, 0.9, seed + 2)
    y = np.arange(n)[:, None] / n
    strata = 0.5 + 0.5 * np.sin(2 * np.pi * (7 * y + 3.0 * pnoise(n, 3.0, seed + 3)))
    cracks = smoothstep(0.965, 1.0, warp(ridged(n, 2.0, seed + 8), 90, seed + 30))
    height = 0.2 * blocks + 0.3 * mid + 0.22 * chips + 0.18 * grain + 0.1 * strata - 0.5 * cracks
    height = (height - height.min()) / (height.max() - height.min())
    return height, cracks


def ambient_occlusion(height, sigma, gain):
    return np.clip(1.0 - (blur(height, sigma) - height) * gain, 0, 1)


def rock_set(folder, n, name, seed, tint, smooth_base, wet):
    height, cracks = rock_height(n, seed)
    shade = 0.35 + 1.3 * height
    variation = 0.85 + 0.3 * pnoise(n, 2.0, seed + 5)
    albedo = (np.array(tint)[None, None, :] * (shade * variation)[..., None]) * (1 - 0.6 * cracks)[..., None]
    occlusion = ambient_occlusion(height, 6, 4.0)
    albedo = albedo * (0.5 + 0.5 * occlusion)[..., None]
    smooth = smooth_base + 0.25 * (1 - height)
    if wet:
        pools = smoothstep(0.45, 0.2, height)
        smooth = np.where(pools > 0.0, 0.55 + 0.4 * pools, smooth_base)
    save(folder, name, albedo, normal_map(height, 10.0), np.clip(smooth, 0, 1), occlusion)


def moss_set(folder, n, name, seed):
    clump = pnoise(n, 2.0, seed)
    fine = pnoise(n, 1.2, seed + 1)
    height = 0.6 * clump + 0.4 * fine
    green = np.array([0.045, 0.085, 0.025])
    albedo = green[None, None, :] * (0.6 + 0.8 * clump)[..., None]
    save(folder, name, albedo, normal_map(height, 5.0), 0.12 + 0.12 * fine, ambient_occlusion(height, 4, 3.0))


def water_set(folder, n, name, seed):
    height = 0.55 * pnoise(n, 2.6, seed) + 0.3 * pnoise(n, 1.8, seed + 1) + 0.15 * pnoise(n, 1.2, seed + 2)
    save(folder, name, np.full((n, n, 3), 0.02), normal_map(height, 3.0), np.full((n, n), 0.95), np.ones((n, n)))


INBOX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "projects", "lumb", "refs", "area1", "inbox")
DELIVERED = {"Cave_Rock": "Kit_Wall"}


def delivered_set(folder, name, stem):
    for suffix in ("Albedo", "Normal", "Mask"):
        src = os.path.join(INBOX, "%s_%s.png" % (stem, suffix))
        if not os.path.exists(src):
            return False
    for suffix in ("Albedo", "Normal", "Mask"):
        shutil.copyfile(os.path.join(INBOX, "%s_%s.png" % (stem, suffix)), os.path.join(folder, "%s_%s.png" % (name, suffix)))
    return True


def main():
    args = [a for a in sys.argv[1:] if a != "--procedural"]
    procedural = "--procedural" in sys.argv[1:]
    folder = os.path.abspath(args[0])
    n = int(args[1]) if len(args) > 1 else 1024
    os.makedirs(folder, exist_ok=True)
    if procedural or not delivered_set(folder, "Cave_Rock", DELIVERED["Cave_Rock"]):
        rock_set(folder, n, "Cave_Rock", 11, (0.075, 0.09, 0.10), 0.2, False)
    rock_set(folder, n, "Cave_Floor", 23, (0.055, 0.07, 0.08), 0.35, True)
    moss_set(folder, n, "Cave_Moss", 37)
    water_set(folder, 512, "Cave_Water", 41)
    print("textures", folder)


if __name__ == "__main__":
    main()
