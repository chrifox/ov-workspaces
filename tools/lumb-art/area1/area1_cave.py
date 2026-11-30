import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import bpy
import cavemap as cm
import common
import kit as kitlib
import ucommon
from mathutils import Vector
from ucommon import Mesh, blob, export_fbx, fbm, norm, ridged, smooth, spike, to_blender, tube

ucommon.SEED = 7

SEED = 7
SPACING = 2.5
WALL_SPACING = 1.5
FINE_WALL_SPACING = 0.8
KIT_ZONES = {0}
KIT = None
SIDES = 7
EYE = 1.7
RNG = random.Random(SEED)
LAY = cm.load()
ZOFF = LAY.z_offset + LAY.map_height

COLORS = {
    "Rock": ((0.07, 0.09, 0.10, 1), 0.85),
    "Floor": ((0.05, 0.07, 0.08, 1), 0.3),
    "Moss": ((0.10, 0.17, 0.06, 1), 0.9),
    "Web": ((0.55, 0.62, 0.66, 1), 0.5),
}


def U(mx, my, h):
    return (mx, h, ZOFF - my)


def polygon_area(poly):
    return abs(sum(poly[i][0] * poly[(i + 1) % len(poly)][1] - poly[(i + 1) % len(poly)][0] * poly[i][1] for i in range(len(poly)))) / 2


class ZoneGeom:
    def __init__(self, index):
        self.i = index
        self.spacing = FINE_WALL_SPACING if index in KIT_ZONES else WALL_SPACING
        self.z = LAY.zones[index]
        self.c = self.z.centre
        self.E = self.z.elevation
        self.C = self.z.ceiling
        self.H = LAY.corridor
        self.doors = []
        for l in LAY.links + [LAY.exit]:
            if l.frm == index:
                self.doors.append((l.a, l.width * 0.5))
            if l.to == index:
                self.doors.append((l.b, l.width * 0.5))

    def radius(self, d):
        return cm.ray_hit(self.c, d, self.z.outline)

    def star(self, p):
        d = (p[0] - self.c[0], p[1] - self.c[1])
        n = math.hypot(*d)
        if n < 1e-6:
            return 0.0
        return min(1.0, n / self.radius((d[0] / n, d[1] / n)))

    def damp(self, p):
        best = 1e9
        for q, hw in self.doors:
            best = min(best, math.hypot(p[0] - q[0], p[1] - q[1]) - hw)
        return smooth(0.0, 4.0, best)

    def floor_h(self, p):
        s = self.star(p)
        return self.E - 0.2 * max(0.0, fbm(p[0] * 0.15, p[1] * 0.15, 1.0)) * (1 - smooth(0.7, 1.0, s))

    def ceil_h(self, p):
        s = self.star(p)
        dome = 0.25 * self.C * (1 - s * s) + (3.0 * max(0.0, fbm(p[0] * 0.18, p[1] * 0.18, 5.0)) + 3.0 * ridged(p[0] * 0.3, p[1] * 0.3, 8.0)) * (1 - s * s)
        return self.E + self.C + dome

    def wall_pt(self, p, h):
        d = norm((p[0] - self.c[0], p[1] - self.c[1]))
        macro = 4.0 * max(0.0, fbm(p[0] * 0.06, p[1] * 0.06, h * 0.05 + 3))
        strata = 1.8 * max(0.0, math.sin(h * 0.85 + 3.0 * fbm(p[0] * 0.08, p[1] * 0.08, 1.0))) ** 3
        cracks = 1.4 * ridged(p[0] * 0.35, p[1] * 0.35, h * 0.06)
        fine = 0.5 * fbm(p[0] * 0.8, p[1] * 0.8, h * 0.35)
        bulge = 1.0 + 1.2 * smooth(self.C * 0.45, self.C, h)
        amp = max(0.0, (0.6 + macro + strata + cracks + fine) * bulge) * smooth(0.0, 5.0, h) * self.damp(p)
        return (p[0] + d[0] * amp, p[1] + d[1] * amp)

    def boundary(self):
        pts, door = [], []
        poly = self.z.outline
        for e in range(len(poly)):
            a, b = poly[e], poly[(e + 1) % len(poly)]
            length = math.hypot(b[0] - a[0], b[1] - a[1])
            tx, ty = (b[0] - a[0]) / length, (b[1] - a[1]) / length
            spans = []
            for q, hw in self.doors:
                u = (q[0] - a[0]) * tx + (q[1] - a[1]) * ty
                off = abs((q[0] - a[0]) * ty - (q[1] - a[1]) * tx)
                if -0.1 <= u <= length + 0.1 and off < 0.6:
                    spans.append((max(0.0, u - hw), min(length, u + hw)))
            cuts = sorted({0.0, length} | {x for s in spans for x in s})
            for u0, u1 in zip(cuts, cuts[1:]):
                mid = (u0 + u1) / 2
                is_door = any(s[0] <= mid <= s[1] for s in spans)
                n = max(1, math.ceil((u1 - u0) / self.spacing))
                for k in range(n):
                    u = u0 + (u1 - u0) * k / n
                    pts.append((a[0] + tx * u, a[1] + ty * u))
                    door.append(is_door)
        return pts, door

    def rows(self):
        rs = {-1.0, 0.0, self.H, self.C}
        h = self.spacing
        while h < self.C - 1:
            rs.add(round(h, 3))
            h += self.spacing
        return sorted(rs)

    def random_inside(self, margin=0.0):
        xs = [p[0] for p in self.z.outline]
        ys = [p[1] for p in self.z.outline]
        for _ in range(200):
            p = (RNG.uniform(min(xs), max(xs)), RNG.uniform(min(ys), max(ys)))
            if cm.inside(p, self.z.outline) and self.star(p) <= 1 - margin:
                return p
        return self.c

    def near_door(self, p, extra):
        return any(math.hypot(p[0] - q[0], p[1] - q[1]) < hw + extra for q, hw in self.doors)


