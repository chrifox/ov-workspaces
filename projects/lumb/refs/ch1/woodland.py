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
COVER_PER_TREE = (4, 9)
COVER_REACH = (2.0, 7.0)
COVER_ROAD_CLEAR = 3.0
COVER_RUN_CLEAR = 3.0
COVER_S1_CLEAR = 4.5
COVER_SCALE = (1.0, 1.9)
COVER_KINDS = ("bracken", "bracken", "sedge", "sedge", "shrub")
DAMP_THRESHOLD = 0.5
DAMP_SEED = 91.7
SHADE_SHRUB_KEEP = 0.1
KIND_SCALE = {"bracken": (0.8, 1.5), "sedge": (0.9, 1.6), "shrub": (1.4, 2.4), "bramble": (1.2, 2.2), "nettle": (0.9, 1.6), "horsetail": (1.0, 1.8), "iris": (1.1, 1.9), "meadowsweet": (1.2, 2.0)}
BANK_SKIP = 0.35

BANK_STEP = 5.0
BANK_BEYOND_WATER = (-0.5, 1.5)
BANK_CLUMP = (3, 5)
BANK_SPREAD = 1.3
BANK_SCALE = (1.1, 2.0)
BANK_ROAD_CLEAR = 3.0
BANK_EDGE_CLEAR = 3.0
CLUMP_SCALE = 8.0
CLUMP_KEEP = 0.35
LITTER_PER_TREE = (4, 7)
LITTER_REACH = (1.2, 5.0)
LITTER_SCALE = (1.2, 2.0)
SCALE_SKEW = 1.6
SATELLITES = (1, 3)
SATELLITE_REACH = (1.0, 2.0)
SATELLITE_SHARE = (0.6, 0.9)
SATELLITE_KINDS = ("bracken", "sedge", "shrub", "bramble", "cattail", "iris", "horsetail", "nettle", "meadowsweet")
BANK_MIX = (("cattail", 0.6), ("iris", 0.25), ("meadowsweet", 0.15))
BANK_INNER = {"cattail": (-0.5, 1.5), "iris": (-0.8, 0.6), "meadowsweet": (2.0, 5.0)}
SPRING_ID = "seed-clean-spring"
SPRING_RING = (1.2, 4.0)
SPRING_COUNT = 14
SPRING_KINDS = ("iris", "horsetail", "horsetail", "sedge")
HORSETAIL_DAMP = 0.62
FUNGUS_PER_LOG = (2, 4)
FUNGUS_REACH = 1.4
FUNGUS_SCALE = (0.8, 1.4)
SATELLITE_EDGE_CLEAR = 1.5
VERGE_STEP = 3.5
VERGE_OFFSET = (3.5, 7.0)
VERGE_KINDS = ("bramble", "bramble", "bramble", "shrub", "shrub", "sedge", "nettle", "nettle", "horsetail")


def damp(p):
    return clump_noise((p[0] + DAMP_SEED, p[1] - DAMP_SEED))


def cover_kind(p, rng):
    kind = rng.choice(COVER_KINDS)
    if kind == "sedge" and damp(p) < DAMP_THRESHOLD:
        kind = "bracken"
    if kind == "shrub" and rng.random() > SHADE_SHRUB_KEEP:
        return None
    return kind


def kind_scale(kind, rng):
    return skewed(rng, KIND_SCALE.get(kind, COVER_SCALE))


def skewed(rng, span):
    return round(span[0] + (span[1] - span[0]) * rng.random() ** SCALE_SKEW, 2)


def lattice(ix, iy):
    n = math.sin(ix * 127.1 + iy * 311.7) * 43758.5453
    return n - math.floor(n)


def clump_noise(p):
    x, y = p[0] / CLUMP_SCALE, p[1] / CLUMP_SCALE
    ix, iy = math.floor(x), math.floor(y)
    fx, fy = x - ix, y - iy
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    top = lattice(ix, iy) * (1 - fx) + lattice(ix + 1, iy) * fx
    bottom = lattice(ix, iy + 1) * (1 - fx) + lattice(ix + 1, iy + 1) * fx
    return top * (1 - fy) + bottom * fy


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
            if clump_noise(p) < CLUMP_KEEP:
                continue
            kind = cover_kind(p, rng)
            if kind is not None:
                cover.append({"zone": ZONE, "kind": kind, "at": list(p), "yaw": rng.randrange(360), "scale": kind_scale(kind, rng)})
    return cover


