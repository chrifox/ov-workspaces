import json
import math
import os
import unittest

import ecology
from geo import inside

LUMB = os.environ.get("LUMB_REPO", "B:/Users/confo/repos/lumb")
RES = LUMB + "/Assets/Resources/Ch1/"
TREES = ("spruce", "pine", "birch")
PRIMITIVES = ("spruce", "pine", "birch", "bilberry", "hummock", "bracket", "boulder", "lichenrock", "erratic", "rootplate", "wall", "fence", "woodpile", "chewedstump")
MIN_SCALE, MAX_SCALE = 0.4, 1.6
TREE_MIN_SCALE, TREE_MAX_SCALE = 0.15, 1.3


def load(name):
    return json.load(open(RES + name))["props"]


class EcologyTests(unittest.TestCase):
    def setUp(self):
        self.props = load("ch1.dressing.json") + load("ch1.woodland.json")
        self.scene = json.load(open(RES + "ch1.scene.json"))

    def test_ramp_clamps_and_reverses(self):
        self.assertEqual(ecology.ramp(0, 10, 20), 0.0)
        self.assertEqual(ecology.ramp(30, 10, 20), 1.0)
        self.assertEqual(ecology.ramp(15, 20, 10), 0.5)

    def test_nothing_within_hand_clearance(self):
        for p in self.props:
            if p["kind"] in PRIMITIVES:
                self.assertGreaterEqual(math.dist(p["at"], ecology.HAND), ecology.HAND_CLEAR - 1.0, p)

    def test_primitive_scales_in_range(self):
        for p in self.props:
            if p["kind"] in TREES:
                self.assertTrue(TREE_MIN_SCALE <= p["scale"] <= TREE_MAX_SCALE, p)
            elif p["kind"] in PRIMITIVES and p["kind"] != "erratic":
                self.assertTrue(MIN_SCALE <= p["scale"] <= MAX_SCALE, p)

    def test_props_stay_inside_their_zone(self):
        zones = {z["id"]: [tuple(q) for q in z["outline"]] for z in self.scene["zones"]}
        for p in self.props:
            if not p.get("sky"):
                self.assertTrue(inside(tuple(p["at"]), zones[p["zone"]]), p)

    def test_zones_have_distinct_signature_species(self):
        kinds = {}
        for p in self.props:
            kinds.setdefault(p["zone"], {}).setdefault(p["kind"], 0)
            kinds[p["zone"]][p["kind"]] += 1
        top = {z: tuple(sorted(k, key=k.get, reverse=True)[:4]) for z, k in kinds.items()}
        self.assertEqual(len(set(top.values())), len(top))
        self.assertGreaterEqual(kinds["Z04"]["spruce"], 50)
        self.assertGreaterEqual(kinds["Z05"]["pine"], 30)


if __name__ == "__main__":
    unittest.main()