def build_zone(g, out):
    fl, rk, ms, wb = Mesh(), Mesh(), Mesh(), Mesh()
    pts, door = g.boundary()
    n = len(pts)
    rows = g.rows()
    lake = g.i == 0
    lc = LAY.lake_centre

    wall = []
    for h in rows:
        ring = []
        for p in pts:
            q = g.wall_pt(p, h)
            ring.append(rk.add(U(q[0], q[1], g.E + h)))
        wall.append(ring)
    for i in range(len(rows) - 1):
        for j in range(n):
            if door[j] and rows[i] >= 0 and rows[i + 1] <= g.H + 1e-6:
                continue
            j2 = (j + 1) % n
            rk.quad(wall[i][j], wall[i][j2], wall[i + 1][j2], wall[i + 1][j])
    top = wall[-1]
    topp = [g.wall_pt(p, g.C) for p in pts]

    if lake:
        build_lake_floor(g, fl, pts)
        build_lake_ceiling(g, rk, top, topp)
    else:
        maxr = max(math.hypot(p[0] - g.c[0], p[1] - g.c[1]) for p in pts)
        steps = max(2, math.ceil(maxr / SPACING))
        centre = fl.add(U(g.c[0], g.c[1], g.floor_h(g.c)))
        rings = []
        for k in range(1, steps + 1):
            s = k / steps
            ring = []
            for p in pts:
                q = (g.c[0] + (p[0] - g.c[0]) * s, g.c[1] + (p[1] - g.c[1]) * s)
                ring.append(fl.add(U(q[0], q[1], g.floor_h(q) if k < steps else g.E)))
            rings.append(ring)
        for j in range(n):
            fl.tri(centre, rings[0][(j + 1) % n], rings[0][j])
        fl.rings(rings)
        cring = [top]
        crings = []
        for k in range(steps - 1, 0, -1):
            s = k / steps
            ring = []
            for q in topp:
                p = (g.c[0] + (q[0] - g.c[0]) * s, g.c[1] + (q[1] - g.c[1]) * s)
                ring.append(rk.add(U(p[0], p[1], g.ceil_h(p))))
            crings.append(ring)
        apex = rk.add(U(g.c[0], g.c[1], g.ceil_h(g.c)))
        rk.rings([top] + crings)
        last = crings[-1] if crings else top
        for j in range(n):
            rk.tri(last[j], last[(j + 1) % n], apex)

    scatter_zone(g, rk, ms, wb, pts, door)
    if g.i in KIT_ZONES:
        scatter_kit(g, pts, door, out)
    out.append((fl.to_object("Floor_" + g.z.id), "Floor"))
    out.append((rk.to_object("Rock_" + g.z.id), "Rock"))
    if ms.v:
        out.append((ms.to_object("Moss_" + g.z.id), "Moss"))
    if wb.v:
        out.append((wb.to_object("Web_" + g.z.id), "Web"))


