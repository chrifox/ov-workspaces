"""Per-zone ecology for Ch1: species tables, clines, clearings and line features, placed after the Z01 woodland.
A conifer skyline (props flagged "sky") stands outside the zone outlines where the baked scatter is all alder.

Kinds match Ch1Dressing.cs. spruce, pine, birch, bilberry, hummock, bracket, lichenrock, wall, fence and chewedstump are
primitives built at runtime by Ch1DressingPrimitives; log is built in the editor by Ch1DressingBuilder.
Map frame: x east, y south. A prop's yaw is the map bearing of its local length axis: wall and fence use atan2(dy, dx),
log uses that plus 90.
"""
import math
import random
from dataclasses import dataclass
from typing import Optional

from geo import clump_noise, edge_dist, inside, path_dist, poly_area

SEED = 531
EDGE_INSET = 3.0
TRIES_PER_TARGET = 80
RAMP_SAMPLES = 600
ROAD_CLEAR = {True: 5.0, False: 2.5}
MARKER_CLEAR = {True: 5.0, False: 3.0}
SCALE_FLOOR, SCALE_CEIL = 0.5, 1.2
OVERLAP = 0.75
CLUMP_OVERLAP = 0.36
CLUMP_GAP = 20.0
CLUMP_REACH = (1.5, 4.0)
CLUMP_MIN_STEM = 1.5
CLUMP_TRIES = 12
COMPANION_SCALE = (0.6, 0.95)
SAPLING_SHARE = 0.3
SAPLING_SCALE = (0.25, 0.45)
STAND = (3, 7)
SKY_BAND = (8.0, 60.0)
SKY_STEMS = 320
SKY_TRIES = 400
SKY_GLADE_FREQ = 0.5
SKY_GLADE_FLOOR = 0.35
SKY_PINE_SHARE = 0.25
SKY_SCALE = {"spruce": (0.85, 1.2), "pine": (0.85, 1.2)}
GRID_CELL = 4.0
RIVER_ZONE = "Z02"
HAND = (790.0, 86.0)
HAND_CLEAR = 5.0
RING = (800.0, 78.0)
RING_CLEAR = 19.0
ARENA = (958.0, 76.0)
ARENA_CLEAR = 30.0
WELL = (688.0, 200.0)
WELL_CLEAR = 5.0
RUIN = (615.0, 125.0, 665.0, 159.0)
HOUSE = (12.0, 218.0, 40.0, 238.0)
RECTS = (RUIN, HOUSE)
BARE_NEAR, BARE_SPAN = 8.0, 22.0
RESERVED = (((26.0, 228.0), 24.0), ((92.0, 250.0), 8.5))
GAP_RESERVE_CLEAR = 2.5
RADIUS = {"alder": 2.4, "willow": 3.2, "deadwood": 1.8, "rock": 0.9, "spruce": 2.8, "pine": 3.0, "birch": 2.2, "lichenrock": 1.3, "boulder": 1.5,
          "erratic": 3.5, "rootplate": 3.0, "log": 3.0, "wall": 1.5, "woodpile": 1.5, "chewedstump": 1.0}
MODEL_KINDS = ("alder", "willow", "deadwood", "rock")
MARKER_TYPES = ("marker", "shrine", "lookout", "boss")


@dataclass(frozen=True)
class Layer:
    kind: str
    density: float
    scale: tuple
    power: float = 1.0
    solid: bool = False
    spacing: float = 1.0
    seed: int = 0
    keep: float = 0.0
    region: Optional[tuple] = None
    x_ramp: Optional[tuple] = None
    wet: Optional[tuple] = None
    cliff: Optional[tuple] = None
    veteran: Optional[tuple] = None
    bare: bool = False
    in_ring: bool = False
    in_gap: bool = False
    clump: Optional[tuple] = None


BANK = (34.0, 298.0)
WINDTHROW = (92.0, 250.0)
FEN = (RING[0], RING[1], 0.0, 6.5)

