import json, sys

sys.path.insert(0, "B:/Users/confo/repos/unity-tools")
from unity_tools.hand import fist, vec

dump = json.load(open(sys.argv[1]))["hands"]
fails = set(int(x) for x in sys.argv[2].split(","))

for side, hand in dump.items():
    sign = 1 if hand.get("palm_sign", 1) >= 0 else -1
    axis, normal = fist.hand_axes(hand["fingers"], hand["order"], sign)
    for name, f in hand["fingers"].items():
        if name == fist.THUMB:
            continue
        a, b = f["joints"][0], f["joints"][1]
        d = vec.normalize(vec.sub(b, a))
        pos, neg, hit = 0, 0, []
        for p, vid, w in zip(f["points"], f["ids"], f["weights"]):
            if "-1" not in w:
                continue
            off = vec.dot(vec.sub(p, a), normal)
            if off > 0:
                pos += 1
            else:
                neg += 1
            if vid in fails:
                hit.append((vid, round(off * 1000, 1)))
        print(side, name, "root verts palm+", pos, "palm-", neg, "fails", hit)