def lake_dir_point(p, centre, radius):
    d = norm((p[0] - centre[0], p[1] - centre[1]))
    return (centre[0] + d[0] * radius, centre[1] + d[1] * radius), d


def ellipse_radius(d):
    rx, ry = LAY.lake_radii
    return 1.0 / math.sqrt((d[0] / rx) ** 2 + (d[1] / ry) ** 2)


def build_lake_floor(g, fl, pts):
    lc = LAY.lake_centre
    n = len(pts)
    shore = g.E
    water = g.E - LAY.surface_below
    bed = water - LAY.lake_depth
    inner = []
    for p in pts:
        d = norm((p[0] - lc[0], p[1] - lc[1]))
        r = ellipse_radius(d)
        inner.append((lc[0] + d[0] * r, lc[1] + d[1] * r))
    steps = max(2, math.ceil(max(math.hypot(p[0] - q[0], p[1] - q[1]) for p, q in zip(pts, inner)) / SPACING))
    rings = []
    for k in range(steps + 1):
        s = 1 - k / steps
        ring = []
        for p, q in zip(pts, inner):
            x, y = q[0] + (p[0] - q[0]) * s, q[1] + (p[1] - q[1]) * s
            drop = 0.2 * max(0.0, fbm(x * 0.15, y * 0.15, 1.0)) * (1 - smooth(0.7, 1.0, s)) * (1 if s < 0.999 else 0)
            ring.append(fl.add(U(x, y, shore - drop)))
        rings.append(ring)
    fl.rings(rings)
    bank = [rings[-1]]
    for depth in (water, bed):
        ring = []
        for q in inner:
            ring.append(fl.add(U(q[0], q[1], depth - (0.15 * max(0.0, fbm(q[0] * 0.3, q[1] * 0.3, 9.0)) if depth == bed else 0))))
        bank.append(ring)
    fl.rings(bank)
    centre = fl.add(U(lc[0], lc[1], bed))
    for j in range(n):
        fl.tri(bank[-1][j], bank[-1][(j + 1) % n], centre)


def build_lake_ceiling(g, rk, top, topp):
    lc = LAY.lake_centre
    n = len(top)
    hole = []
    for q in topp:
        d = norm((q[0] - lc[0], q[1] - lc[1]))
        r = LAY.well_radius * (1 + 0.12 * fbm(d[0] * 3, d[1] * 3, 2.0))
        p = (lc[0] + d[0] * r, lc[1] + d[1] * r)
        hole.append(rk.add(U(p[0], p[1], g.ceil_h(p))))
    far = max(math.hypot(q[0] - lc[0], q[1] - lc[1]) for q in topp)
    steps = max(2, math.ceil(far / SPACING))
    rings = [hole]
    for k in range(1, steps):
        s = k / steps
        ring = []
        for q, hp in zip(topp, hole):
            d = norm((q[0] - lc[0], q[1] - lc[1]))
            r = LAY.well_radius + (math.hypot(q[0] - lc[0], q[1] - lc[1]) - LAY.well_radius) * s
            p = (lc[0] + d[0] * r, lc[1] + d[1] * r)
            ring.append(rk.add(U(p[0], p[1], g.ceil_h(p))))
        rings.append(ring)
    rings.append(top)
    rk.rings(rings)
    base = rk.v[hole[0]][1]
    shaft = [hole]
    top_y = g.E + g.C + LAY.shaft_height
    y = base
    while y < top_y:
        y = min(top_y, y + SPACING)
        ring = []
        for hv in hole:
            u = rk.v[hv]
            d = norm((u[0] - lc[0], ZOFF - u[2] - lc[1]))
            r = math.hypot(u[0] - lc[0], ZOFF - u[2] - lc[1]) + 0.5 * fbm(u[0] * 0.4, y * 0.3, u[2] * 0.4)
            ring.append(rk.add((lc[0] + d[0] * r, y, ZOFF - (lc[1] + d[1] * r))))
        shaft.append(ring)
    rk.rings(shaft)


