"""Tileable Ch1 (Low Road) texture sets, all procedural: Ground, Mud, Rock, WetRock, Bark.

Usage: python texgen_ch1.py <out_dir> [size]
Writes <Name>_Albedo.png, <Name>_Normal.png, <Name>_Mask.png (R metallic, G occlusion, A smoothness) and preview.png."""
import os
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from texgen import ambient_occlusion, blur, normal_map, pnoise, ridged, rock_set, save, smoothstep, srgb, warp  # noqa: E402

SIZE = 512


def mix(a, b, t):
    return a + (b - a) * t[..., None]


def stretch(img, taps, axis):
    acc = np.zeros_like(img)
    for k in range(-taps, taps + 1):
        acc += np.roll(img, k, axis)
    return acc / (2 * taps + 1)


def normalise(img):
    img = img - img.min()
    return img / max(img.max(), 1e-6)


def needles(n, count, length, seed):
    rng = np.random.default_rng(seed)
    out = np.zeros((n, n))
    ts = np.linspace(0.0, 1.0, length)
    for _ in range(count):
        x, y = rng.random(2) * n
        a = rng.random() * np.pi
        xs = (x + np.cos(a) * ts * length).astype(int) % n
        ys = (y + np.sin(a) * ts * length).astype(int) % n
        out[ys, xs] = np.maximum(out[ys, xs], 0.4 + 0.6 * rng.random())
    return out


def ground_set(folder, n, seed):
    soil = normalise(pnoise(n, 2.2, seed) * 0.6 + pnoise(n, 1.2, seed + 1) * 0.4)
    litter = np.clip(blur(needles(n, n * 14, 11, seed + 2), 0.7) * 3.0, 0, 1)
    tufts = np.clip(stretch(pnoise(n, 0.9, seed + 3), 5, 0) * 2.4 - 0.9, 0, 1)
    height = 0.5 * soil + 0.3 * litter + 0.2 * normalise(tufts)
    olive = np.array([0.105, 0.115, 0.07])
    grey = np.array([0.15, 0.15, 0.125])
    needle_c = np.array([0.12, 0.085, 0.05])
    albedo = mix(np.broadcast_to(olive, (n, n, 3)), np.broadcast_to(grey, (n, n, 3)), smoothstep(0.35, 0.8, pnoise(n, 2.6, seed + 4)))
    albedo = mix(albedo, np.broadcast_to(needle_c, (n, n, 3)), litter * 0.55)
    occlusion = ambient_occlusion(height, 4, 3.0)
    albedo = albedo * (0.55 + 0.7 * height * occlusion)[..., None]
    smooth = 0.08 + 0.1 * (1 - height)
    save(folder, "Ground", albedo, normal_map(height, 7.0), smooth, occlusion)


def mud_set(folder, n, seed):
    x = np.arange(n)[None, :] / n
    wobble = (pnoise(n, 1.3, seed) - 0.5) * 0.35 + (pnoise(n, 3.1, seed + 7) - 0.5) * 0.1
    ruts = np.sin(2 * np.pi * (1.5 * x + wobble) + 1.7 * pnoise(n, 0.7, seed + 8))
    broken = smoothstep(0.35, 0.7, pnoise(n, 1.6, seed + 9))
    rut = smoothstep(0.35, 1.0, ruts) * broken * 0.45
    clods = ridged(n, 1.7, seed + 1)
    fine = pnoise(n, 1.0, seed + 2)
    height = 0.45 * (1 - rut) + 0.3 * normalise(clods) + 0.15 * normalise(blur(fine, 0.8)) + 0.1 * normalise(pnoise(n, 2.6, seed + 3))
    height = normalise(height)
    puddle = smoothstep(0.34, 0.2, height)
    dark = np.array([0.045, 0.032, 0.022])
    light = np.array([0.1, 0.075, 0.05])
    albedo = mix(np.broadcast_to(dark, (n, n, 3)), np.broadcast_to(light, (n, n, 3)), smoothstep(0.2, 0.9, height))
    albedo = albedo * (1 - 0.4 * puddle)[..., None]
    occlusion = ambient_occlusion(height, 5, 3.0)
    smooth = np.clip(0.3 + 0.12 * (1 - height) + 0.45 * puddle, 0, 1)
    save(folder, "Mud", albedo, normal_map(height * (1 - 0.8 * puddle), 8.0), smooth, occlusion)


def grey_rock(folder, n, seed):
    rock_set(folder, n, "Rock", seed, (0.19, 0.19, 0.18), 0.1, False)
    rock_set(folder, n, "WetRock", seed + 40, (0.1, 0.105, 0.105), 0.4, True)


def bark_set(folder, n, seed):
    cols = stretch(pnoise(n, 1.4, seed), 18, 0)
    fissure = ridged(n, 1.8, seed + 1)
    fissure = stretch(fissure, 14, 0)
    plates = normalise(cols)
    ridge = smoothstep(0.45, 0.95, normalise(fissure))
    height = normalise(0.55 * plates + 0.45 * ridge + 0.08 * pnoise(n, 0.9, seed + 2))
    base = np.array([0.045, 0.034, 0.026])
    top = np.array([0.1, 0.082, 0.065])
    albedo = mix(np.broadcast_to(base, (n, n, 3)), np.broadcast_to(top, (n, n, 3)), height)
    occlusion = ambient_occlusion(height, 3, 4.0)
    albedo = albedo * (0.5 + 0.5 * occlusion)[..., None]
    smooth = 0.06 + 0.08 * height
    save(folder, "Bark", albedo, normal_map(height, 12.0), smooth, occlusion)


def contact_sheet(folder, names, size=256):
    kinds = ["Albedo", "Normal", "Mask"]
    sheet = Image.new("RGB", (size * len(kinds), size * len(names)))
    for r, name in enumerate(names):
        for c, kind in enumerate(kinds):
            img = Image.open(os.path.join(folder, "%s_%s.png" % (name, kind))).convert("RGB").resize((size, size))
            sheet.paste(img, (c * size, r * size))
    sheet.save(os.path.join(folder, "preview.png"))


def main():
    folder = sys.argv[1] if len(sys.argv) > 1 else "ch1_tex"
    n = int(sys.argv[2]) if len(sys.argv) > 2 else SIZE
    os.makedirs(folder, exist_ok=True)
    ground_set(folder, n, 11)
    mud_set(folder, n, 21)
    grey_rock(folder, n, 31)
    bark_set(folder, n, 51)
    contact_sheet(folder, ["Ground", "Mud", "Rock", "WetRock", "Bark"])


if __name__ == "__main__":
    main()
