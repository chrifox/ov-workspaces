import json, sys
from collections import Counter
from unity_tools.hand import config, fist

cfg = config.load(sys.argv[1])
dump = json.load(open(config.output_path(cfg, config.DUMP_FILE), encoding="utf-8"))
for sign_override in (None, 1, -1):
    hands = dump["hands"]
    if sign_override is not None:
        hands = {n: dict(h, palm_sign=sign_override) for n, h in hands.items()}
    report = fist.check_hands(hands, cfg["fist"])
    for hand, found in report.items():
        pairs = Counter((h["finger"], h["inside"]) for h in found["intersections"])
        palm = Counter(h["finger"] for h in found["palm_crossings"])
        print(sign_override, hand, "intersections", sum(pairs.values()), dict(pairs), "palm", dict(palm))