LAYERS = {
    "Z01": (
        Layer("nettle", 12, (0.9, 1.6), spacing=1.1, seed=1, keep=0.35, region=BANK + (12.0, 32.0)),
        Layer("bramble", 7, (1.2, 2.2), spacing=2.2, seed=2, keep=0.4, region=BANK + (18.0, 33.0)),
        Layer("spruce", 3.5, (0.85, 1.2), power=0.8, solid=True, x_ramp=(190, 100), clump=STAND),
        Layer("pine", 1.5, (0.85, 1.2), solid=True, x_ramp=(170, 90), veteran=(0.05, 1.3), clump=STAND),
        Layer("birch", 2, (0.85, 1.3), solid=True, clump=STAND),
        Layer("hummock", 3.5, (0.6, 1.5), spacing=2.0, seed=3, keep=0.5),
        Layer("bilberry", 7, (0.8, 1.5), spacing=1.4, seed=4, keep=0.45),
        Layer("bracket", 0.8, (0.8, 1.3), spacing=6.0),
        Layer("birch", 40, (0.3, 0.5), solid=True, region=WINDTHROW + (0.0, 8.5), in_gap=True),
        Layer("horsetail", 5, (1.0, 1.8), spacing=1.5, x_ramp=(140, 190)),
        Layer("spruce", 3, (0.2, 0.4), solid=True, seed=5, keep=0.5),
        Layer("shrub", 3, (1.4, 2.4), spacing=2.5, seed=6, keep=0.5),
    ),
    "Z02": (
        Layer("alder", 5, (1.2, 2.1), solid=True, seed=11, keep=0.4, wet=(6, 30), clump=STAND),
        Layer("willow", 1.2, (1.8, 2.5), solid=True, wet=(0, 14), veteran=(0.1, 3.0)),
        Layer("spruce", 3, (0.7, 1.15), solid=True, wet=(30, 400), clump=STAND),
        Layer("spruce", 3, (0.85, 1.2), solid=True, x_ramp=(300, 252), clump=STAND),
        Layer("birch", 2, (0.85, 1.25), solid=True, seed=12, keep=0.3, x_ramp=(292, 252), clump=STAND),
        Layer("nettle", 8, (0.9, 1.6), spacing=1.1, seed=13, keep=0.4, wet=(14, 34)),
        Layer("sedge", 8, (0.9, 1.6), spacing=1.1, wet=(0.5, 6)),
        Layer("horsetail", 6, (1.0, 1.8), spacing=1.2, wet=(1, 8)),
        Layer("hummock", 2.5, (0.5, 1.1), spacing=2.0, seed=14, keep=0.5),
        Layer("birch", 4, (0.6, 1.0), solid=True, x_ramp=(410, 462), clump=STAND),
        Layer("meadowsweet", 6, (1.2, 2.0), spacing=1.4, seed=15, keep=0.5, x_ramp=(410, 462)),
        Layer("alder", 3, (0.6, 1.0), solid=True, seed=16, keep=0.4, wet=(6, 30)),
        Layer("shrub", 4, (1.4, 2.4), spacing=2.5, seed=17, keep=0.45, wet=(10, 45)),
    ),
    "Z03": (
        Layer("nettle", 9, (0.9, 1.6), spacing=1.2, seed=21, keep=0.4, bare=True),
        Layer("meadowsweet", 5, (1.2, 2.0), spacing=1.4, seed=22, keep=0.5, bare=True),
        Layer("birch", 2.2, (0.6, 1.1), solid=True, seed=23, keep=0.5, clump=STAND),
        Layer("shrub", 3, (1.6, 2.6), spacing=2.5, seed=24, keep=0.5),
        Layer("alder", 5, (1.2, 2.0), solid=True, x_ramp=(550, 508), clump=STAND),
        Layer("spruce", 8, (0.8, 1.2), solid=True, x_ramp=(690, 740), clump=STAND),
        Layer("spruce", 4, (0.85, 1.2), solid=True, seed=26, keep=0.4, clump=STAND),
        Layer("litter", 6, (1.2, 2.0), spacing=1.0, seed=25, keep=0.45),
    ),
    "Z04": (
        Layer("spruce", 9, (0.8, 1.15), power=0.7, solid=True, veteran=(0.08, 1.3), clump=STAND),
        Layer("pine", 5, (0.85, 1.2), solid=True, x_ramp=(810, 856), clump=STAND),
        Layer("rock", 4, (0.5, 0.9), solid=True, x_ramp=(820, 856)),
        Layer("birch", 4, (0.7, 1.1), solid=True, x_ramp=(790, 746), clump=STAND),
        Layer("nettle", 10, (0.9, 1.5), spacing=1.2, seed=31, keep=0.4, x_ramp=(780, 746)),
        Layer("hummock", 9, (0.8, 1.6), spacing=1.8, seed=32, keep=0.4),
        Layer("bracket", 3, (0.8, 1.4), spacing=3.0),
        Layer("litter", 8, (1.2, 2.0), spacing=1.0, seed=33, keep=0.4),
        Layer("log", 1, (1.2, 2.6), solid=True, spacing=7.0),
        Layer("sedge", 120, (0.9, 1.5), spacing=0.9, region=FEN, in_ring=True),
        Layer("horsetail", 40, (1.0, 1.8), spacing=1.2, region=FEN, in_ring=True),
        Layer("cattail", 20, (1.0, 1.8), spacing=1.5, region=FEN, in_ring=True),
        Layer("hummock", 30, (0.6, 1.0), spacing=2.0, region=FEN, in_ring=True),
        Layer("spruce", 4, (0.2, 0.4), solid=True, seed=34, keep=0.5),
        Layer("bilberry", 8, (0.8, 1.5), spacing=1.4, seed=35, keep=0.45),
        Layer("bracken", 5, (0.8, 1.5), spacing=1.5, seed=36, keep=0.5),
    ),
    "Z05": (
        Layer("pine", 3, (0.8, 1.2), solid=True, seed=41, keep=0.45, clump=STAND),
        Layer("pine", 3, (0.7, 0.95), solid=True, cliff=(0, 30), clump=STAND),
        Layer("lichenrock", 6, (0.5, 1.3), solid=True, seed=42, keep=0.35, cliff=(0, 45)),
        Layer("rock", 12, (0.4, 0.95), solid=True, cliff=(0, 55)),
        Layer("bilberry", 4, (0.6, 1.0), spacing=1.4, cliff=(5, 40)),
        Layer("litter", 3, (1.2, 2.0), spacing=1.0),
        Layer("spruce", 6, (0.8, 1.2), solid=True, x_ramp=(940, 904), clump=STAND),
        Layer("shrub", 2, (1.4, 2.2), spacing=3.0, seed=43, keep=0.5, cliff=(10, 60)),
    ),
    "Z06": (
        Layer("pine", 1.4, (0.8, 1.2), solid=True, veteran=(0.05, 1.3), clump=STAND),
        Layer("shrub", 5, (1.4, 2.4), spacing=3.0, seed=51, keep=0.4),
        Layer("hummock", 10, (0.5, 1.2), spacing=1.6, seed=52, keep=0.35),
        Layer("lichenrock", 3, (0.6, 1.2), solid=True),
        Layer("bracken", 4, (0.8, 1.5), spacing=1.5, seed=53, keep=0.4),
        Layer("rock", 3, (0.5, 0.95), solid=True),
        Layer("litter", 3, (1.2, 2.0), spacing=1.0),
    ),
}

