"""Generates Assets/Resources/Ch1/ch1.woodland.json: the tall alder woodland, fallen logs and understory of Ch1 zone Z01.

usage: python woodland.py <scene.json> <dressing.json> <scatter.json> <out.json>
Tree scales are for 8-10 m alder models: 1.9-2.8 gives 16-27 m trees with 0.5-1.0 m trunks.
"""
import json
import math
import random
import sys

SEED = 31
ZONE = "Z01"
Z_ORIGIN = 360.0
BOUNDS = (14.0, 176.0, 188.0, 266.0)
EDGE_INSET = 4.0
TREE_SPACING = 9.0
SCATTER_SPACING = 7.5
TRIES = 60000
TREE_COUNT = 190
ROAD_CLEAR = 7.0
WILLOW_CLEAR = 11.0
RUN_CLEAR = 7.5
MARKER_CLEAR = 6.0
S1_CLEAR = 7.0
OBSTACLES = ((36.0, 229.0), (54.0, 225.8), (88.0, 225.4), (96.0, 224.2))
OBSTACLE_CLEAR = 8.0
RUN_TREES = ((52.0, 226.0), (62.0, 221.9), (72.0, 224.6), (100.0, 224.5), (108.0, 222.6))
RUN_TREE_SCALE = 2.2
SPAWN = (14.0, 226.0)
SHADE = (137.0, 229.0)
SPECIES = (("alder", 0.74, 1.9, 2.8), ("deadwood", 0.17, 2.2, 3.2), ("willow", 0.09, 1.8, 2.3))
LOG_COUNT = 34
LOG_SCALE = (1.2, 2.0)
LOG_ROAD_CLEAR = 4.5
LOG_RUN_CLEAR = 5.0
LOG_TREE_CLEAR = 2.5
LOG_HALF_LENGTH = 4.5
COVER_PER_TREE = (3, 7)
COVER_REACH = (2.0, 7.0)
COVER_ROAD_CLEAR = 3.0
COVER_RUN_CLEAR = 3.0
COVER_S1_CLEAR = 4.5
COVER_SCALE = (1.6, 2.8)


def seg_dist(p, a, b):
    ab = (b[0] - a[0], b[1] - a[1])
    n = ab[0] * ab[0] + ab[1] * ab[1]
    t = 0.0 if n == 0 else max(0.0, min(1.0, ((p[0] - a[0]) * ab[0] + (p[1] - a[1]) * ab[1]) / n))
    return math.dist(p, (a[0] + ab[0] * t, a[1] + ab[1] * t))


def path_dist(p, pts):
    return min(seg_dist(p, pts[i], pts[i + 1]) for i in range(len(pts) - 1))


def inside(p, poly):
    c = False
    j = len(poly) - 1
    for i in range(len(poly)):
        a, b = poly[i], poly[j]
        if (a[1] > p[1]) != (b[1] > p[1]) and p[0] < (b[0] - a[0]) * (p[1] - a[1]) / (b[1] - a[1]) + a[0]:
            c = not c
        j = i
    return c


class World:
    def __init__(self, scene, dressing, scatter):
        zone = next(z for z in scene["zones"] if z["id"] == ZONE)
        self.outline = [tuple(p) for p in zone["outline"]]
        self.roads = [f["path"] for f in scene["features"] if f["type"] == "path"]
        self.markers = [tuple(f["centre"]) for f in scene["features"] if f["type"] in ("marker", "shrine", "lookout", "boss") and "centre" in f and f.get("zone") == ZONE]
        self.s1 = next(tuple(f["at"]) for f in scene["features"] if f.get("id") == "S1")
        self.run = (SPAWN, SHADE)
        self.dressed = [d for d in dressing if d["zone"] == ZONE and d["kind"] in ("alder", "deadwood", "willow")]
        self.scatter = [(p["position"][0], Z_ORIGIN - p["position"][2]) for p in scatter if p["kind"] in ("alder", "deadwood")]

    def inside_zone(self, p):
        if not inside(p, self.outline):
            return False
        n = len(self.outline)
        return min(seg_dist(p, self.outline[i], self.outline[(i + 1) % n]) for i in range(n)) >= EDGE_INSET

    def road(self, p):
        return min(path_dist(p, r) for r in self.roads)

    def run_line(self, p):
        return seg_dist(p, *self.run)

    def tree_ok(self, p):
        if not self.inside_zone(p) or self.road(p) < ROAD_CLEAR or self.run_line(p) < RUN_CLEAR:
            return False
        if math.dist(p, self.s1) < S1_CLEAR or any(math.dist(p, o) < OBSTACLE_CLEAR for o in OBSTACLES):
            return False
        return all(math.dist(p, m) >= MARKER_CLEAR for m in self.markers)


