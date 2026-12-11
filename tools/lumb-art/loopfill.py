import numpy as np

EPSILON = 1e-12


def project(points):
    pts = np.asarray(points, dtype=float)
    centred = pts - pts.mean(axis=0)
    axes = np.linalg.svd(centred, full_matrices=False)[2]
    return centred @ axes[:2].T


def signed_area(flat):
    x, y = flat[:, 0], flat[:, 1]
    return 0.5 * float(np.sum(x * np.roll(y, -1) - np.roll(x, -1) * y))


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def crossings(flat):
    n = len(flat)
    count = 0
    for i in range(n):
        for j in range(i + 2, n):
            if i == 0 and j == n - 1:
                continue
            a, b, c, d = flat[i], flat[(i + 1) % n], flat[j], flat[(j + 1) % n]
            if cross(a, b, c) * cross(a, b, d) < 0 and cross(c, d, a) * cross(c, d, b) < 0:
                count += 1
    return count


def holds(a, b, c, p):
    return cross(a, b, p) >= -EPSILON and cross(b, c, p) >= -EPSILON and cross(c, a, p) >= -EPSILON


def ear_quality(a, b, c):
    longest = max(np.sum((b - a) ** 2), np.sum((c - b) ** 2), np.sum((a - c) ** 2))
    return cross(a, b, c) / (longest or 1.0)


def clip_ears(flat, taken):
    order = list(range(len(flat)))
    if signed_area(flat) < 0:
        order.reverse()
    triangles, forced = [], 0
    while len(order) > 3:
        best, best_quality = None, 0.0
        for k in range(len(order)):
            i, j, l = order[k - 1], order[k], order[(k + 1) % len(order)]
            quality = ear_quality(flat[i], flat[j], flat[l])
            if quality <= best_quality or frozenset((i, l)) in taken:
                continue
            if any(holds(flat[i], flat[j], flat[l], flat[m]) for m in order if m not in (i, j, l)):
                continue
            best, best_quality = k, quality
        if best is None:
            forced += 1
            free = [k for k in range(len(order)) if frozenset((order[k - 1], order[(k + 1) % len(order)])) not in taken]
            best = max(free or range(len(order)), key=lambda k: ear_quality(flat[order[k - 1]], flat[order[k]], flat[order[(k + 1) % len(order)]]))
        triangles.append((order[best - 1], order[best], order[(best + 1) % len(order)]))
        order.pop(best)
    triangles.append(tuple(order))
    return triangles, forced


def fill(points, taken=frozenset()):
    flat = project(points)
    flipped = signed_area(flat) < 0
    triangles, forced = clip_ears(flat, taken)
    if flipped:
        triangles = [(c, b, a) for a, b, c in triangles]
    return triangles, forced, crossings(flat)


def loops(directed):
    following = {}
    for start, end in directed:
        following.setdefault(start, []).append(end)
    used, found = set(), []
    for start in list(following):
        for end in following[start]:
            if (start, end) in used:
                continue
            loop, current = [start], end
            used.add((start, end))
            while current != start:
                loop.append(current)
                onward = [v for v in following.get(current, []) if (current, v) not in used]
                if not onward:
                    loop = []
                    break
                used.add((current, onward[0]))
                current = onward[0]
            found.append(loop)
    return found
