import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import cavemap as cm
from layout import ZONES, SIZE, centre as old_centre

LAY = cm.load()
OUT = sys.argv[1]
PX = 6
W = int(max(p[0] for z in LAY.zones for p in z.outline)) + 14
H = int(LAY.map_height)

IDS = [z.id for z in LAY.zones]
POOL = ((139.5, 187.1), (9.0, 5.4))


def zone_xf(zid):
    old = ZONES[zid][1]
    oc = old_centre(old)
    nc = LAY.zones[IDS.index(zid)].centre
    return lambda p: (nc[0] + SIZE * (p[0] - oc[0]), nc[1] + SIZE * (p[1] - oc[1]))


def design_zone(p):
    for zid, (h, pts) in ZONES.items():
        if cm.inside(p, pts):
            return zid
    return min(ZONES, key=lambda z: math.dist(p, old_centre(ZONES[z][1])))


def xf_point(p):
    return zone_xf(design_zone(p))(p)


def xf_line(a, b):
    f = zone_xf(design_zone(a))
    return f(a), f(b)


def pts(poly):
    return " ".join("%.1f,%.1f" % p for p in poly)


LEDGES = [((12.2, 19.3), (14.5, 19.3)), ((28.3, 27), (28.3, 31)), ((36, 19.7), (44, 19.7)), ((3.5, 19.3), (6.5, 19.3)), ((12, 35.3), (16, 35.3)),
          ((34, 42.3), (38, 42.3)), ((48.3, 28), (48.3, 31)), ((25, 14.2), (27, 14.2)), ((52.3, 14), (52.3, 18))]
CLIMBS = [((3.5, 5), (5.5, 5)), ((17, 25), (19, 25)), ((10.8, 24.5), (10.8, 27.5)), ((24, 21), (26, 14)), ((43, 23.7), (43, 20.3)), ((50.3, 13), (50.3, 15.5)),
          ((4, 21), (6, 21)), ((13, 43), (15, 43)), ((26, 37), (26, 39)), ((31, 44), (31, 46)), ((47, 28.5), (47, 30)), ((52, 34), (52, 39))]
DRAIN = ((14, 12.2), (16.5, 12.2))

o = []
o.append('<svg xmlns="http://www.w3.org/2000/svg" width="%d" height="%d" viewBox="0 0 %d %d">' % (W * PX, H * PX, W, H))
o.append('''<defs>
<marker id="arr" markerWidth="4" markerHeight="4" refX="3" refY="2" orient="auto"><path d="M0,0 L4,2 L0,4 Z" fill="#d32f2f"/></marker>
<style>
.bg{fill:#1b1d21}
.major{fill:#7f97a1;stroke:#0d0d0d;stroke-width:.8;stroke-linejoin:round}
.minor{fill:#aebcc2;stroke:#0d0d0d;stroke-width:.7;stroke-linejoin:round}
.water{fill:#1f3b57;stroke:#2c5a85;stroke-width:.3}
.cover{fill:#8d6e4a;stroke:#3e2f1c;stroke-width:.2}
.slope{stroke:#f57c00;fill:none;stroke-linecap:round;opacity:.9}
.ledge{stroke:#8e24aa;stroke-width:1;stroke-linecap:round}
.blocked{stroke:#ec407a;stroke-width:1;stroke-dasharray:.8 .6;stroke-linecap:round}
.climb{stroke:#2e7d32;stroke-width:.8;stroke-dasharray:1 .6;stroke-linecap:round}
.cam{stroke:#d32f2f;stroke-width:.4;marker-end:url(#arr)}
.zid{font:bold 3px sans-serif;fill:#111;text-anchor:middle}
.zel{font:2.2px sans-serif;fill:#222;text-anchor:middle}
.cid{font:1.6px sans-serif;fill:#ffcdd2}
.lg{font:2px sans-serif;fill:#eee}
.gr{font:1.8px sans-serif;fill:#ffcc80;text-anchor:middle}
.grid{stroke:#2a2d33;stroke-width:.1}
</style></defs>''')
o.append('<rect class="bg" width="%d" height="%d"/>' % (W, H))
o.append('<g class="grid">' + "".join('<path d="M0 %d H%d"/>' % (y, W) for y in range(0, H, 20)) + "".join('<path d="M%d 0 V%d"/>' % (x, H) for x in range(0, W, 20)) + "</g>")

for z in LAY.zones:
    o.append('<polygon class="%s" points="%s"/>' % ("major" if z.major else "minor", pts(z.outline)))

