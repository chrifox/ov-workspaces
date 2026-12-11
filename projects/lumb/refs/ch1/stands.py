"""Reshapes the terrain build's baked alder and deadwood scatter into clumps with gaps.

The terrain build spaces trees evenly, so this pass keeps a share of them as clump cores, adds 2-6 companion stems
at 1.5-4 m round each alder core, and derives every scale from the position so reruns on its own output give the same file.
Companions carry "stem": 1 and are dropped and regrown on each run.
"""
import math
import random

import ecology
from geo import clump_noise, path_dist
from sightlines import share

SEED = 77
STEM = "stem"
ALDER, DEADWOOD = "alder", "deadwood"
CORE_KEEP = {ALDER: 0.17, DEADWOOD: 0.2}
GLADE_FREQ = 0.5
GLADE_FLOOR = 0.3
SCALES = {ALDER: (1.2, 2.2), DEADWOOD: (1.0, 1.6)}
SCALE_SKEW = 1.4
SCALE_PHASE = (17.3, -9.1)
STEMS = (3, 7)
REACH = (1.5, 4.0)
COMPANION_SCALE = (0.55, 0.95)
SAPLING_SHARE = 0.3
SAPLING_SCALE = (0.25, 0.45)
ROAD_CLEAR = 5.0
ROAD_MARGIN = 1.0
DRESSING_CLEAR = 3.0
STEM_GAP = 1.5
CELL = 4.0


def map_point(prop, origin):
    return prop["position"][0], origin - prop["position"][2]


def derived_scale(kind, at):
    lo, hi = SCALES[kind]
    return round(lo + (hi - lo) * share((at[0] + SCALE_PHASE[0], at[1] + SCALE_PHASE[1])) ** SCALE_SKEW, 2)


def is_core(kind, at):
    glade = clump_noise((at[0] * GLADE_FREQ, at[1] * GLADE_FREQ))
    return glade >= GLADE_FLOOR and share(at) < CORE_KEEP[kind]


class Cells:
    def __init__(self, points):
        self.cells = {}
        for p in points:
            self.add(p)

    def add(self, p):
        self.cells.setdefault((int(p[0] // CELL), int(p[1] // CELL)), []).append(p)

    def near(self, p, radius):
        cx, cy = int(p[0] // CELL), int(p[1] // CELL)
        reach = int(radius // CELL) + 1
        return any(math.dist(p, q) < radius for dx in range(-reach, reach + 1) for dy in range(-reach, reach + 1) for q in self.cells.get((cx + dx, cy + dy), ()))


def companions(core, scale, origin, roads, taken, avoid, rng):
    out = []
    for _ in range(rng.randint(*STEMS) - 1):
        ang, reach = rng.uniform(0, math.tau), rng.uniform(*REACH)
        at = (round(core["position"][0] + math.cos(ang) * reach, 3), round(origin - core["position"][2] + math.sin(ang) * reach, 3))
        span = SAPLING_SCALE if rng.random() < SAPLING_SHARE else COMPANION_SCALE
        if taken.near(at, STEM_GAP) or avoid.near(at, DRESSING_CLEAR) or min(path_dist(at, r) for r in roads) < ROAD_CLEAR:
            continue
        taken.add(at)
        out.append({"kind": ALDER, "position": [at[0], core["position"][1], round(origin - at[1], 3)], "yaw": rng.randrange(360), "scale": round(scale * rng.uniform(*span), 2), STEM: 1})
    return out


def reshape(scatter, scene, dressing, origin, sight):
    roads = [f["path"] for f in scene["features"] if f["type"] == "path"]
    avoid = Cells([tuple(d["at"]) for d in dressing])
    kept = []
    for prop in scatter:
        if STEM in prop:
            continue
        if prop["kind"] in CORE_KEEP:
            at = map_point(prop, origin)
            if not is_core(prop["kind"], at):
                continue
            prop = dict(prop, scale=derived_scale(prop["kind"], at))
        kept.append(prop)
    kept = sight.keep_scatter(kept, origin)
    taken = Cells([map_point(p, origin) for p in kept if p["kind"] in CORE_KEEP])
    stems = []
    for prop in kept:
        if prop["kind"] == ALDER:
            rng = random.Random("%s:%s" % (SEED, prop["position"][:3:2]))
            stems += companions(prop, prop["scale"], origin, roads, taken, avoid, rng)
    return clear_roads(kept + sight.keep_scatter(stems, origin), scene, origin)


def clear_roads(scatter, scene, origin):
    roads = [(f["path"], f["width"] * 0.5 + ROAD_MARGIN) for f in scene["features"] if f["type"] == "path"]
    return [p for p in scatter if p["kind"] not in ecology.RADIUS or all(path_dist(map_point(p, origin), pts) >= reach for pts, reach in roads)]
