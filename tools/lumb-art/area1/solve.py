import math, json
from layout import *

MIN_GAP = 8.0
MARGIN = 1.1
adj = {}
for a, b in LINKS:
    adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)

def solve():
    oc = {z: centre(p) for z, (h, p) in ZONES.items()}
    scaled = {z: [(SIZE*(x-oc[z][0]), SIZE*(y-oc[z][1])) for x, y in p] for z, (h, p) in ZONES.items()}
    pos = {"Z01": (0.0, 0.0)}
    queue = ["Z01"]
    while queue:
        a = queue.pop(0)
        for b in adj[a]:
            if b in pos: continue
            d = (oc[b][0]-oc[a][0], oc[b][1]-oc[a][1]); L = math.hypot(*d); d = (d[0]/L, d[1]/L)
            ta = ray_hit((0, 0), d, scaled[a]); tb = ray_hit((0, 0), (-d[0], -d[1]), scaled[b])
            dh = abs(ZONES[a][0]-ZONES[b][0])
            g = max(dh/CAP*MARGIN, MIN_GAP)
            dist = ta + tb + g
            pos[b] = (pos[a][0]+d[0]*dist, pos[a][1]+d[1]*dist)
            queue.append(b)
    return pos

def inside(p, poly):
    c = False
    n = len(poly)
    for i in range(n):
        a = poly[i]; b = poly[i-1]
        if (a[1] > p[1]) != (b[1] > p[1]) and p[0] < (b[0]-a[0])*(p[1]-a[1])/(b[1]-a[1])+a[0]: c = not c
    return c

def dist_seg(p, a, b):
    ex, ey = b[0]-a[0], b[1]-a[1]
    t = max(0, min(1, ((p[0]-a[0])*ex+(p[1]-a[1])*ey)/(ex*ex+ey*ey)))
    return math.hypot(p[0]-a[0]-t*ex, p[1]-a[1]-t*ey)

def poly_dist(P, Q):
    best = 1e9
    for poly, other in ((P, Q), (Q, P)):
        for p in poly:
            if inside(p, other): return 0.0
            for i in range(len(other)):
                best = min(best, dist_seg(p, other[i], other[(i+1) % len(other)]))
    return best

if __name__ == "__main__":
    pos = solve()
    placed = place(pos)
    xs = [x for p in placed.values() for x, y in p]; ys = [y for p in placed.values() for x, y in p]
    print("extent", min(xs), max(xs), min(ys), max(ys))
    for a, b in LINKS: print(a, b, round(gap(placed, pos, a, b), 1))
    zs = list(ZONES)
    for i in range(len(zs)):
        for j in range(i+1, len(zs)):
            d = poly_dist(placed[zs[i]], placed[zs[j]])
            if d < 10: print("close", zs[i], zs[j], round(d, 1))