lc, lr = LAY.lake_centre, LAY.lake_radii
o.append('<ellipse class="water" cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f"/>' % (lc[0], lc[1], lr[0], lr[1]))
o.append('<circle cx="%.1f" cy="%.1f" r="%.1f" fill="none" stroke="#e0e0e0" stroke-width=".3" stroke-dasharray=".6 .4"/>' % (lc[0], lc[1], LAY.well_radius))
o.append('<text class="lg" x="%.1f" y="%.1f">well shaft above (%dm)</text>' % (lc[0] + LAY.well_radius + 1, lc[1] - 1, LAY.shaft_height))
o.append('<ellipse class="water" cx="%.1f" cy="%.1f" rx="%.1f" ry="%.1f"/>' % (POOL[0][0], POOL[0][1], POOL[1][0], POOL[1][1]))

o.append('<g class="cover">' + "".join('<circle cx="%.1f" cy="%.1f" r="1.5"/>' % p for p in LAY.cover) + "</g>")

o.append('<g class="slope">')
for l in LAY.links:
    ea = LAY.zones[l.frm].elevation
    eb = LAY.zones[l.to].elevation
    o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke-width="%.1f"/>' % (l.a[0], l.a[1], l.b[0], l.b[1], l.width * 0.5))
ex = LAY.exit
o.append('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke-width="%.1f"/>' % (ex.a[0], ex.a[1], ex.b[0], ex.b[1], ex.width * 0.6))
o.append("</g>")
for l in LAY.links + [LAY.exit]:
    ea = LAY.zones[l.frm].elevation
    eb = LAY.exit_elevation if l.to < 0 else LAY.zones[l.to].elevation
    length = math.dist(l.a, l.b)
    mx, my = (l.a[0] + l.b[0]) / 2, (l.a[1] + l.b[1]) / 2
    o.append('<text class="gr" x="%.1f" y="%.1f">%+dm / %dm = %d%%</text>' % (mx, my - 1.5, eb - ea, length, round(abs(eb - ea) / length * 100)))
o.append('<text class="zid" x="%.1f" y="%.1f" style="fill:#fff3e0">EXIT +%dm</text>' % (ex.b[0] - 6, ex.b[1] - 3, LAY.exit_elevation))

o.append('<g class="ledge">' + "".join('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (a + b) for a, b in (xf_line(*s) for s in LEDGES)) + "</g>")
a, b = xf_line(*DRAIN)
o.append('<line class="blocked" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (a + b))
o.append('<g class="climb">' + "".join('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (a + b) for a, b in (xf_line(*s) for s in CLIMBS)) + "</g>")

o.append("<g>")
for pid, a, b in LAY.povs:
    o.append('<line class="cam" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (a + b))
o.append("</g>")
o.append('<g class="cid">' + "".join('<text x="%.1f" y="%.1f">%s</text>' % (a[0] + 1, a[1] - 1, pid) for pid, a, b in LAY.povs) + "</g>")

for z in LAY.zones:
    c = z.centre
    label = z.name if z.major else z.id
    extra = "%+dm" % z.elevation
    if z.id == "Z01":
        c = (c[0] - 12, c[1] + 12)
    o.append('<text class="zid" x="%.1f" y="%.1f">%s</text><text class="zel" x="%.1f" y="%.1f">%s</text>' % (c[0], c[1] - 2, label if z.major else z.id, c[0], c[1] + 1, extra))

o.append('<g transform="translate(6,%d)">' % (H - 42))
o.append('<rect width="48" height="36" fill="#0d0d0d" fill-opacity=".85" stroke="#555" stroke-width=".2"/>')
rows = [("major", "Major floor"), ("minor", "Minor floor"), ("slope", "Ramp (straight, labelled rise / run = grade)"), ("ledge", "Ledge (not built)"),
        ("blocked", "Blocked overlook (not built)"), ("climb", "Climbable (not built)"), ("cam", "POV camera"), ("cover", "Cover pillar (3 m)"), ("water", "Water")]
for i, (cls, text) in enumerate(rows):
    y = 3 + i * 3.6
    if cls in ("major", "minor", "water"):
        o.append('<rect class="%s" x="1.5" y="%.1f" width="4" height="2"/>' % (cls, y - 1.6))
    elif cls == "cover":
        o.append('<circle class="cover" cx="3.5" cy="%.1f" r="1"/>' % (y - 0.6))
    elif cls == "slope":
        o.append('<line class="slope" x1="1.5" y1="%.1f" x2="5.5" y2="%.1f" stroke-width="1"/>' % (y - 0.6, y - 0.6))
    else:
        o.append('<line class="%s" x1="1.5" y1="%.1f" x2="5.5" y2="%.1f"/>' % (cls, y - 0.6, y - 0.6))
    o.append('<text class="lg" x="7" y="%.1f">%s</text>' % (y, text))
o.append("</g></svg>")
open(OUT, "w", encoding="utf-8").write("\n".join(o))
print("wrote", OUT)