LINES = (
    ("Z01", "wall", ((34, 198), (70, 201), (104, 205), (136, 207)), 4.0, 1.0, 0.15),
    ("Z01", "fence", ((12, 207), (48, 207)), 4.2, 1.0, 0.25),
    ("Z03", "wall", ((540, 130), (570, 128), (592, 127)), 4.0, 0.6, 0.3),
    ("Z03", "wall", ((708, 112), (716, 128), (724, 142)), 4.0, 0.6, 0.3),
)
FIXED = (
    ("Z01", "woodpile", (16, 247), 90, 1.0),
    ("Z01", "rootplate", (92, 250), 20, 1.0),
    ("Z01", "log", (97, 246), 70, 1.6),
)
LINE_ROAD_CLEAR = 3.5
LOG_RIVER = (0.5, 2.0)
LOG_COUNT = 7
LOG_STEP = 8
LOG_SCALE = (1.0, 1.6)
LOG_RANGE = (290.0, 440.0)


def reserved(p):
    return any(math.dist(p, c) < r for c, r in RESERVED)


def ramp(x, x0, x1):
    return max(0.0, min(1.0, (x - x0) / (x1 - x0)))


def radius(kind, scale):
    if kind in MODEL_KINDS or kind not in RADIUS:
        return RADIUS.get(kind, 0.0)
    return RADIUS[kind] * min(SCALE_CEIL, max(SCALE_FLOOR, scale))


