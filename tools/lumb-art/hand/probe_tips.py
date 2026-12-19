import json, sys

sys.path.insert(0, "B:/Users/confo/repos/unity-tools")
from unity_tools.hand import chain, vec

dump = json.load(open(sys.argv[1]))["hands"]
for side, hand in dump.items():
    for name, f in hand["fingers"].items():
        joints = f["joints"]
        total = sum(chain.chain_lengths(joints))
        far = []
        for p, vid, w in zip(f["points"], f["ids"], f["weights"]):
            bone, s = chain.chain_position(p, joints)
            if s / total > 0.5 and float(w.get("-1", 0)) > 0.05:
                far.append((vid, round(s / total, 2), {k: round(v, 2) for k, v in w.items()}))
        tipmost = max(vec.dot(vec.sub(p, joints[0]), vec.normalize(vec.sub(joints[-1], joints[0]))) for p in f["points"]) if f["points"] else 0
        print(side, name, "verts", len(f["ids"]), "chain_mm", round(total * 1000, 1), "tip_reach_mm", round(tipmost * 1000, 1), "static_far", len(far), far[:3])
