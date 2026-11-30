import math
from layout import *
from solve import solve, poly_dist, inside

DOOR = 5.0
LAKE_RAMP = 6.0
EXIT_RUN = 33.0
MARGIN = 8.0

IDX = {z: i for i, z in enumerate(ZONES)}

def build():
    pos = solve()
    placed = place(pos)
    xs = [x for p in placed.values() for x, y in p]; ys = [y for p in placed.values() for x, y in p]
    dx = MARGIN - min(xs); dy = MARGIN - min(ys)
    shift = lambda p: (p[0]+dx, p[1]+dy)
    pos = {z: shift(c) for z, c in pos.items()}
    placed = {z: [shift(p) for p in pts] for z, pts in placed.items()}
    return pos, placed

def design_to_new(p, pos):
    best = None
    for z, (h, pts) in ZONES.items():
        if inside(p, pts): best = z; break
    if best is None:
        best = min(ZONES, key=lambda z: math.dist(p, centre(ZONES[z][1])))
    oc = centre(ZONES[best][1]); nc = pos[best]
    return (nc[0] + SIZE*(p[0]-oc[0]), nc[1] + SIZE*(p[1]-oc[1]))

def links(pos, placed):
    out = []
    for a, b in LINKS:
        ca, cb = pos[a], pos[b]
        d = (cb[0]-ca[0], cb[1]-ca[1]); L = math.hypot(*d); d = (d[0]/L, d[1]/L)
        ta = ray_hit(ca, d, placed[a]); tb = ray_hit(cb, (-d[0], -d[1]), placed[b])
        A = (ca[0]+d[0]*ta, ca[1]+d[1]*ta); B = (cb[0]-d[0]*tb, cb[1]-d[1]*tb)
        out.append((a, b, A, B, LAKE_RAMP if (a, b) == ("Z01", "Z02") else DOOR))
    return out

def exit_ramp(pos, placed):
    c = pos["Z04"]
    d = (8.0, -5.5); L = math.hypot(*d); d = (d[0]/L, d[1]/L)
    t = ray_hit(c, d, placed["Z04"])
    A = (c[0]+d[0]*t, c[1]+d[1]*t)
    return A, (A[0]+d[0]*EXIT_RUN, A[1]+d[1]*EXIT_RUN)

def f(v): return ("%.1f" % v).rstrip("0").rstrip(".") + "f" if "." in ("%.1f" % v) and not ("%.1f" % v).endswith(".0") else "%d" % round(v) + "f"

def V(p): return "new Vector2(%sf, %sf)" % (fmt(p[0]), fmt(p[1]))
def fmt(v):
    s = "%.1f" % v
    return s[:-2] if s.endswith(".0") else s

if __name__ == "__main__":
    pos, placed = build()
    print("MAPEXTENT", max(x for p in placed.values() for x, y in p), max(y for p in placed.values() for x, y in p))
    for z in ZONES:
        print("Z", z, ", ".join("%s, %s" % (fmt(x), fmt(y)) for x, y in placed[z]))
    for a, b, A, B, w in links(pos, placed):
        print("L", a, b, V(A), V(B), w, "len %.1f" % math.dist(A, B), "grade %.2f" % (abs(ZONES[a][0]-ZONES[b][0])/math.dist(A, B)))
    A, B = exit_ramp(pos, placed)
    print("EXIT", V(A), V(B), "grade %.2f" % (12/math.dist(A, B)))
    pts = {
     "cover": [(15,23),(18,25),(20,22),(16,28),(22,28),(12,24),(31,30),(34,33),(40,30),(42,34),(37,27),(38,35),(38,12),(42,9),(45,13),(40,17),(46,7)],
     "povFrom": [(4,10),(15,12),(13,19),(24,27),(29,29),(34,36),(38,19),(44,16),(8,22),(14,35),(24,34),(36,42),(49,30),(48,41),(26,14),(53,15)],
     "povTo": [(14,5),(14,18),(18,26),(14,24),(18,25),(38,26),(38,28),(57,3),(4,23),(14,40),(24,39),(35,47),(40,30),(53,45),(20,22),(40,12)],
     "spawn": [(19,20.5),(23,25),(14,27),(19,29.5),(44,10.5)],
     "named": {"Start":(13,11.5),"Gear":(17.2,8.6),"Nest":(13,20.5),"Corpse":(16,10.5),"Respawn":(14.6,11),"Structure":(37,31.5),"Smith":(43,11),"Lake":(10,7.5),"Shore":(12.5,11.8),"Entry":(10,12.2),"Pool":(35.5,46.5),"WallFace":(18.3,8.6)},
    }
    for k, v in pts.items():
        if k == "named":
            for n, p in v.items(): print("N", n, V(design_to_new(p, pos)))
        else:
            print("P", k, ", ".join(V(design_to_new(p, pos)) for p in v))
    for i, a in enumerate(placed):
        for b in list(placed)[i+1:]:
            if (a, b) in LINKS or (b, a) in LINKS: continue
            d = poly_dist(placed[a], placed[b])
            if d < 8: print("CLOSE", a, b, round(d, 1))
    segs = [(A, B) for _, _, A, B, _ in links(pos, placed)]
    for a, b, A, B, w in links(pos, placed):
        for z, pts2 in placed.items():
            if z in (a, b): continue
            for t in [i/40 for i in range(41)]:
                p = (A[0]+(B[0]-A[0])*t, A[1]+(B[1]-A[1])*t)
                if inside(p, pts2): print("CROSS", a, b, z); break
