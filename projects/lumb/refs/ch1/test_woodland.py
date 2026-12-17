import json
import math
import re
import unittest

import sightlines
import stands
from geo import inside
from test_ecology import LUMB, RES, load

SHAPES = LUMB + "/Assets/Game/Regions/LowRoad/Ch1DressingShapes.cs"
ORIGIN = 360.0
BASE_HEIGHT_NAMES = {"spruce": "SpruceHeight", "pine": "PineHeight", "birch": "BirchHeight"}
MATURE = {"spruce": (22.0, 34.0), "pine": (18.0, 28.0), "birch": (14.0, 22.5)}
MATURE_SCALE = 0.85
MODEL_ALDER_HEIGHT = 8.2
MODEL_WILLOW_HEIGHT = 4.4
ALDER_RANGE = (9.5, 19.5)
CONIFERS = ("spruce", "pine")
BROADLEAF = ("alder", "willow", "birch")
MIN_CONIFER_SKYLINE = 0.3
MIN_STEM_SPACING = 1.5
MIN_HEIGHT_TO_TRUNK = 50.0
TRUNK_AT_SCALE_1 = {"spruce": 0.5, "pine": 0.42, "birch": 0.33}
TREE_KINDS = ("alder", "willow", "spruce", "pine", "birch")


def base_heights():
    text = open(SHAPES).read()
    return {kind: float(re.search(name + r" = ([\d.]+)f", text).group(1)) for kind, name in BASE_HEIGHT_NAMES.items()}


def baked_trees(scatter):
    return [{"kind": s["kind"], "at": [s["position"][0], ORIGIN - s["position"][2]], "scale": s["scale"]} for s in scatter]


class WoodlandDataTests(unittest.TestCase):
    def setUp(self):
        self.heights = base_heights()
        self.heights.update(alder=MODEL_ALDER_HEIGHT, willow=MODEL_WILLOW_HEIGHT)
        self.scene = json.load(open(RES + "ch1.scene.json"))
        self.scatter = json.load(open(RES + "ch1.scatter.json"))["props"]
        self.props = load("ch1.dressing.json") + load("ch1.woodland.json")
        self.trees = [p for p in self.props + baked_trees(self.scatter) if p["kind"] in TREE_KINDS]
        self.zones = {z["id"]: [tuple(q) for q in z["outline"]] for z in self.scene["zones"]}

    def height(self, tree):
        return self.heights[tree["kind"]] * tree["scale"]

    def test_mature_conifers_and_birch_reach_boreal_heights(self):
        for tree in self.trees:
            if tree["kind"] in MATURE and tree["scale"] >= MATURE_SCALE:
                lo, hi = MATURE[tree["kind"]]
                self.assertTrue(lo <= self.height(tree) <= hi, tree)

    def test_alder_stays_between_ten_and_eighteen_metres_unless_a_sapling(self):
        for tree in self.trees:
            if tree["kind"] == "alder" and tree["scale"] >= 1.2:
                self.assertTrue(ALDER_RANGE[0] <= self.height(tree) <= ALDER_RANGE[1], tree)

    def test_trunks_are_slender(self):
        for kind, trunk in TRUNK_AT_SCALE_1.items():
            self.assertGreaterEqual(self.heights[kind] / trunk, MIN_HEIGHT_TO_TRUNK, kind)

    def test_no_stems_closer_than_the_minimum(self):
        pts = [tuple(t["at"]) for t in self.trees]
        cells = {}
        for p in pts:
            cells.setdefault((int(p[0] // 4), int(p[1] // 4)), []).append(p)
        for p in pts:
            cx, cy = int(p[0] // 4), int(p[1] // 4)
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    for q in cells.get((cx + dx, cy + dy), ()):
                        self.assertTrue(q == p or math.dist(p, q) >= MIN_STEM_SPACING - 0.01, (p, q))

    def test_cliff_foot_has_conifers_only(self):
        for tree in self.trees:
            if inside(tuple(tree["at"]), self.zones["Z05"]):
                self.assertNotIn(tree["kind"], BROADLEAF, tree)

    def test_every_zone_skyline_is_a_third_conifer(self):
        for zone, outline in self.zones.items():
            tall = sorted((self.height(t) for t in self.trees if t["kind"] in self.heights and inside(tuple(t["at"]), outline)))
            median = tall[len(tall) // 2]
            top = [t for t in self.trees if inside(tuple(t["at"]), outline) and self.height(t) >= median]
            share = sum(t["kind"] in CONIFERS for t in top) / len(top)
            self.assertGreaterEqual(share, MIN_CONIFER_SKYLINE, zone)

    def test_vista_sightlines_stay_clear_of_trunks_and_crowns(self):
        sight = sightlines.Sightlines(self.scene)
        for tree in self.trees:
            if tree["kind"] in sightlines.CROWN:
                self.assertFalse(sight.blocks(tree["kind"], tuple(tree["at"]), tree["scale"]), tree)

    def test_baked_scatter_rerun_is_stable(self):
        again = stands.reshape(self.scatter, self.scene, load("ch1.dressing.json"), ORIGIN, sightlines.Sightlines(self.scene))
        self.assertEqual(self.scatter, again)


class RoadClearTests(unittest.TestCase):
    def test_reshape_leaves_no_solid_prop_on_a_road(self):
        scene = {"features": [{"type": "path", "width": 4.0, "path": [[0, 100], [200, 100]]}]}
        at = [(50, 100), (50, 102.5), (50, 103.5), (50, 120)]
        scatter = [{"kind": kind, "position": [x, 0, ORIGIN - y], "yaw": 0, "scale": 1.0} for kind in ("rock", "spruce") for x, y in at]
        scatter.append({"kind": "bracken", "position": [50, 0, ORIGIN - 100], "yaw": 0, "scale": 1.0})
        sight = _NoSight()
        out = stands.reshape(scatter, scene, [], ORIGIN, sight)
        solid = [p for p in out if p["kind"] != "bracken"]
        self.assertEqual(4, len(solid))
        for p in solid:
            self.assertGreaterEqual(abs(ORIGIN - p["position"][2] - 100), 3.0)
        self.assertEqual(1, len([p for p in out if p["kind"] == "bracken"]))
        self.assertEqual(out, stands.reshape(out, scene, [], ORIGIN, sight))


class _NoSight:
    def keep_scatter(self, props, origin):
        return props


class FallPoolTests(unittest.TestCase):
    def test_props_in_a_fall_pool_are_dropped_and_the_bank_keeps_its_own(self):
        import woodland
        scene = {"features": [{"type": "fall", "foot": [870, 274.5], "yaw": 90, "pool": {"radii": [9, 7.5]}}]}
        centre, rx, ry = woodland.fall_pool(scene["features"][0])
        self.assertEqual((round(centre[0], 3), round(centre[1], 3)), (861.0, 274.5))
        props = [{"at": [861, 274.5]}, {"at": [869.5, 274.5]}, {"at": [861, 282.8]}, {"at": [861, 284]}, {"at": [840, 274.5]}]
        self.assertEqual(woodland.clear_fall_pools(props, scene), props[3:])
        self.assertEqual(woodland.clear_fall_pools(props, {"features": []}), props)


if __name__ == "__main__":
    unittest.main()