def in_rect(p, rect, margin=3.0):
    return rect[0] - margin <= p[0] <= rect[2] + margin and rect[1] - margin <= p[1] <= rect[3] + margin


def rect_dist(p, rect):
    dx = max(rect[0] - p[0], 0.0, p[0] - rect[2])
    dy = max(rect[1] - p[1], 0.0, p[1] - rect[3])
    return math.hypot(dx, dy)


class Grid:
    def __init__(self):
        self.cells = {}

    def add(self, p, r):
        self.cells.setdefault((int(p[0] // GRID_CELL), int(p[1] // GRID_CELL)), []).append((p, r))

    def blocked(self, p, r, factor, floor=0.0):
        cx, cy = int(p[0] // GRID_CELL), int(p[1] // GRID_CELL)
        reach = int(max((r + max(RADIUS.values())) * factor, floor) // GRID_CELL) + 1
        return any(math.dist(p, q) < max((r + rq) * factor, floor) for dx in range(-reach, reach + 1) for dy in range(-reach, reach + 1) for q, rq in self.cells.get((cx + dx, cy + dy), ()))


class Context:
    def __init__(self, scene):
        features = scene["features"]
        self.zones = {z["id"]: [tuple(p) for p in z["outline"]] for z in scene["zones"]}
        self.roads = [f["path"] for f in features if f["type"] == "path"]
        stream = next(f for f in features if f["type"] == "stream")
        self.river, self.half = stream["path"], stream["width"] / 2
        self.cliffs = [f["path"] for f in features if f["type"] == "cliff"]
        self.markers = [tuple(f["centre"]) for f in features if f["type"] in MARKER_TYPES and "centre" in f]
        self.clears = [(tuple(f["centre"]), f["clear"]) for f in features if f["type"] == "marker" and "clear" in f]

    def road(self, p):
        return min(path_dist(p, r) for r in self.roads)

    def water(self, p):
        return max(0.0, path_dist(p, self.river) - self.half)

    def cliff(self, p):
        return min(path_dist(p, c) for c in self.cliffs)

    def hub(self, p):
        return min(rect_dist(p, RUIN), math.dist(p, WELL) - 3.0)


def blocked_site(ctx, p, layer, r):
    if math.dist(p, HAND) < HAND_CLEAR or (math.dist(p, RING) < RING_CLEAR and not layer.in_ring):
        return True
    if any(in_rect(p, rect) for rect in RECTS) or math.dist(p, WELL) < WELL_CLEAR:
        return True
    if layer.solid and (math.dist(p, ARENA) < ARENA_CLEAR or any(math.dist(p, c) < clear for c, clear in ctx.clears)):
        return True
    if layer.solid and not layer.in_gap and reserved(p):
        return True
    return any(math.dist(p, m) < MARKER_CLEAR[layer.solid] for m in ctx.markers)


def accepts(ctx, layer, p, rng):
    if layer.keep and clump_noise((p[0] + layer.seed * 37.1, p[1] - layer.seed * 53.3)) < layer.keep:
        return False
    if layer.x_ramp and rng.random() > ramp(p[0], *layer.x_ramp):
        return False
    if layer.wet and not layer.wet[0] <= ctx.water(p) <= layer.wet[1]:
        return False
    if layer.cliff and not layer.cliff[0] <= ctx.cliff(p) <= layer.cliff[1]:
        return False
    return not (layer.bare and rng.random() > ramp(ctx.hub(p), BARE_NEAR, BARE_NEAR + BARE_SPAN))


def pick_scale(layer, rng):
    if layer.veteran and rng.random() < layer.veteran[0]:
        return layer.veteran[1]
    lo, hi = layer.scale
    return round(lo + (hi - lo) * rng.random() ** layer.power, 2)


def sample_box(ctx, zone, layer):
    outline = ctx.zones[zone]
    if layer.region:
        cx, cy, _, rmax = layer.region
        return cx - rmax, cx + rmax, cy - rmax, cy + rmax
    xs, ys = [q[0] for q in outline], [q[1] for q in outline]
    return min(xs), max(xs), min(ys), max(ys)


def layer_area(ctx, zone, layer):
    if layer.region:
        _, _, rmin, rmax = layer.region
        return math.pi * (rmax * rmax - rmin * rmin)
    return poly_area(ctx.zones[zone])


def ramp_share(ctx, zone, layer):
    if not layer.x_ramp:
        return 1.0
    rng = random.Random(layer.seed)
    x0, x1, y0, y1 = sample_box(ctx, zone, layer)
    points = [p for p in ((rng.uniform(x0, x1), rng.uniform(y0, y1)) for _ in range(RAMP_SAMPLES)) if inside(p, ctx.zones[zone])]
    return sum(ramp(p[0], *layer.x_ramp) for p in points) / max(1, len(points))


def grow_stands(layer, root, rng, solids, admit):
    stems = []
    for _ in range(rng.randint(*layer.clump) - 1):
        for _ in range(CLUMP_TRIES):
            ang, reach = rng.uniform(0, math.tau), rng.uniform(*CLUMP_REACH)
            p = (round(root["at"][0] + math.cos(ang) * reach, 1), round(root["at"][1] + math.sin(ang) * reach, 1))
            span = SAPLING_SCALE if rng.random() < SAPLING_SHARE else COMPANION_SCALE
            scale = round(root["scale"] * rng.uniform(*span), 2)
            r = radius(layer.kind, scale)
            if not admit(p, r) or solids.blocked(p, r, CLUMP_OVERLAP, CLUMP_MIN_STEM):
                continue
            solids.add(p, r)
            stems.append(dict(root, at=list(p), yaw=rng.randrange(360), scale=scale))
            break
    return stems


def zone_admit(ctx, zone, layer, rng):
    outline = ctx.zones[zone]

    def admit(p, r):
        if not inside(p, outline) or edge_dist(p, outline) < EDGE_INSET or ctx.road(p) < ROAD_CLEAR[True]:
            return False
        return not blocked_site(ctx, p, layer, r) and accepts(ctx, layer, p, rng)

    return admit


def place_layer(ctx, zone, layer, rng, solids):
    outline = ctx.zones[zone]
    x0, x1, y0, y1 = sample_box(ctx, zone, layer)
    target = round(layer.density * layer_area(ctx, zone, layer) / 1000 * ramp_share(ctx, zone, layer))
    own = Grid()
    placed = []
    for _ in range(target * TRIES_PER_TARGET):
        if len(placed) >= target:
            break
        p = (round(rng.uniform(x0, x1), 1), round(rng.uniform(y0, y1), 1))
        if layer.region and not layer.region[2] <= math.dist(p, layer.region[:2]) <= layer.region[3]:
            continue
        if not inside(p, outline) or edge_dist(p, outline) < EDGE_INSET or ctx.road(p) < ROAD_CLEAR[layer.solid]:
            continue
        scale = pick_scale(layer, rng)
        r = radius(layer.kind, scale)
        if blocked_site(ctx, p, layer, r) or not accepts(ctx, layer, p, rng):
            continue
        if layer.solid and solids.blocked(p, r, OVERLAP):
            continue
        if layer.clump and own.blocked(p, CLUMP_GAP / 2, 1.0):
            continue
        if not layer.solid and own.blocked(p, layer.spacing / 2, 1.0):
            continue
        (solids if layer.solid else own).add(p, r if layer.solid else layer.spacing / 2)
        if layer.clump:
            own.add(p, CLUMP_GAP / 2)
        root = {"zone": zone, "kind": layer.kind, "at": list(p), "yaw": rng.randrange(360), "scale": scale}
        placed.append(root)
        if layer.clump:
            placed += grow_stands(layer, root, rng, solids, zone_admit(ctx, zone, layer, rng))
    return placed


def zone_gap(ctx, p):
    if any(inside(p, outline) for outline in ctx.zones.values()):
        return 0.0
    return min(edge_dist(p, outline) for outline in ctx.zones.values())


def place_skyline(ctx, rng, solids):
    xs = [q[0] for outline in ctx.zones.values() for q in outline]
    ys = [q[1] for outline in ctx.zones.values() for q in outline]
    box = (min(xs) - SKY_BAND[1], max(xs) + SKY_BAND[1], min(ys) - SKY_BAND[1], max(ys) + SKY_BAND[1])

    def admit(p, r):
        return SKY_BAND[0] <= zone_gap(ctx, p) <= SKY_BAND[1]

    seeds = Grid()
    placed = []
    for _ in range(SKY_STEMS * SKY_TRIES):
        if len(placed) >= SKY_STEMS:
            break
        p = (round(rng.uniform(box[0], box[1]), 1), round(rng.uniform(box[2], box[3]), 1))
        if clump_noise((p[0] * SKY_GLADE_FREQ, p[1] * SKY_GLADE_FREQ)) < SKY_GLADE_FLOOR:
            continue
        kind = "pine" if rng.random() < SKY_PINE_SHARE else "spruce"
        scale = round(rng.uniform(*SKY_SCALE[kind]), 2)
        r = radius(kind, scale)
        if not admit(p, r) or solids.blocked(p, r, OVERLAP) or seeds.blocked(p, CLUMP_GAP / 2, 1.0):
            continue
        solids.add(p, r)
        seeds.add(p, CLUMP_GAP / 2)
        root = {"zone": min(ctx.zones, key=lambda z: edge_dist(p, ctx.zones[z])), "kind": kind, "at": list(p), "yaw": rng.randrange(360), "scale": scale, "sky": 1}
        placed.append(root)
        placed += grow_stands(Layer(kind, 0, (0, 0), solid=True, clump=STAND), root, rng, solids, admit)
    return placed


def place_lines(ctx, rng, solids):
    out = []
    for zone, kind, points, step, scale, skip in LINES:
        for a, b in zip(points, points[1:]):
            length = math.dist(a, b)
            yaw = round(math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) % 360)
            for i in range(int(length // step)):
                t = (i + 0.5) * step / length
                p = (round(a[0] + (b[0] - a[0]) * t, 1), round(a[1] + (b[1] - a[1]) * t, 1))
                if rng.random() < skip or not inside(p, ctx.zones[zone]) or ctx.road(p) < LINE_ROAD_CLEAR or math.dist(p, HAND) < HAND_CLEAR:
                    continue
                if any(math.dist(p, m) < MARKER_CLEAR[False] for m in ctx.markers):
                    continue
                solids.add(p, radius(kind, scale))
                out.append({"zone": zone, "kind": kind, "at": list(p), "yaw": yaw, "scale": round(scale * rng.uniform(0.9, 1.1), 2)})
    return out


def place_drift(ctx, rng, solids):
    out = []
    river = ctx.river
    for a, b in zip(river, river[1:]):
        length = math.dist(a, b)
        nx, ny = (b[1] - a[1]) / length, (a[0] - b[0]) / length
        yaw = round((math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) + 90) % 360)
        for i in range(int(length // LOG_STEP)):
            if len(out) >= LOG_COUNT:
                return out
            t = (i + rng.random()) * LOG_STEP / length
            offset = (ctx.half + rng.uniform(*LOG_RIVER)) * rng.choice((-1, 1))
            p = (round(a[0] + (b[0] - a[0]) * t + nx * offset, 1), round(a[1] + (b[1] - a[1]) * t + ny * offset, 1))
            if not LOG_RANGE[0] <= p[0] <= LOG_RANGE[1] or not inside(p, ctx.zones[RIVER_ZONE]) or edge_dist(p, ctx.zones[RIVER_ZONE]) < EDGE_INSET + 4 or ctx.road(p) < ROAD_CLEAR[True]:
                continue
            out.append({"zone": RIVER_ZONE, "kind": "log", "at": list(p), "yaw": yaw, "scale": round(rng.uniform(*LOG_SCALE), 2)})
    return out


def place(scene, existing, scatter, origin):
    ctx = Context(scene)
    solids = Grid()
    for p in existing:
        solids.add(tuple(p["at"]), radius(p["kind"], p["scale"]))
    for s in scatter:
        if s["kind"] in MODEL_KINDS:
            solids.add((s["position"][0], origin - s["position"][2]), radius(s["kind"], s.get("scale", 1.0)))
    rng = random.Random(SEED)
    props = [{"zone": z, "kind": k, "at": list(at), "yaw": yaw, "scale": scale} for z, k, at, yaw, scale in FIXED]
    props += place_lines(ctx, rng, solids) + place_drift(ctx, rng, solids)
    props += place_skyline(ctx, rng, solids)
    for zone, layers in LAYERS.items():
        for layer in layers:
            props += place_layer(ctx, zone, layer, rng, solids)
    return props
