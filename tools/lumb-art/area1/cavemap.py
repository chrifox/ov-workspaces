import math
import re

REPO = "B:/Users/confo/repos/lumb"
MAP_CS = REPO + "/Assets/Game/Regions/Hollow/Area1/Area1Map.cs"
DATA_CS = REPO + "/Assets/Game/Regions/Hollow/Area1/Area1Data.cs"

ZONE_INDEX = {"BlackLake": 0, "SpiderNest": 1, "Crossroads": 2, "GateCavern": 3}


def num(text):
    return float(text.rstrip("f"))


def const(src, name):
    m = re.search(r"const float %s = ([-\d.]+)f;" % name, src)
    return float(m.group(1))


def vec_field(src, name):
    m = re.search(r"%s = new Vector2\(([-\d.]+)f, ([-\d.]+)f\)" % name, src)
    return (float(m.group(1)), float(m.group(2)))


def index(text):
    return ZONE_INDEX[text] if text in ZONE_INDEX else int(text)


class Zone:
    def __init__(self, zid, name, major, elevation, ceiling, outline):
        self.id = zid
        self.name = name
        self.major = major
        self.elevation = elevation
        self.ceiling = ceiling
        self.outline = outline
        n = len(outline)
        self.centre = (sum(p[0] for p in outline) / n, sum(p[1] for p in outline) / n)


class Link:
    def __init__(self, frm, to, a, b, width):
        self.frm = frm
        self.to = to
        self.a = a
        self.b = b
        self.width = width


class Layout:
    pass


def load():
    src = open(MAP_CS, encoding="utf-8").read()
    data = open(DATA_CS, encoding="utf-8").read()
    lay = Layout()
    lay.z_offset = const(data, "ZOffset")
    lay.map_height = const(src, "MapHeight")
    lay.door_width = const(src, "DoorWidth")
    lay.lake_ramp_width = const(src, "LakeRampWidth")
    lay.corridor = const(src, "CorridorHeight")
    lay.well_radius = const(src, "WellRadius")
    lay.shaft_height = const(src, "ShaftHeight")
    lay.surface_below = const(src, "LakeSurfaceBelowShore")
    lay.lake_depth = const(src, "LakeDepth")
    lay.exit_elevation = const(src, "ExitElevation")
    lay.lake_centre = vec_field(src, "LakeCentre")
    lay.lake_radii = vec_field(src, "LakeRadii")
    ceilings = {n: const(src, n) for n in ("MajorCeiling", "LakeCeiling", "MinorCeiling")}
    lay.zones = []
    for m in re.finditer(r'Z\("(\w+)", "([^"]+)", (true|false), ([-\d.]+)f, (\w+), ([^)]*)\)', src):
        nums = [num(t.strip()) for t in m.group(6).split(",")]
        outline = [(nums[i], nums[i + 1]) for i in range(0, len(nums), 2)]
        lay.zones.append(Zone(m.group(1), m.group(2), m.group(3) == "true", float(m.group(4)), ceilings[m.group(5)], outline))
    vec = r"new Vector2\(([-\d.]+)f, ([-\d.]+)f\)"
    lay.links = []
    for m in re.finditer(r"new Area1Link\((\w+), (\w+), %s, %s, (\w+)\)" % (vec, vec), src):
        width = lay.lake_ramp_width if m.group(7) == "LakeRampWidth" else lay.door_width
        lay.links.append(Link(index(m.group(1)), index(m.group(2)), (float(m.group(3)), float(m.group(4))), (float(m.group(5)), float(m.group(6))), width))
    m = re.search(r"ExitRamp = new Area1Link\((\w+), -1, %s, %s, (\w+)\)" % (vec, vec), src)
    lay.exit = Link(index(m.group(1)), -1, (float(m.group(2)), float(m.group(3))), (float(m.group(4)), float(m.group(5))), lay.door_width)
    cover = src[src.index("Vector2[] Cover"):src.index("Area1Pov[] Povs")]
    lay.cover = [(float(a), float(b)) for a, b in re.findall(vec, cover)]
    lay.povs = []
    for m in re.finditer(r'new Area1Pov\("(\w+)", %s, %s\)' % (vec, vec), src):
        lay.povs.append((m.group(1), (float(m.group(2)), float(m.group(3))), (float(m.group(4)), float(m.group(5)))))
    assert len(lay.zones) == 12 and len(lay.links) == 11 and len(lay.cover) == 17 and len(lay.povs) == 16
    return lay


def inside(p, poly):
    c = False
    for i in range(len(poly)):
        a = poly[i]
        b = poly[i - 1]
        if (a[1] > p[1]) != (b[1] > p[1]) and p[0] < (b[0] - a[0]) * (p[1] - a[1]) / (b[1] - a[1]) + a[0]:
            c = not c
    return c


def ray_hit(c, d, poly):
    best = None
    n = len(poly)
    for i in range(n):
        a = poly[i]
        b = poly[(i + 1) % n]
        ex, ey = b[0] - a[0], b[1] - a[1]
        den = d[0] * ey - d[1] * ex
        if abs(den) < 1e-9:
            continue
        t = ((a[0] - c[0]) * ey - (a[1] - c[1]) * ex) / den
        u = ((a[0] - c[0]) * d[1] - (a[1] - c[1]) * d[0]) / den
        if t > 0 and -1e-7 <= u <= 1 + 1e-7 and (best is None or t < best):
            best = t
    return best


def zone_at(lay, p):
    for i, z in enumerate(lay.zones):
        if inside(p, z.outline):
            return i
    return -1


def smooth(a, b, x):
    t = max(0.0, min(1.0, (x - a) / (b - a)))
    return t * t * (3 - 2 * t)