def scatter_zone(g, rk, ms, wb, pts, door):
    area = polygon_area(g.z.outline)
    lake = g.i == 0
    kit_zone = g.i in KIT_ZONES
    for _ in range(0 if kit_zone else int(area / 12)):
        p = g.random_inside(0.0)
        if lake and math.hypot(p[0] - LAY.lake_centre[0], p[1] - LAY.lake_centre[1]) < LAY.well_radius + 2:
            continue
        top = g.ceil_h(p)
        size = RNG.choice((0.4, 0.7, 1.0, 1.6))
        length = min(RNG.uniform(1.5, 6.5) * size * 1.5, top - g.E - 7.0)
        spike(rk, U(p[0], p[1], top + 0.4), length, RNG.uniform(0.3, 1.1) * (0.5 + size * 0.5), -1, RNG.uniform(-0.4, 0.4))
    n = len(pts)
    for _ in range(0 if kit_zone else int(area / 25)):
        j = RNG.randrange(n)
        if door[j] or g.near_door(pts[j], 3):
            continue
        q = g.wall_pt(pts[j], g.C)
        top = g.ceil_h(q)
        for _k in range(RNG.randint(3, 6)):
            x, y = q[0] + RNG.uniform(-1.5, 1.5), q[1] + RNG.uniform(-1.5, 1.5)
            length = min(RNG.uniform(3.0, 11.0), top - g.E - 7.0)
            spike(rk, U(x, y, top + 0.4), length, RNG.uniform(0.15, 0.7), -1, RNG.uniform(-0.5, 0.5))
    for _ in range(0 if kit_zone else int(area / 90)):
        j = RNG.randrange(n)
        if door[j] or g.near_door(pts[j], 4):
            continue
        o = norm((pts[j][0] - g.c[0], pts[j][1] - g.c[1]))
        for _k in range(RNG.randint(2, 5)):
            p = (pts[j][0] + o[0] * RNG.uniform(0, 1.5) + RNG.uniform(-2, 2), pts[j][1] + o[1] * RNG.uniform(0, 1.5) + RNG.uniform(-2, 2))
            spike(rk, U(p[0], p[1], g.E - 0.3), RNG.uniform(1.5, 5), RNG.uniform(0.4, 1.2), 1, RNG.uniform(-0.3, 0.3))
    for _ in range(0 if kit_zone else int(area / 70)):
        j = RNG.randrange(n)
        if door[j] or g.near_door(pts[j], 3):
            continue
        r = RNG.uniform(0.5, 1.9)
        o = norm((pts[j][0] - g.c[0], pts[j][1] - g.c[1]))
        c = (pts[j][0] + o[0] * r * 0.5, pts[j][1] + o[1] * r * 0.5)
        blob(rk, U(c[0], c[1], g.E + r * 0.3), r, r * 0.8, r * RNG.uniform(0.8, 1.3), RNG.uniform(0, 3))
    for _ in range(int(area / (25 if lake else 60))):
        j = RNG.randrange(n)
        if door[j] or g.near_door(pts[j], 3):
            continue
        t = RNG.uniform(0.0, 0.12)
        p = (pts[j][0] + (g.c[0] - pts[j][0]) * t, pts[j][1] + (g.c[1] - pts[j][1]) * t)
        r = RNG.uniform(0.6, 2.4)
        blob(ms, U(p[0], p[1], g.floor_h(p) + 0.04), r, 0.07, r, RNG.uniform(0, 3))
    if lake:
        lc = LAY.lake_centre
        for _ in range(26):
            a = RNG.uniform(0, 2 * math.pi)
            d = (math.cos(a), math.sin(a))
            r = ellipse_radius(d) * RNG.uniform(1.05, 1.5)
            p = (lc[0] + d[0] * r, lc[1] + d[1] * r)
            if not cm.inside(p, g.z.outline) or g.near_door(p, 4):
                continue
            s = RNG.uniform(1.0, 2.6)
            blob(rk, U(p[0], p[1], g.E + 0.02), s, 0.12, s * RNG.uniform(0.6, 1.2), RNG.uniform(0, 3))
    for q in LAY.cover:
        if cm.zone_at(LAY, q) == g.i:
            column(g, rk, wb, q)
    webs = 4 if g.z.id == "Z02" else 2
    for _ in range(int(area / 250) * webs + webs):
        j = RNG.randrange(n)
        if door[j] or g.near_door(pts[j], 5):
            continue
        web_fan(g, wb, pts[j])


