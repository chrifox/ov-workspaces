"""Clears trees and tall cover from QA vista corridors, landmark surrounds and open zones.

A vista marker carries yaw (map bearing, 0 north, clockwise), clear (radius round the eye) and corridor (length, width).
Applied to woodland props and to the terrain build's scatter, which is made before the vistas are known.
"""
import math

from geo import inside

TREES = ("alder", "willow", "deadwood", "spruce", "pine", "birch")
TALL_COVER = ("shrub", "bramble", "meadowsweet", "cattail", "nettle", "bracken")
EYE_BARE = 3.0
LANDMARK_MARGIN = 2.0
LANDMARK_SIZE = 3.0
SOLID_LANDMARKS = ("erratic", "arch", "ruin-house", "well", "tall-cairn", "cresset", "torch-post")
OPEN_ZONES = {"Z06": {"alder": 0.0}, "Z05": {"alder": 0.0}, "Z03": {"alder": 0.5}}
CROWN = {"alder": 3.0, "willow": 2.7, "deadwood": 1.3, "spruce": 2.9, "pine": 2.8, "birch": 1.7}


def corridors(scene):
    out = []
    for f in scene["features"]:
        if f.get("kind") != "vista" or "corridor" not in f:
            continue
        yaw = math.radians(f["yaw"])
        out.append((tuple(f["at"]), (math.sin(yaw), -math.cos(yaw)), f["corridor"][0], f["corridor"][1] / 2, f.get("clear", EYE_BARE)))
    return out


def landmark_spots(scene):
    out = []
    for f in scene["features"]:
        if f.get("kind") == "landmark" and f.get("model") in SOLID_LANDMARKS:
            size = f.get("size", (LANDMARK_SIZE, LANDMARK_SIZE))
            out.append((tuple(f["at"]), max(size[0], size[1]) / 2 + LANDMARK_MARGIN))
    return out


def in_corridor(p, corridor, margin=0.0):
    eye, heading, length, half, _ = corridor
    dx, dy = p[0] - eye[0], p[1] - eye[1]
    along = dx * heading[0] + dy * heading[1]
    return 0 <= along <= length and abs(dx * heading[1] - dy * heading[0]) <= half + margin


def crown_radius(kind, scale):
    return CROWN.get(kind, 0.0) * scale


def share(p):
    n = math.sin(p[0] * 12.9898 + p[1] * 78.233) * 43758.5453
    return n - math.floor(n)


class Sightlines:
    def __init__(self, scene):
        self.corridors = corridors(scene)
        self.spots = landmark_spots(scene)
        self.zones = {z["id"]: [tuple(q) for q in z["outline"]] for z in scene["zones"]}

    def blocks(self, kind, p, scale=1.0):
        near = min((math.dist(p, c[0]) for c in self.corridors), default=math.inf)
        if near < EYE_BARE:
            return True
        if kind in TALL_COVER:
            return any(math.dist(p, c[0]) < c[4] for c in self.corridors)
        if kind not in TREES:
            return False
        crown = crown_radius(kind, scale)
        if any(math.dist(p, c[0]) < c[4] + crown or in_corridor(p, c, crown) for c in self.corridors):
            return True
        return any(math.dist(p, at) < r for at, r in self.spots)

    def thinned(self, kind, p):
        for zone, keep in OPEN_ZONES.items():
            if kind in keep and inside(p, self.zones[zone]):
                return share(p) >= keep[kind]
        return False

    def keep_props(self, props):
        return [p for p in props if not self.blocks(p["kind"], tuple(p["at"]), p.get("scale", 1.0))]

    def keep_scatter(self, scatter, origin):
        out = []
        for s in scatter:
            p = (s["position"][0], origin - s["position"][2])
            if not self.blocks(s["kind"], p, s.get("scale", 1.0)) and not self.thinned(s["kind"], p):
                out.append(s)
        return out
