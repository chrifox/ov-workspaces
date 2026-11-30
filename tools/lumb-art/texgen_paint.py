"""Painterly semi-realistic tileable PBR sets (same naming as texgen.py: Name_Albedo, Name_Normal, Name_Mask).

Usage: python texgen_paint.py <out_dir> [size]
Look: soft-posterised value bands mapped through a cool-shadow to warm-light palette, brush-stroke streaks, painted edge highlights,
dark cavity ink, and a deliberately gentle normal map so colour carries the form."""
import os
import sys

import numpy as np

from texgen import blur, normal_map, pnoise, save, smoothstep, warp

LEVELS = 5


def blur2(img, sx, sy):
    f = np.fft.fftfreq(img.shape[0])
    fx, fy = np.meshgrid(f, f)
    kernel = np.exp(-2 * np.pi ** 2 * ((sx * fx) ** 2 + (sy * fy) ** 2))
    return np.fft.ifft2(np.fft.fft2(img) * kernel).real


def norm01(a):
    a = a - a.min()
    return a / (a.max() + 1e-9)


def equalize(a):
    ranks = np.argsort(np.argsort(a.ravel()))
    return (ranks / (a.size - 1)).reshape(a.shape)


def brush(n, seed, vertical):
    white = np.random.default_rng(seed).normal(size=(n, n))
    long_axis, short_axis = 22.0, 1.6
    return norm01(blur2(white, short_axis, long_axis) if vertical else blur2(white, long_axis, short_axis))


def soft_posterize(v):
    scaled = v * LEVELS
    k = np.floor(scaled)
    return (k + smoothstep(0.3, 0.7, scaled - k)) / LEVELS


def ramp(value, colors):
    pos = np.linspace(0, 1, len(colors))
    return np.stack([np.interp(value, pos, [c[i] for c in colors]) for i in range(3)], axis=-1)


LIGHT = np.array([-0.6, -0.8])
EDGE_WIDTH = 0.07


def facets(n, cells, seed):
    rng = np.random.default_rng(seed)
    jitter = rng.random((cells, cells, 2))
    tilt = rng.uniform(-1, 1, (cells, cells, 2))
    base = rng.random((cells, cells))
    ys, xs = np.mgrid[0:n, 0:n] / n * cells
    cx, cy = np.floor(xs).astype(int), np.floor(ys).astype(int)
    best = np.full((n, n), 1e9)
    second = np.full((n, n), 1e9)
    local = np.zeros((n, n))
    shade = np.zeros((n, n))
    for oy in (-1, 0, 1):
        for ox in (-1, 0, 1):
            gx, gy = (cx + ox) % cells, (cy + oy) % cells
            px, py = cx + ox + jitter[gy, gx, 0], cy + oy + jitter[gy, gx, 1]
            d = np.hypot(xs - px, ys - py)
            t = tilt[gy, gx]
            h = 0.5 * base[gy, gx] + 0.35 * (t[..., 0] * (xs - px) + t[..., 1] * (ys - py))
            sh = t[..., 0] * LIGHT[0] + t[..., 1] * LIGHT[1]
            closer = d < best
            second = np.where(closer, best, np.minimum(second, d))
            local = np.where(closer, h, local)
            shade = np.where(closer, sh, shade)
            best = np.where(closer, d, best)
    return second - best, local, shade


def painted_set(folder, n, name, seed, palette, highlight, vertical=False, smooth_base=0.2, ink=0.35):
    layers = []
    for cells, sd, amount in ((4, seed, 150), (11, seed + 100, 90)):
        layers.append([warp(arr, amount, sd + 9) for arr in facets(n, cells, sd)])
    (gap, local, shade), (gap2, local2, shade2) = layers
    bevel = np.maximum(1.0 - smoothstep(0.0, EDGE_WIDTH, gap), 0.5 * (1.0 - smoothstep(0.0, EDGE_WIDTH * 1.6, gap2)))
    y = np.arange(n)[:, None] / n
    strata = 0.5 + 0.5 * np.sin(2 * np.pi * (5 * y + 2.0 * pnoise(n, 3.0, seed + 3)))
    strokes = brush(n, seed + 50, vertical)
    lit = np.clip(0.5 + 0.3 * shade + 0.2 * shade2, 0, 1)
    raw = blur(0.5 * lit + 0.15 * equalize(local + 0.5 * local2) + 0.1 * strata + 0.25 * strokes, 1.0)
    value = 0.12 + 0.82 * np.clip(0.55 * equalize(raw) + 0.45 * soft_posterize(equalize(raw)), 0, 1)
    shade = shade + 0.5 * shade2
    rim = np.clip(blur(bevel, 1.5) * 1.4, 0, 1) * np.clip(shade, 0, 1)
    cavity = np.clip(blur(bevel, 3.0) * 2.0, 0, 1)
    albedo = ramp(value, palette) + rim[..., None] * np.array(highlight)[None, None, :]
    albedo = albedo * (1 - 0.35 * cavity)[..., None] * (1 - ink * bevel)[..., None]
    smooth = np.clip(smooth_base + 0.12 * value - 0.08 * cavity, 0, 1)
    height = 0.6 * (local + 0.5 * local2) - 0.4 * bevel + 0.08 * strata
    save(folder, name, albedo, normal_map(blur(height, 1.5), 3.0), smooth, 1 - 0.5 * cavity)


COOL = (0.035, 0.045, 0.075)
SETS = {
    "Kit_Wall": (11, [COOL, (0.10, 0.10, 0.13), (0.22, 0.19, 0.19), (0.38, 0.30, 0.24)], (0.08, 0.05, 0.02), False, 0.2),
    "Kit_Ceiling": (17, [(0.025, 0.035, 0.07), (0.08, 0.085, 0.12), (0.17, 0.15, 0.17), (0.28, 0.23, 0.21)], (0.05, 0.04, 0.03), False, 0.18),
    "Kit_Boulder": (29, [COOL, (0.11, 0.11, 0.13), (0.24, 0.21, 0.20), (0.40, 0.33, 0.26)], (0.09, 0.06, 0.03), False, 0.2),
    "Kit_Column": (37, [COOL, (0.12, 0.11, 0.12), (0.27, 0.23, 0.20), (0.45, 0.37, 0.28)], (0.10, 0.07, 0.03), True, 0.22),
    "Kit_Stalactite": (41, [(0.05, 0.05, 0.08), (0.16, 0.14, 0.15), (0.34, 0.29, 0.25), (0.52, 0.45, 0.36)], (0.10, 0.08, 0.05), True, 0.3),
    "Kit_Stalagmite": (43, [(0.05, 0.05, 0.08), (0.16, 0.14, 0.15), (0.34, 0.29, 0.25), (0.52, 0.45, 0.36)], (0.10, 0.08, 0.05), True, 0.3),
}


def main():
    folder = os.path.abspath(sys.argv[1])
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 1024
    os.makedirs(folder, exist_ok=True)
    for name, (seed, palette, highlight, vertical, smooth_base) in SETS.items():
        painted_set(folder, n, name, seed, palette, highlight, vertical, smooth_base)
        print(name)


if __name__ == "__main__":
    main()