def scatter_kit(g, pts, door, out):
    area = polygon_area(g.z.outline)
    n = len(pts)
    lc = LAY.lake_centre
    placed = []

    def put(piece, p, y, yaw, scale, tilt=0.0):
        placed.append((KIT.place(piece, RNG.randrange(KIT.variants), U(p[0], p[1], y), yaw, scale, tilt), "Rock"))

    for _ in range(int(area / 9)):
        p = g.random_inside(0.0)
        if math.hypot(p[0] - lc[0], p[1] - lc[1]) < LAY.well_radius + 2:
            continue
        top = g.ceil_h(p)
        size = RNG.choice((0.5, 0.8, 1.2, 2.0))
        length = min(RNG.uniform(1.5, 6.0) * size * 1.4, top - g.E - 7.0)
        radius = RNG.uniform(0.3, 1.0) * (0.6 + size * 0.4)
        put("Stalactite", p, top + 0.4, RNG.uniform(0, 6.28), (radius / 0.12, length, radius / 0.12))
    for _ in range(int(area / 22)):
        j = RNG.randrange(n)
        if door[j] or g.near_door(pts[j], 3):
            continue
        q = g.wall_pt(pts[j], g.C)
        top = g.ceil_h(q)
        for _k in range(RNG.randint(3, 6)):
            x, y = q[0] + RNG.uniform(-1.5, 1.5), q[1] + RNG.uniform(-1.5, 1.5)
            length = min(RNG.uniform(3.0, 11.0), top - g.E - 7.0)
            radius = RNG.uniform(0.15, 0.7)
            put("Stalactite", (x, y), top + 0.4, RNG.uniform(0, 6.28), (radius / 0.12, length, radius / 0.12))
    for _ in range(18):
        a = RNG.uniform(0, 2 * math.pi)
        r = LAY.well_radius + RNG.uniform(0.5, 1.8)
        p = (lc[0] + math.cos(a) * r, lc[1] + math.sin(a) * r)
        radius = RNG.uniform(0.25, 0.6)
        put("Stalactite", p, g.ceil_h(p) + 0.4, RNG.uniform(0, 6.28), (radius / 0.12, RNG.uniform(3, 8), radius / 0.12))
    for _ in range(int(area / 80)):
        j = RNG.randrange(n)
        if door[j] or g.near_door(pts[j], 4):
            continue
        o = norm((pts[j][0] - g.c[0], pts[j][1] - g.c[1]))
        for _k in range(RNG.randint(2, 5)):
            p = (pts[j][0] + o[0] * RNG.uniform(0, 1.5) + RNG.uniform(-2, 2), pts[j][1] + o[1] * RNG.uniform(0, 1.5) + RNG.uniform(-2, 2))
            height = RNG.uniform(1.5, 5.0)
            radius = RNG.uniform(0.4, 1.2)
            put("Stalagmite", p, g.E - 0.3, RNG.uniform(0, 6.28), (radius / 0.3, height, radius / 0.3))
    for _ in range(int(area / 40)):
        j = RNG.randrange(n)
        if door[j] or g.near_door(pts[j], 3):
            continue
        r = RNG.uniform(0.6, 2.2)
        o = norm((pts[j][0] - g.c[0], pts[j][1] - g.c[1]))
        c = (pts[j][0] + o[0] * r * 0.5, pts[j][1] + o[1] * r * 0.5)
        put("Rock", c, g.E - 0.1, RNG.uniform(0, 6.28), (r, r * RNG.uniform(0.7, 1.2), r * RNG.uniform(0.8, 1.3)))
    for _ in range(26):
        a = RNG.uniform(0, 2 * math.pi)
        d = (math.cos(a), math.sin(a))
        r = ellipse_radius(d) * RNG.uniform(1.05, 1.5)
        p = (lc[0] + d[0] * r, lc[1] + d[1] * r)
        if not cm.inside(p, g.z.outline) or g.near_door(p, 4):
            continue
        s = RNG.uniform(1.0, 2.4)
        put("Rock", p, g.E - 0.1, RNG.uniform(0, 6.28), (s, 0.35 * s, s * RNG.uniform(0.6, 1.2)))
    out.extend(placed)


