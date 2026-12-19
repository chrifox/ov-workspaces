import sys
from pathlib import Path

import numpy as np
from PIL import Image


def band_noise(shape, cx, cy, seed, falloff=0.0):
    rng = np.random.default_rng(seed)
    h, w = shape
    fy = np.fft.fftfreq(h) * h
    fx = np.fft.fftfreq(w) * w
    gy, gx = np.meshgrid(fy, fx, indexing="ij")
    window = np.exp(-((gx / cx) ** 2 + (gy / cy) ** 2))
    spectrum = np.fft.fft2(rng.standard_normal(shape)) * window
    if falloff:
        spectrum = spectrum / np.maximum(np.sqrt(gx**2 + gy**2), 1.0) ** falloff
    out = np.fft.ifft2(spectrum).real
    return (out - out.mean()) / out.std()


def smooth(x, a, b):
    t = np.clip((x - a) / (b - a), 0.0, 1.0)
    return t * t * (3 - 2 * t)


def normal_from_height(h, strength):
    gx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * 0.5
    gy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * 0.5
    n = np.stack([-gx * strength, gy * strength, np.ones_like(h)], axis=-1)
    n /= np.linalg.norm(n, axis=-1, keepdims=True)
    return n * 0.5 + 0.5


def ramp(t, stops):
    pos = [s[0] for s in stops]
    out = np.empty(t.shape + (3,))
    for c in range(3):
        out[..., c] = np.interp(t, pos, [s[1][c] for s in stops])
    return out


def fence(size):
    shape = (size, size)
    warp = band_noise(shape, 3, 2, 11) * 0.9 + band_noise(shape, 10, 6, 12) * 0.25
    y, x = np.meshgrid(np.arange(size) / size, np.arange(size) / size, indexing="ij")
    rings = np.sin(2 * np.pi * (14 * x + warp * 0.55))
    rings2 = np.sin(2 * np.pi * (31 * x + warp * 0.8 + band_noise(shape, 4, 3, 13) * 0.4))
    fibres = band_noise(shape, 260, 5, 14)
    pores = band_noise(shape, 120, 14, 15)
    wide = band_noise(shape, 5, 2, 16)
    streak = band_noise(shape, 40, 2.5, 17)
    height = 0.45 * rings + 0.18 * rings2 + 0.55 * fibres + 0.25 * np.maximum(pores, 0) ** 2 * -1
    tone = 0.5 + 0.20 * rings + 0.07 * rings2 + 0.14 * fibres + 0.10 * wide + 0.08 * streak - 0.07 * np.maximum(pores, 0) ** 2
    tone = np.clip(tone, 0, 1)
    colour = ramp(tone, [(0.0, (0.085, 0.063, 0.050)), (0.35, (0.185, 0.137, 0.105)),
                         (0.7, (0.330, 0.255, 0.195)), (1.0, (0.480, 0.385, 0.305))])
    cool = 0.5 + 0.5 * band_noise(shape, 3, 4, 18)
    colour = colour * (0.94 + 0.06 * cool[..., None]) * np.array([1.0, 1.0, 1.04])
    albedo = np.clip(colour, 0, 1)
    normal = normal_from_height(height, 1.1)
    smooth_a = np.clip(0.36 + 0.035 * band_noise(shape, 30, 3, 19) + 0.02 * tone, 0, 1)
    mask = np.stack([np.zeros(shape), np.ones(shape), np.zeros(shape), smooth_a], axis=-1)
    return albedo, normal, mask


def slate(size, rows=8, cols=8):
    shape = (size, size)
    rng = np.random.default_rng(7)
    v = (np.arange(size) + 0.5) / size * rows + 0.5
    u = (np.arange(size) + 0.5) / size * cols + 0.25
    wob_u = band_noise(shape, 40, 40, 21) * 0.006
    wob_v = band_noise(shape, 40, 40, 22) * 0.004
    vv = v[:, None] + wob_v
    row = np.floor(vv).astype(int) % rows
    t = vv - np.floor(vv)
    offset = np.where(row % 2 == 1, 0.5, 0.0)
    uu = u[None, :] + offset + wob_u
    col = np.floor(uu).astype(int) % cols
    s = uu - np.floor(uu)
    tone_tab = rng.normal(0, 1, (rows, cols))
    tilt_tab = rng.normal(0, 1, (rows, cols))
    tint_tab = rng.normal(0, 1, (rows, cols))
    smooth_tab = rng.normal(0, 1, (rows, cols))
    tone_s = tone_tab[row, col]
    tilt_s = tilt_tab[row, col]
    tint_s = tint_tab[row, col]
    smooth_s = smooth_tab[row, col]
    joint = smooth(np.abs(s - 0.5), 0.5 - 0.035, 0.5 - 0.012)
    lap = smooth(t, 0.80, 0.97)
    cleave = band_noise(shape, 6, 220, 23)
    cleave2 = band_noise(shape, 90, 12, 24)
    grain = band_noise(shape, 150, 150, 25)
    patina = band_noise(shape, 8, 8, 26)
    height = (0.55 * t + 0.10 * tilt_s * (s - 0.5) - 0.9 * joint - 0.35 * np.maximum(t - 0.97, 0) * 30
              + 0.05 * cleave + 0.03 * cleave2 + 0.015 * grain)
    shadow = 0.55 + 0.45 * smooth(t, 0.02, 0.45)
    lip = 1.0 + 0.30 * smooth(t, 0.88, 0.96) * (1 - smooth(t, 0.96, 1.0))
    base = 0.50 + 0.055 * tone_s + 0.035 * patina + 0.03 * cleave + 0.018 * cleave2 + 0.012 * grain
    lum = base * shadow * lip * (1 - 0.65 * joint) * (1 - 0.5 * smooth(t, 0.97, 1.0))
    cool = np.array([0.80, 0.82, 0.90])
    tint = 1.0 + 0.045 * tint_s[..., None] * np.array([1.0, 0.2, -1.0])
    albedo = np.clip(lum[..., None] * cool * tint * 0.46, 0, 1)
    h2 = height - 0.0
    normal = normal_from_height(h2, 4.0)
    ao = np.clip(shadow * (1 - 0.8 * joint) * (1 - 0.6 * smooth(t, 0.97, 1.0)), 0.0, 1.0)
    ao = np.clip(0.10 + 0.90 * ao + 0.03 * cleave, 0, 1)
    smooth_a = np.clip(0.56 + 0.04 * smooth_s + 0.03 * patina + 0.02 * cleave2, 0, 1)
    mask = np.stack([np.zeros(shape), ao, np.zeros(shape), smooth_a], axis=-1)
    return albedo, normal, mask


def save(arr, path, mode):
    Image.fromarray((np.clip(arr, 0, 1) * 255 + 0.5).astype(np.uint8), mode).save(path)


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    for name, fn, size in (("Fence_Wood", fence, 1024), ("Slate_Roof", slate, 2048)):
        a, n, m = fn(size)
        save(a, out / (name + "_Albedo.png"), "RGB")
        save(n, out / (name + "_Normal.png"), "RGB")
        save(m, out / (name + "_Mask.png"), "RGBA")