def pick_species(rng):
    r = rng.random()
    for name, share, lo, hi in SPECIES:
        r -= share
        if r <= 0:
            return name, round(rng.uniform(lo, hi), 2)
    name, _, lo, hi = SPECIES[0]
    return name, round(rng.uniform(lo, hi), 2)


def place_trees(world, rng):
    trees = [{"at": d["at"], "scale": d["scale"]} for d in world.dressed]
    x0, x1, y0, y1 = BOUNDS
    for _ in range(TRIES):
        if len(trees) >= TREE_COUNT:
            break
        p = (round(rng.uniform(x0, x1), 1), round(rng.uniform(y0, y1), 1))
        if not world.tree_ok(p):
            continue
        if any(math.dist(p, t["at"]) < TREE_SPACING for t in trees) or any(math.dist(p, s) < SCATTER_SPACING for s in world.scatter):
            continue
        kind, scale = pick_species(rng)
        if kind == "willow" and (world.road(p) < WILLOW_CLEAR or world.run_line(p) < WILLOW_CLEAR):
            kind, scale = "alder", round(rng.uniform(1.9, 2.8), 2)
        trees.append({"zone": ZONE, "kind": kind, "at": list(p), "yaw": rng.randrange(360), "scale": scale})
    return [t for t in trees if "kind" in t]


def place_logs(world, trees, rng):
    logs = []
    x0, x1, y0, y1 = BOUNDS
    for _ in range(TRIES):
        if len(logs) >= LOG_COUNT:
            break
        p = (round(rng.uniform(x0, x1), 1), round(rng.uniform(y0, y1), 1))
        yaw = rng.randrange(360)
        ends = [(p[0] + math.sin(math.radians(yaw)) * s * LOG_HALF_LENGTH, p[1] + math.cos(math.radians(yaw)) * s * LOG_HALF_LENGTH) for s in (-1, 0, 1)]
        if not all(world.inside_zone(e) for e in ends):
            continue
        if any(world.road(e) < LOG_ROAD_CLEAR or world.run_line(e) < LOG_RUN_CLEAR or math.dist(e, world.s1) < S1_CLEAR for e in ends):
            continue
        if any(math.dist(e, o) < OBSTACLE_CLEAR for e in ends for o in OBSTACLES) or any(math.dist(p, m) < MARKER_CLEAR for m in world.markers):
            continue
        if any(math.dist(e, t["at"]) < LOG_TREE_CLEAR + t["scale"] * 0.3 for e in ends for t in trees):
            continue
        if any(math.dist(p, l["at"]) < 6.0 for l in logs):
            continue
        logs.append({"zone": ZONE, "kind": "log", "at": list(p), "yaw": yaw, "scale": round(rng.uniform(*LOG_SCALE), 2)})
    return logs


def place_cover(world, trees, rng):
    cover = []
    for t in trees:
        for _ in range(rng.randint(*COVER_PER_TREE)):
            ang, reach = rng.uniform(0, math.tau), rng.uniform(*COVER_REACH)
            p = (round(t["at"][0] + math.cos(ang) * reach, 1), round(t["at"][1] + math.sin(ang) * reach, 1))
            if not world.inside_zone(p) or world.road(p) < COVER_ROAD_CLEAR or world.run_line(p) < COVER_RUN_CLEAR:
                continue
            if math.dist(p, world.s1) < COVER_S1_CLEAR or any(math.dist(p, m) < 2.5 for m in world.markers):
                continue
            cover.append({"zone": ZONE, "kind": rng.choice(("bracken", "bracken", "sedge")), "at": list(p), "yaw": rng.randrange(360), "scale": round(rng.uniform(*COVER_SCALE), 2)})
    return cover


def main():
    scene = json.load(open(sys.argv[1]))
    dressing = json.load(open(sys.argv[2]))["props"]
    scatter = json.load(open(sys.argv[3]))["props"]
    world = World(scene, dressing, scatter)
    rng = random.Random(SEED)
    trees = place_trees(world, rng)
    trees += [{"zone": ZONE, "kind": "alder", "at": list(at), "yaw": 0, "scale": RUN_TREE_SCALE} for at in RUN_TREES]
    around = trees + [{"at": d["at"], "scale": d["scale"]} for d in world.dressed]
    props = trees + place_logs(world, around, rng) + place_cover(world, around, rng)
    json.dump({"props": props}, open(sys.argv[4], "w"), indent=1)
    print(len(trees), "trees", len(props), "props")


if __name__ == "__main__":
    main()