def column(g, rk, wb, q):
    h = g.ceil_h(q) - g.E
    rings = []
    y = -0.5
    levels = []
    while y < h:
        levels.append(y)
        y += 2.0
    levels.append(h + 0.5)
    for y in levels:
        t = max(0.0, min(1.0, y / h))
        r = 1.7 + 0.8 * (1 - t) ** 3 + 0.6 * t ** 4 + 0.25 * fbm(q[0] * 0.5, y * 0.4, q[1] * 0.5)
        ring = []
        for s in range(12):
            a = 2 * math.pi * s / 12
            w = 1 + 0.25 * fbm(q[0] + math.cos(a) * 2, y * 0.6, q[1] + math.sin(a) * 2)
            rr = max(1.6, r * w)
            ring.append(rk.add(U(q[0] + math.cos(a) * rr, q[1] + math.sin(a) * rr, g.E + y)))
        rings.append(ring)
    rk.rings(rings)
    for _ in range(RNG.randint(3, 5)):
        a = RNG.uniform(0, 2 * math.pi)
        y0 = g.E + RNG.uniform(3.0, 7.0)
        start = (q[0] + math.cos(a) * 1.7, y0, q[1] + math.sin(a) * 1.7)
        b = a + RNG.uniform(-1.2, 1.2)
        d = RNG.uniform(4, 9)
        end = (q[0] + math.cos(b) * d, g.ceil_h((q[0] + math.cos(b) * d, q[1] + math.sin(b) * d)) + 0.5, q[1] + math.sin(b) * d)
        strand(wb, start, end, RNG.uniform(0.5, 1.5))


def strand(wb, a, b, sag):
    pts = []
    for k in range(7):
        t = k / 6
        pts.append(U(a[0] + (b[0] - a[0]) * t, a[2] + (b[2] - a[2]) * t, a[1] + (b[1] - a[1]) * t - sag * math.sin(math.pi * t)))
    tube(wb, pts, 0.035)


def web_fan(g, wb, p):
    o = norm((g.c[0] - p[0], g.c[1] - p[1]))
    top = (p[0] + o[0] * 0.6, g.ceil_h(p) - 0.2, p[1] + o[1] * 0.6)
    ends = []
    spread = RNG.uniform(5, 9)
    drop = RNG.uniform(5, 10)
    side = (-o[1], o[0])
    for k in range(6):
        f = (k / 5 - 0.5) * 2
        ends.append((top[0] + o[0] * 1.5 + side[0] * f * spread, top[1] - drop, top[2] + o[1] * 1.5 + side[1] * f * spread))
    for e in ends:
        strand(wb, top, e, 0.4)
    for frac in (0.45, 0.75):
        for a, b in zip(ends, ends[1:]):
            pa = tuple(top[i] + (a[i] - top[i]) * frac for i in range(3))
            pb = tuple(top[i] + (b[i] - top[i]) * frac for i in range(3))
            strand(wb, pa, pb, 0.25)


def edge_tangent(poly, p):
    best, bt = 1e9, (1.0, 0.0)
    for i in range(len(poly)):
        a, b = poly[i], poly[(i + 1) % len(poly)]
        ex, ey = b[0] - a[0], b[1] - a[1]
        t = max(0.0, min(1.0, ((p[0] - a[0]) * ex + (p[1] - a[1]) * ey) / (ex * ex + ey * ey)))
        d = math.hypot(p[0] - a[0] - ex * t, p[1] - a[1] - ey * t)
        if d < best:
            best, bt = d, norm((ex, ey))
    return bt


