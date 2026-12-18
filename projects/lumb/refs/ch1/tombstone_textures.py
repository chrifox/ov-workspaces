import os
import sys

import numpy as np
from PIL import Image

SIZE = 1024
ALBEDO_QUALITY = 92


def load(folder, name):
    return Image.open(os.path.join(folder, name)).convert("RGB")


def shrink(image, size):
    return image.resize((size, size), Image.Resampling.LANCZOS)


def renormalise(image):
    data = np.asarray(image, dtype=np.float32) / 127.5 - 1.0
    length = np.linalg.norm(data, axis=2, keepdims=True)
    data = data / np.maximum(length, 1e-6)
    return Image.fromarray(np.clip((data + 1.0) * 127.5 + 0.5, 0, 255).astype(np.uint8), "RGB")


def main(source, out, name):
    albedo = shrink(load(source, "Tombstone_baseColor.png"), SIZE)
    albedo.save(os.path.join(out, name + "_albedo.jpg"), quality=ALBEDO_QUALITY, subsampling=0)
    normal = renormalise(shrink(load(source, "Tombstone_normal.png"), SIZE))
    normal.save(os.path.join(out, name + "_normal.png"), optimize=True)
    orm = np.asarray(shrink(load(source, "Tombstone_metallicRoughness.png"), 512), dtype=np.float32) / 255.0
    for channel, label in enumerate(("occlusion", "roughness", "metallic")):
        values = orm[:, :, channel]
        print(label, "mean %.3f min %.3f max %.3f p5 %.3f p95 %.3f" % (values.mean(), values.min(), values.max(), np.percentile(values, 5), np.percentile(values, 95)))
    shrink(albedo, 512).save(os.path.join(out, "preview_albedo.png"))
    shrink(normal, 512).save(os.path.join(out, "preview_normal.png"))
    Image.fromarray((orm * 255).astype(np.uint8), "RGB").save(os.path.join(out, "preview_orm.png"))
    for file in sorted(os.listdir(out)):
        print(file, os.path.getsize(os.path.join(out, file)))


if __name__ == "__main__":
    Image.MAX_IMAGE_PIXELS = 4096 * 4096
    main(*sys.argv[1:])
