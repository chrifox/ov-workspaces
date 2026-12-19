import json, subprocess, sys, os
from collections import Counter
from unity_tools.hand import config, fist

base = json.load(open(sys.argv[1], encoding="utf-8"))
out_root = sys.argv[2]
env = dict(os.environ, BLENDER_PATH="B:/Program Files/Blender Foundation/Blender 5.3/blender.exe")
variants = json.loads(sys.argv[3])
for i, fit in enumerate(variants):
    cfg = dict(base, output=out_root + "/v%d" % i, fit=fit)
    path = out_root + "/v%d.json" % i
    os.makedirs(out_root, exist_ok=True)
    json.dump(cfg, open(path, "w"), indent=1)
    subprocess.run(["unity-tools", "hand", "fit", path], env=env, capture_output=True)
    loaded = config.load(path)
    dump = json.load(open(config.output_path(loaded, config.DUMP_FILE), encoding="utf-8"))
    rep = fist.check_hands(dump["hands"], loaded["fist"])
    print(i, fit, {h: (len(f["intersections"]), len(f["palm_crossings"])) for h, f in rep.items()})