def build_link(index, link, out):
    fl, rk = Mesh(), Mesh()
    ea = LAY.zones[link.frm].elevation
    eb = LAY.exit_elevation if link.to < 0 else LAY.zones[link.to].elevation
    ax, ay = link.a
    bx, by = link.b
    length = math.hypot(bx - ax, by - ay)
    f = ((bx - ax) / length, (by - ay) / length)
    n = (-f[1], f[0])
    sa = edge_tangent(LAY.zones[link.frm].outline, link.a)
    sb = edge_tangent(LAY.zones[link.to].outline, link.b) if link.to >= 0 else n
    if sa[0] * n[0] + sa[1] * n[1] < 0:
        sa = (-sa[0], -sa[1])
    if sb[0] * n[0] + sb[1] * n[1] < 0:
        sb = (-sb[0], -sb[1])
    H = LAY.corridor
    w = link.width * 0.5
    segs = max(2, math.ceil(length / 2.0))
    wall_segs = segs if link.to >= 0 else max(2, math.floor((length - 3.0) / 2.0))
    profile = [(-1, 0), (-1, H * 0.5), (-1, H), (-0.5, H + 0.8), (0, H + 1.3), (0.5, H + 0.8), (1, H), (1, H * 0.5), (1, 0)]
    walls, floors = [], []
    for i in range(segs + 1):
        t = i / segs
        side = norm((sa[0] * (1 - t) + sb[0] * t, sa[1] * (1 - t) + sb[1] * t))
        c = max(0.3, side[0] * n[0] + side[1] * n[1])
        e = smooth(0.0, 0.12, min(t, 1 - t))
        smax = w * (1 + e * (1 / c - 1)) if link.to >= 0 else w
        base = (ax + (bx - ax) * t, ay + (by - ay) * t)
        y0 = ea + (eb - ea) * t
        taper = math.sin(math.pi * t) if link.to >= 0 else min(1.0, math.sin(math.pi * min(t, 0.5)))
        fr = []
        for s in (-1, 0, 1):
            x, y = base[0] + side[0] * s * smax, base[1] + side[1] * s * smax
            fr.append(fl.add(U(x, y, y0 - 0.1 * max(0.0, fbm(x * 0.3, y * 0.3, 4.0)) * taper)))
        floors.append(fr)
        if i > wall_segs:
            continue
        wr = []
        for s, h in profile:
            hh = H + (h - H) * taper if h > H else h
            amp = 0.0
            if h > 0:
                amp = max(0.0, 0.3 + 1.6 * max(0.0, fbm(base[0] * 0.2, base[1] * 0.2, h * 0.3 + 6))) * taper * smooth(0.0, 1.5, h)
            dx, dh = s * smax, hh
            cx, cy = dx, dh - H * 0.5
            m = math.hypot(cx, cy)
            ox, oy = (cx / m, cy / m) if m > 1e-6 else (0.0, 0.0)
            x = base[0] + side[0] * (dx + ox * amp)
            y = base[1] + side[1] * (dx + ox * amp)
            wr.append(rk.add(U(x, y, y0 + dh + oy * amp)))
        walls.append(wr)
    fl.rings(floors, closed=False)
    rk.rings(walls, closed=False)
    name = "Link_%d" % index
    out.append((fl.to_object("Floor_" + name), "Floor"))
    out.append((rk.to_object("Rock_" + name), "Rock"))


def preview_shots():
    shots = []
    for i, z in enumerate(LAY.zones):
        g = ZoneGeom(i)
        q = g.doors[0][0]
        d = norm((q[0] - g.c[0], q[1] - g.c[1]))
        r = g.radius(d)
        spots = {
            "across": ((g.c[0] + d[0] * r * 0.5, g.c[1] + d[1] * r * 0.5), EYE, (g.c[0] - d[0] * r * 0.8, g.c[1] - d[1] * r * 0.8), 5.0),
            "door": ((g.c[0] - d[0] * r * 0.4, g.c[1] - d[1] * r * 0.4), EYE, q, 3.0),
        }
        for name, (a, ha, b, hb) in spots.items():
            shots.append(("%s_%s" % (z.id, name), U(a[0], a[1], z.elevation + ha), U(b[0], b[1], z.elevation + hb)))
    lc, ry = LAY.lake_centre, LAY.lake_radii[1]
    lz = LAY.zones[0]
    shots.append(("Z01_lake", U(lc[0], lc[1] + ry + 6, lz.elevation + EYE), U(lc[0], lc[1] - ry, lz.elevation + 12.0)))
    return shots


def preview_lights():
    lc = LAY.lake_centre
    lz = LAY.zones[0]
    return [
        ("SPOT", U(lc[0], lc[1], lz.elevation + lz.ceiling + 2), (math.pi, 0, 0), 400000, (0.7, 0.85, 1.0), 70),
    ]


out = common.out_dir()
common.clear_scene()
KIT = kitlib.Kit()
objs = []
for i in range(len(LAY.zones)):
    build_zone(ZoneGeom(i), objs)
for i, link in enumerate(LAY.links + [LAY.exit]):
    build_link(i, link, objs)
print("FBX", export_fbx(out, "Area1_Cave", objs))
print("TRIS", sum(len(o.data.polygons) for o, _ in objs))
if "--no-render" not in sys.argv:
    ucommon.render_shots(out, objs, COLORS, preview_shots(), lights=preview_lights())
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, "area1_cave.blend"))