def place_litter(world, trees, rng):
    litter = []
    for t in trees:
        for _ in range(rng.randint(*LITTER_PER_TREE)):
            ang, reach = rng.uniform(0, math.tau), rng.uniform(*LITTER_REACH)
            p = (round(t["at"][0] + math.cos(ang) * reach, 1), round(t["at"][1] + math.sin(ang) * reach, 1))
            if not world.inside_zone(p) or world.road(p) < COVER_ROAD_CLEAR or world.run_line(p) < COVER_RUN_CLEAR:
                continue
            if any(math.dist(p, m) < 2.5 for m in world.markers):
                continue
            litter.append({"zone": ZONE, "kind": "litter", "at": list(p), "yaw": rng.randrange(360), "scale": skewed(rng, LITTER_SCALE)})
    return litter


def place_verge(world, rng):
    verge = []
    for road in world.roads:
        for a, b in zip(road, road[1:]):
            length = math.dist(a, b)
            if length == 0:
                continue
            nx, ny = (b[1] - a[1]) / length, (a[0] - b[0]) / length
            for i in range(int(length // VERGE_STEP)):
                t = (i + rng.random()) * VERGE_STEP / length
                off = rng.choice((-1, 1)) * rng.uniform(*VERGE_OFFSET)
                p = (round(a[0] + (b[0] - a[0]) * t + nx * off, 1), round(a[1] + (b[1] - a[1]) * t + ny * off, 1))
                if not world.inside_zone(p) or world.road(p) < COVER_ROAD_CLEAR or world.run_line(p) < COVER_RUN_CLEAR or clump_noise(p) < CLUMP_KEEP:
                    continue
                if math.dist(p, world.s1) < COVER_S1_CLEAR or any(math.dist(p, m) < 2.5 for m in world.markers):
                    continue
                kind = rng.choice(VERGE_KINDS)
                if kind == "sedge" and damp(p) < DAMP_THRESHOLD or kind == "horsetail" and damp(p) < HORSETAIL_DAMP:
                    continue
                verge.append({"zone": ZONE, "kind": kind, "at": list(p), "yaw": rng.randrange(360), "scale": kind_scale(kind, rng)})
    return verge


def edge_dist(p, outline):
    return min(seg_dist(p, outline[i], outline[(i + 1) % len(outline)]) for i in range(len(outline)))


def place_spring(scene, world, rng):
    spring = next((f for f in scene["features"] if f.get("id") == SPRING_ID), None)
    if spring is None:
        return []
    zone, centre = spring["zone"], spring["at"]
    plants = []
    for _ in range(SPRING_COUNT):
        ang, reach = rng.uniform(0, math.tau), rng.uniform(*SPRING_RING)
        p = (round(centre[0] + math.cos(ang) * reach, 1), round(centre[1] + math.sin(ang) * reach, 1))
        if world.road(p) < BANK_ROAD_CLEAR:
            continue
        kind = rng.choice(SPRING_KINDS)
        plants.append({"zone": zone, "kind": kind, "at": list(p), "yaw": rng.randrange(360), "scale": kind_scale(kind, rng)})
    return plants


def place_fungi(props, rng):
    fungi = []
    for log in (p for p in props if p["kind"] in ("log", "deadwood")):
        for _ in range(rng.randint(*FUNGUS_PER_LOG)):
            ang = rng.uniform(0, math.tau)
            p = (round(log["at"][0] + math.cos(ang) * FUNGUS_REACH, 1), round(log["at"][1] + math.sin(ang) * FUNGUS_REACH, 1))
            fungi.append({"zone": log["zone"], "kind": "fungus", "at": list(p), "yaw": rng.randrange(360), "scale": skewed(rng, FUNGUS_SCALE)})
    return fungi


def place_bank(scene, world, rng):
    zones = [(z["id"], [tuple(p) for p in z["outline"]]) for z in scene["zones"]]
    stream = next(f for f in scene["features"] if f["type"] == "stream")
    river, half_width = stream["path"], stream["width"] / 2
    bank = []
    for a, b in zip(river, river[1:]):
        length = math.dist(a, b)
        nx, ny = (b[1] - a[1]) / length, (a[0] - b[0]) / length
        for i in range(int(length // BANK_STEP)):
            t = (i + rng.random()) * BANK_STEP / length
            kind = rng.choices([k for k, _ in BANK_MIX], [w for _, w in BANK_MIX])[0]
            side = rng.choice((-1, 1)) * (half_width + rng.uniform(*BANK_INNER[kind]))
            centre = (a[0] + (b[0] - a[0]) * t + nx * side, a[1] + (b[1] - a[1]) * t + ny * side)
            zone = next((zid for zid, outline in zones if inside(centre, outline) and edge_dist(centre, outline) >= BANK_EDGE_CLEAR), None)
            if zone is None or rng.random() < BANK_SKIP:
                continue
            for _ in range(rng.randint(*BANK_CLUMP)):
                p = (round(centre[0] + rng.uniform(-BANK_SPREAD, BANK_SPREAD), 1), round(centre[1] + rng.uniform(-BANK_SPREAD, BANK_SPREAD), 1))
                if world.road(p) < BANK_ROAD_CLEAR or any(math.dist(p, m) < 2.5 for m in world.markers):
                    continue
                bank.append({"zone": zone, "kind": kind, "at": list(p), "yaw": rng.randrange(360), "scale": kind_scale(kind, rng) if kind != "cattail" else skewed(rng, BANK_SCALE)})
    return bank


def add_satellites(scene, world, plants, rng):
    zones = {z["id"]: [tuple(p) for p in z["outline"]] for z in scene["zones"]}
    children = []
    for parent in plants:
        if parent["kind"] not in SATELLITE_KINDS:
            continue
        for _ in range(rng.randint(*SATELLITES)):
            ang, reach = rng.uniform(0, math.tau), rng.uniform(*SATELLITE_REACH)
            p = (round(parent["at"][0] + math.cos(ang) * reach, 1), round(parent["at"][1] + math.sin(ang) * reach, 1))
            outline = zones[parent["zone"]]
            if not inside(p, outline) or edge_dist(p, outline) < SATELLITE_EDGE_CLEAR or world.road(p) < COVER_ROAD_CLEAR - 0.5:
                continue
            if parent["zone"] == ZONE and world.run_line(p) < COVER_RUN_CLEAR:
                continue
            if any(math.dist(p, m) < 2.5 for m in world.markers):
                continue
            children.append(dict(parent, at=list(p), yaw=rng.randrange(360), scale=round(parent["scale"] * rng.uniform(*SATELLITE_SHARE), 2)))
    return children


REF_ZONES = ("Z01", "Z02")
GROUND_KINDS = ("bracken", "sedge", "shrub", "bramble", "nettle", "horsetail", "iris", "meadowsweet", "cattail", "litter", "fungus")
ZONE_COVER = {
    "Z03": (0.40, (("sedge", 0.6), ("litter", 0.4))),
    "Z04": (0.35, (("litter", 0.8), ("bracken", 0.2))),
    "Z05": (0.08, (("litter", 0.6), ("sedge", 0.4))),
    "Z06": (0.40, (("bracken", 0.55), ("litter", 0.45))),
}
ZONE_SEED_OFFSET = 1000
ZONE_MIN_SPACING = 1.0
ZONE_MARKER_CLEAR = 2.5
ZONE_SITE_CLEAR = 8.0
ZONE_CLUMP_KEEP = 0.45
REED_ZONE = "Z02"
REED_STEP = 2.5
REED_CLUMP = (4, 7)
REED_SPREAD = 1.1
REED_BEYOND_WATER = (-0.3, 1.2)
REED_SKIP = 0.2
REED_EDGE_CLEAR = 3.0
REED_SEED_OFFSET = 2000


def poly_area(poly):
    return abs(sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1] for i in range(len(poly)))) / 2


def zone_outline(scene, zone):
    return [tuple(p) for p in next(z for z in scene["zones"] if z["id"] == zone)["outline"]]


def reference_density(scene, props):
    rates = []
    for zone in REF_ZONES:
        n = sum(1 for p in props if p["zone"] == zone and p["kind"] in GROUND_KINDS)
        rates.append(n / poly_area(zone_outline(scene, zone)))
    return sum(rates) / len(rates)


def zone_blockers(scene):
    markers = [tuple(f["centre"]) for f in scene["features"] if f["type"] in ("marker", "shrine", "lookout", "boss") and "centre" in f]
    sites = [tuple(f["at"] if "at" in f else f["centre"]) for f in scene["features"] if f["type"] in ("building", "well", "hollow") and ("at" in f or "centre" in f)]
    return markers, sites


def place_zone_cover(scene, world, density):
    markers, sites = zone_blockers(scene)
    out = []
    for zone, (share, mix) in ZONE_COVER.items():
        rng = random.Random(SEED + ZONE_SEED_OFFSET + int(zone[1:]))
        outline = zone_outline(scene, zone)
        target = round(density * share * poly_area(outline))
        xs, ys = [p[0] for p in outline], [p[1] for p in outline]
        placed = []
        for _ in range(TRIES * 4):
            if len(placed) >= target:
                break
            p = (round(rng.uniform(min(xs), max(xs)), 1), round(rng.uniform(min(ys), max(ys)), 1))
            if not inside(p, outline) or edge_dist(p, outline) < EDGE_INSET or world.road(p) < COVER_ROAD_CLEAR:
                continue
            if clump_noise(p) < ZONE_CLUMP_KEEP or any(math.dist(p, m) < ZONE_MARKER_CLEAR for m in markers) or any(math.dist(p, s) < ZONE_SITE_CLEAR for s in sites):
                continue
            if any(math.dist(p, q["at"]) < ZONE_MIN_SPACING for q in placed):
                continue
            kind = rng.choices([k for k, _ in mix], [w for _, w in mix])[0]
            placed.append({"zone": zone, "kind": kind, "at": list(p), "yaw": rng.randrange(360), "scale": kind_scale(kind, rng) if kind != "litter" else skewed(rng, LITTER_SCALE)})
        out += placed
    return out


def place_reeds(scene, world):
    rng = random.Random(SEED + REED_SEED_OFFSET)
    outline = zone_outline(scene, REED_ZONE)
    stream = next(f for f in scene["features"] if f["type"] == "stream")
    river, half_width = stream["path"], stream["width"] / 2
    markers, _ = zone_blockers(scene)
    reeds = []
    for a, b in zip(river, river[1:]):
        length = math.dist(a, b)
        nx, ny = (b[1] - a[1]) / length, (a[0] - b[0]) / length
        for i in range(int(length // REED_STEP)):
            t = (i + rng.random()) * REED_STEP / length
            side = rng.choice((-1, 1)) * (half_width + rng.uniform(*REED_BEYOND_WATER))
            centre = (a[0] + (b[0] - a[0]) * t + nx * side, a[1] + (b[1] - a[1]) * t + ny * side)
            if not inside(centre, outline) or edge_dist(centre, outline) < REED_EDGE_CLEAR or rng.random() < REED_SKIP:
                continue
            for _ in range(rng.randint(*REED_CLUMP)):
                p = (round(centre[0] + rng.uniform(-REED_SPREAD, REED_SPREAD), 1), round(centre[1] + rng.uniform(-REED_SPREAD, REED_SPREAD), 1))
                if not inside(p, outline) or world.road(p) < BANK_ROAD_CLEAR or any(math.dist(p, m) < ZONE_MARKER_CLEAR for m in markers):
                    continue
                reeds.append({"zone": REED_ZONE, "kind": "cattail", "at": list(p), "yaw": rng.randrange(360), "scale": skewed(rng, BANK_SCALE)})
    return reeds


def verify_zone_props(scene, world, props):
    markers, sites = zone_blockers(scene)
    for p in props:
        if p["zone"] not in ZONE_COVER and p["zone"] != REED_ZONE:
            continue
        at = tuple(p["at"])
        assert inside(at, zone_outline(scene, p["zone"])), p
        assert world.road(at) >= COVER_ROAD_CLEAR - 0.5 or p["kind"] == "cattail", p
        assert not any(math.dist(at, s) < ZONE_SITE_CLEAR for s in sites) or p["zone"] == REED_ZONE, p


def main():
    scene = json.load(open(sys.argv[1]))
    dressing = json.load(open(sys.argv[2]))["props"]
    scatter = json.load(open(sys.argv[3]))["props"]
    world = World(scene, dressing, scatter)
    rng = random.Random(SEED)
    trees = place_trees(world, rng)
    trees += [{"zone": ZONE, "kind": "alder", "at": list(at), "yaw": 0, "scale": RUN_TREE_SCALE} for at in RUN_TREES]
    around = trees + [{"at": d["at"], "scale": d["scale"]} for d in world.dressed]
    plants = place_cover(world, around, rng) + place_verge(world, rng) + place_bank(scene, world, rng)
    plants += place_spring(scene, world, rng)
    props = trees + place_logs(world, around, rng) + plants + add_satellites(scene, world, plants, rng) + place_litter(world, around, rng)
    props += place_fungi(props, rng)
    density = reference_density(scene, props)
    extra = place_zone_cover(scene, world, density) + place_reeds(scene, world)
    verify_zone_props(scene, world, extra)
    props += extra
    with open(sys.argv[4], "w", newline="\n") as out:
        json.dump({"props": props}, out, indent=1)
    print(len(trees), "trees", len(props), "props", "ref density %.4f/m2" % density)
    for zone in sorted({p["zone"] for p in props}):
        print(zone, sum(1 for p in props if p["zone"] == zone and p["kind"] in GROUND_KINDS), "ground cover", sum(1 for p in props if p["zone"] == zone and p["kind"] == "cattail"), "cattail")


if __name__ == "__main__":
    main()
