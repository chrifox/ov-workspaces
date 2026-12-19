import json, sys, math

sys.path.insert(0, "B:/Users/confo/repos/unity-tools")
from unity_tools.hand import fist, vec

dump = json.load(open(sys.argv[1]))["hands"]
s = dict(fist.DEFAULTS)

for side, hand in dump.items():
    sign = 1 if hand.get("palm_sign", 1) >= 0 else -1
    axis, normal = fist.hand_axes(hand["fingers"], hand["order"], sign)
    palm = hand["palm_points"]
    heights = [vec.dot(q, normal) for q in palm]
    flat = [vec.sub(q, vec.scale(normal, h)) for q, h in zip(palm, heights)]
    for name, f in hand["fingers"].items():
        radians = math.radians(s["thumb_curl_degrees"] if name == fist.THUMB else s["curl_degrees"])
        _, points = fist.pose_points(f, axis, radians, sign)
        for p, rest, vid, w in zip(points, f["points"], f["ids"], f["weights"]):
            if not fist.buried(p, normal, flat, heights, s["palm_margin"], s["palm_radius"]):
                continue
            h = vec.dot(p, normal)
            fp = vec.sub(p, vec.scale(normal, h))
            i = min(range(len(flat)), key=lambda k: vec.length(vec.sub(fp, flat[k])))
            rh = vec.dot(rest, normal)
            print(side, name, vid, "depth_mm", round((heights[i] - h) * 1000, 2), "rest_height_mm", round((rh - heights[i]) * 1000, 2), "dist_mm", round(vec.length(vec.sub(fp, flat[i])) * 1000, 2), "weights", w)
