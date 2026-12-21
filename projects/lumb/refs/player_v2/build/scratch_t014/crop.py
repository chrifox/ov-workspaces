import sys

import numpy as np
from PIL import Image

out, box = sys.argv[1], [int(v) for v in sys.argv[2].split(",")]
imgs = [Image.open(p).convert("RGB").crop(box) for p in sys.argv[3:]]
w, h = imgs[0].size
sheet = Image.new("RGB", (w * len(imgs), h))
for k, im in enumerate(imgs):
    sheet.paste(im, (k * w, 0))
sheet = sheet.resize((sheet.width * 3, sheet.height * 3), Image.LANCZOS)
sheet.save(out)
if len(imgs) > 1:
    a, b = (np.asarray(i, np.float32) for i in imgs[:2])
    d = np.abs(a - b)
    print("mean abs diff %.3f max %.1f pixels>8: %d of %d" % (d.mean(), d.max(), int((d.max(axis=2) > 8).sum()), w * h))
