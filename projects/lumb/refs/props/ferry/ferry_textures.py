"""Pack the game's own timber, thatch, masonry and rope textures into the two ferry trim sheets."""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

VILLAGE = "Assets/Content/Ch4/Village/Textures/"
FABRICS = "Assets/Resources/Clothing/Fabrics/"
GREY = np.array([0.2126, 0.7152, 0.0722])


def load(path, size):
    image = Image.open(path).convert("RGB").resize(size, Image.LANCZOS)
    return np.asarray(image, np.float64) / 255


def cover(image, high, wide, top=0):
    rows = (np.arange(high) + top) % image.shape[0]
    return image[rows][:, np.arange(wide) % image.shape[1]]


def quarter_turn_normal(normal):
    turned = np.rot90(normal) * 2 - 1
    return np.stack([-turned[..., 1], turned[..., 0], turned[..., 2]], -1) * 0.5 + 0.5


def unit(normal):
    n = normal * 2 - 1
    return n / np.maximum(np.linalg.norm(n, axis=-1, keepdims=True), 1e-6) * 0.5 + 0.5


def noise(high, wide, cells_y, cells_x, seed):
    rng = np.random.default_rng(seed)
    out = np.zeros((high, wide))
    share = 0.5
    for octave in range(4):
        cy, cx = cells_y << octave, cells_x << octave
        grid = rng.random((cy, cx))
        y, x = np.arange(high) * cy / high, np.arange(wide) * cx / wide
        y0, x0 = y.astype(int), x.astype(int)
        fy, fx = (y - y0)[:, None], (x - x0)[None]
        fy, fx = fy * fy * (3 - 2 * fy), fx * fx * (3 - 2 * fx)
        a = grid[y0][:, x0] * (1 - fx) + grid[y0][:, (x0 + 1) % cx] * fx
        b = grid[(y0 + 1) % cy][:, x0] * (1 - fx) + grid[(y0 + 1) % cy][:, (x0 + 1) % cx] * fx
        out += share * (a * (1 - fy) + b * fy)
        share *= 0.5
    return out / out.max()


def recolour(image, colour, contrast, keep):
    grey = image @ GREY
    detail = np.clip(grey / grey.mean(), 0.05, 4) ** contrast
    tint = image / np.maximum(grey[..., None], 1e-3)
    tint = tint * keep + (1 - keep)
    return np.array(colour) * detail[..., None] * tint


def blend(image, colour, amount):
    grey = (image @ GREY)[..., None]
    return image * (1 - amount[..., None]) + np.array(colour) * (grey / grey.mean()) * amount[..., None]


def step(low, high, x):
    t = np.clip((x - low) / (high - low), 0, 1)
    return t * t * (3 - 2 * t)


def save(folder, name, albedo, normal):
    for suffix, data in (("albedo", albedo), ("normal", unit(normal))):
        Image.fromarray((np.clip(data, 0, 1) * 255 + 0.5).astype(np.uint8)).save(Path(folder) / ("%s_%s.png" % (name, suffix)))


