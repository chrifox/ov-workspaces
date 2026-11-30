import math

SIZE = 3.0
CAP = 0.4

ZONES = {
 "Z01": (20, [(3,4),(8,2),(16,3),(19,7),(18,12),(12,14),(6,13),(2,9)]),
 "Z02": (0, [(10,19),(16,18),(22,19),(26,23),(26,29),(21,32),(13,31),(10,26)]),
 "Z03": (8, [(28,26),(34,24),(42,24),(46,28),(46,35),(40,38),(32,38),(28,33)]),
 "Z04": (16, [(34,8),(40,4),(48,4),(50,9),(50,17),(44,20),(37,20),(34,14)]),
 "Z05": (1, [(2,19),(8,18),(9,23),(7,27),(3,26)]),
 "Z06": (-6, [(10,36),(16,35),(19,38),(18,43),(12,44),(9,40)]),
 "Z07": (3, [(22,35),(26,34),(27,39),(24,42),(21,40)]),
 "Z08": (2, [(30,43),(36,42),(41,44),(40,49),(34,50),(30,47)]),
 "Z09": (12, [(48,27),(53,26),(56,29),(56,33),(51,34),(48,31)]),
 "Z10": (6, [(47,40),(53,39),(56,42),(55,47),(49,48),(46,44)]),
 "Z11": (14, [(24,7),(30,6),(34,9),(34,14),(29,16),(24,13)]),
 "Z12": (20, [(52,12),(57,11),(58,16),(56,21),(52,19)]),
}
LINKS = [("Z01","Z02"),("Z02","Z03"),("Z03","Z04"),("Z02","Z06"),("Z02","Z07"),("Z03","Z08"),("Z03","Z10"),("Z03","Z09"),("Z02","Z05"),("Z11","Z04"),("Z04","Z12")]

def centre(pts):
    return (sum(p[0] for p in pts)/len(pts), sum(p[1] for p in pts)/len(pts))

def ray_hit(c, d, pts):
    best = None
    n = len(pts)
    for i in range(n):
        a = pts[i]; b = pts[(i+1)%n]
        ex, ey = b[0]-a[0], b[1]-a[1]
        den = d[0]*ey - d[1]*ex
        if abs(den) < 1e-9: continue
        t = ((a[0]-c[0])*ey - (a[1]-c[1])*ex)/den
        u = ((a[0]-c[0])*d[1] - (a[1]-c[1])*d[0])/den
        if t > 0 and 0 <= u <= 1 and (best is None or t < best): best = t
    return best

def place(centres, size=SIZE):
    out = {}
    for k, (h, pts) in ZONES.items():
        oc = centre(pts); nc = centres[k]
        out[k] = [(nc[0] + size*(x-oc[0]), nc[1] + size*(y-oc[1])) for x, y in pts]
    return out

def gap(placed, centres, a, b):
    ca, cb = centres[a], centres[b]
    d = (cb[0]-ca[0], cb[1]-ca[1]); L = math.hypot(*d); d = (d[0]/L, d[1]/L)
    ta = ray_hit(ca, d, placed[a]); tb = ray_hit(cb, (-d[0], -d[1]), placed[b])
    return L - ta - tb

if __name__ == "__main__":
    for k in (3.0, 4.0, 5.0, 6.0):
        centres = {z: tuple(k*v for v in centre(p)) for z, (h, p) in ZONES.items()}
        placed = place(centres)
        print("k", k)
        for a, b in LINKS:
            g = gap(placed, centres, a, b)
            dh = abs(ZONES[a][0]-ZONES[b][0])
            print("  ", a, b, "gap %.1f need %.1f" % (g, dh/CAP))
