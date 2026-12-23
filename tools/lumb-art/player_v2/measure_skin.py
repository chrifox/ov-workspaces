"""Skin seam and texel density of the INSTALLED player models. Usage: blender -b --python measure_skin.py -- <Assets/Art/Player> [body_albedo_override_dir]"""
import sys, os, bpy
import numpy as np

args = sys.argv[sys.argv.index("--") + 1:]
root, override = args[0], (args[1] if len(args) > 1 else None)


def load(path):
    img = bpy.data.images.load(os.path.abspath(path))
    w, h = img.size
    a = np.empty(w * h * 4, np.float32)
    img.pixels.foreach_get(a)
    return a.reshape(h, w, 4)[..., :3] * 255.0


def rgb2lab(a):
    a = a / 255.0
    a = np.where(a > 0.04045, ((a + 0.055) / 1.055) ** 2.4, a / 12.92)
    M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]])
    xyz = a @ M.T / np.array([0.95047, 1, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116)
    return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)


def sample(tex, uv, r):
    h, w = tex.shape[:2]
    x, y = int(uv[0] * w) % w, int(uv[1] * h) % h
    return tex[max(y - r, 0):y + r + 1, max(x - r, 0):x + r + 1].reshape(-1, 3).mean(0)


for sex, label in (("male", "Male"), ("female", "Female")):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=os.path.abspath(f"{root}/Player{label}.fbx"))
    body_dir = override or f"{root}/{label}"
    tex = [load(f"{body_dir}/{sex}_albedo.png"), load(f"{root}/{label}/{sex}_head_albedo.png")]
    o = next(o for o in bpy.data.objects if o.name.startswith(f"Player{label}_Mesh"))
    me = o.data
    uvs = me.uv_layers.active.data
    V = np.array([(o.matrix_world @ v.co)[:] for v in me.vertices])
    key = lambda i: tuple(np.round(V[i], 4))
    sides = [{}, {}]
    area = [0.0, 0.0]
    uvarea = [0.0, 0.0]
    groups = {g.index: g.name for g in o.vertex_groups}
    hand_uv, arm_uv = [], []
    hand_area = hand_uvarea = 0.0
    for p in me.polygons:
        m = p.material_index
        pts = V[list(p.vertices)]
        t = np.array([uvs[li].uv[:] for li in p.loop_indices])
        a3 = sum(np.linalg.norm(np.cross(pts[i] - pts[0], pts[i + 1] - pts[0])) / 2 for i in range(1, len(pts) - 1))
        a2 = sum(abs(np.cross(t[i] - t[0], t[i + 1] - t[0])) / 2 for i in range(1, len(t) - 1))
        area[m] += a3
        uvarea[m] += a2
        for vi, li in zip(p.vertices, p.loop_indices):
            sides[m].setdefault(key(vi), []).append(uvs[li].uv[:])
        if m == 0:
            top = max(me.vertices[p.vertices[0]].groups, key=lambda g: g.weight, default=None)
            name = groups[top.group] if top else ""
            if "Hand" in name:
                hand_uv.extend(uvs[li].uv[:] for li in p.loop_indices)
                hand_area += a3
                hand_uvarea += a2
            elif "ForeArm" in name:
                arm_uv.extend(uvs[li].uv[:] for li in p.loop_indices)
    for m, part in ((0, "body"), (1, "head")):
        h, w = tex[m].shape[:2]
        print(f"MEASURE {sex} {part} texture {w}x{h} area {area[m]:.3f} m2 density {np.sqrt(uvarea[m] * w * h / area[m]) / 100:.1f} px/cm")
    h, w = tex[0].shape[:2]
    print(f"MEASURE {sex} hands area {hand_area:.3f} m2 density {np.sqrt(hand_uvarea * w * h / hand_area) / 100:.1f} px/cm")
    shared = set(sides[0]) & set(sides[1])
    d = []
    for k in shared:
        body = np.mean([sample(tex[0], u, 3) for u in sides[0][k]], 0)
        head = np.mean([sample(tex[1], u, 3) for u in sides[1][k]], 0)
        d.append(rgb2lab(head) - rgb2lab(body))
    d = np.array(d)
    de = np.linalg.norm(d, axis=1)
    print(f"MEASURE {sex} neck seam verts {len(d)} mean dLab {d.mean(0).round(1)} dE median {np.median(de):.1f} p90 {np.percentile(de, 90):.1f}")
    for name, pts in (("hand", hand_uv), ("forearm", arm_uv)):
        c = rgb2lab(np.array([sample(tex[0], u, 2) for u in pts]))
        print(f"MEASURE {sex} {name} skin median Lab {np.median(c, 0).round(1)}")
