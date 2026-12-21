import sys

from PIL import Image

out, box, *paths = sys.argv[1:]
box = tuple(int(v) for v in box.split(","))
tiles = [Image.open(p).convert("RGB").crop(box).resize((3 * (box[2] - box[0]), 3 * (box[3] - box[1])), Image.LANCZOS).point(lambda v: min(255, int(v * 1.6))) for p in paths]
sheet = Image.new("RGB", (tiles[0].width, sum(t.height + 6 for t in tiles)))
y = 0
for t in tiles:
    sheet.paste(t, (0, y))
    y += t.height + 6
sheet.save(out)