def hut(game, folder):
    wide = 2048
    planks = cover(load(game + VILLAGE + "Timber_Plank_Albedo.png", (1024, 1024)), 1024, wide)
    planks_n = cover(load(game + VILLAGE + "Timber_Plank_Normal.png", (1024, 1024)), 1024, wide)
    planks = recolour(planks, (0.33, 0.29, 0.245), 1.5, 0.5) * (0.72 + 0.56 * noise(1024, wide, 3, 8, 1))[..., None]
    boards = np.random.default_rng(7).uniform(0.84, 1.14, (12, 4))
    rows = np.minimum((np.arange(1024) * 11 / 1024).astype(int), 11)
    joints = np.random.default_rng(8).integers(0, wide, 12)[rows][:, None]
    planks *= np.take_along_axis(boards[rows], (np.arange(wide)[None] + joints) % wide * 4 // wide, 1)[..., None]
    height = np.linspace(1, 0, 1024)[:, None]
    planks = blend(planks, (0.17, 0.175, 0.115), step(0.35, 0.0, height + 0.25 * (noise(1024, wide, 6, 12, 2) - 0.5)) * 0.75)

    thatch = cover(load(game + VILLAGE + "Thatch_Roof_Albedo.png", (2048, 2048)), 512, wide)
    thatch_n = cover(load(game + VILLAGE + "Thatch_Roof_Normal.png", (2048, 2048)), 512, wide)
    strands = noise(512, wide, 2, 256, 3)
    thatch = recolour(thatch, (0.36, 0.305, 0.21), 1.9, 0.2) * (0.6 + 0.8 * strands)[..., None]
    thatch *= (0.75 + 0.5 * noise(512, wide, 2, 9, 4))[..., None]
    thatch = blend(thatch, (0.2, 0.225, 0.1), step(0.5, 0.95, noise(512, wide, 4, 20, 5)) * 0.55)

    stone = cover(load(game + VILLAGE + "Stone_Masonry_Albedo.png", (1024, 1024)), 256, wide, 130)
    stone_n = cover(load(game + VILLAGE + "Stone_Masonry_Normal.png", (1024, 1024)), 256, wide, 130)
    stone = blend(stone * 1.05, (0.19, 0.22, 0.11), step(0.5, 0.95, noise(256, wide, 3, 26, 6)) * 0.6)

    beam = cover(np.rot90(load(game + VILLAGE + "Fence_Wood_Albedo.png", (1024, 1024))), 256, wide, 300)
    beam_n = cover(quarter_turn_normal(load(game + VILLAGE + "Fence_Wood_Normal.png", (1024, 1024))), 256, wide, 300)
    beam = recolour(beam, (0.235, 0.195, 0.155), 0.8, 0.35)
    save(folder, "Ch1_FerryHut", np.concatenate([planks, thatch, stone, beam]), np.concatenate([planks_n, thatch_n, stone_n, beam_n]))


def end_grain(size):
    y, x = np.mgrid[0:size, 0:size] / size - 0.5
    wobble = noise(size, size, 3, 3, 8)
    radius = np.hypot(x, y) * (1 + 0.3 * (wobble - 0.5))
    rings = 0.75 + 0.25 * np.sin(radius * 150)
    angle = np.arctan2(y, x)
    crack = np.minimum.reduce([np.abs(np.sin((angle - a) / 2)) * radius for a in (0.4, 2.3, -1.6)])
    dark = step(0.0, 0.012, crack)
    return np.array([0.3, 0.25, 0.19]) * (rings * (0.45 + 0.55 * dark) * (0.7 + 0.6 * wobble))[..., None]


def rope(game, folder):
    wide = 1024
    wood = np.rot90(load(game + VILLAGE + "Fence_Wood_Albedo.png", (1024, 1024)))
    wood_n = quarter_turn_normal(load(game + VILLAGE + "Fence_Wood_Normal.png", (1024, 1024)))
    wood = recolour(cover(wood, 512, wide, 100), (0.29, 0.25, 0.205), 0.85, 0.3)
    wood = blend(wood, (0.17, 0.19, 0.1), step(0.35, 0.1, np.linspace(0, 1, wide)[None] + 0.3 * (noise(512, wide, 4, 6, 9) - 0.5)) * 0.8)
    strand = load(game + FABRICS + "rope_albedo.png", (512, 256))
    strand_n = load(game + FABRICS + "rope_normal.png", (512, 256))
    strand = cover(strand, 256, wide) @ GREY
    fibre = noise(256, wide, 64, 32, 10)
    twist = np.array([0.5, 0.42, 0.3]) * (0.35 + 0.65 * (strand / strand.max()) ** 1.3 * (0.6 + 0.6 * fibre))[..., None]
    twist *= (0.7 + 0.5 * noise(256, wide, 1, 5, 11))[..., None]
    ends = np.concatenate([end_grain(256)] * 4, 1)
    flat = np.zeros((256, wide, 3)) + (0.5, 0.5, 1.0)
    save(folder, "Ch1_FerryRope", np.concatenate([wood, twist, ends]), np.concatenate([cover(wood_n, 512, wide, 100), cover(strand_n, 256, wide), flat]))


if __name__ == "__main__":
    game, folder = sys.argv[1].rstrip("/") + "/", sys.argv[2]
    Path(folder).mkdir(parents=True, exist_ok=True)
    hut(game, folder)
    rope(game, folder)
