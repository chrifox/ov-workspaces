import sys

import numpy as np
from PIL import Image

CELL = (1024, 512)
COLS, ROWS = 2, 4
ALPHA_LO, ALPHA_HI, ALPHA_GAMMA = 10.0, 100.0, 0.8


def cutout(img):
    rgb = np.asarray(img.convert("RGB"), dtype=np.float32)
    a = np.clip((rgb.max(axis=2) - ALPHA_LO) / (ALPHA_HI - ALPHA_LO), 0.0, 1.0) ** ALPHA_GAMMA
    colour = np.clip(rgb / np.maximum(a, 1e-3)[..., None], 0, 255) * (a > 0)[..., None]
    return Image.fromarray(np.dstack([colour, a * 255]).astype(np.uint8), "RGBA").resize(CELL, Image.LANCZOS)


def quadrants(img):
    w, h = img.size
    return [img.crop((x * w // 2, y * h // 2, (x + 1) * w // 2, (y + 1) * h // 2)) for y in range(2) for x in range(2)]


def main(corner, sheet, quad_sheet, out):
    webs = [Image.open(corner), Image.open(sheet)] + quadrants(Image.open(quad_sheet))
    atlas = Image.new("RGBA", (CELL[0] * COLS, CELL[1] * ROWS), (0, 0, 0, 0))
    for i, w in enumerate(webs):
        atlas.paste(cutout(w), ((i % COLS) * CELL[0], (i // COLS) * CELL[1]))
    atlas.save(out)
    print(len(webs), "webs", atlas.size)


if __name__ == "__main__":
    main(*sys.argv[1:5])
