import json
import sys
from pathlib import Path

from unity_tools.character import head_config

here = Path(sys.argv[1])
base = json.loads((here / "alma_a.json").read_text())
KEEP = ("eye ", "hidden", "opening", "lid border", "lower border", "RuntimeError", "lid shell", "lid group", "lid vertices")


def merge(a, b):
    return head_config.merge(a, b)


for path in sys.argv[2:]:
    extra = json.loads((here / path).read_text())
    name = Path(path).stem
    c = merge(base, extra)
    c["output"] = {"dir": "out_" + name, "proof_dir": "out_" + name + "/latest"}
    p = here / ("full_%s.json" % name)
    p.write_text(json.dumps(c, indent=1))
    code, log, _ = head_config.run_blender(head_config.load(p), 900)
    print("==", name, code)
    print("\n".join(line for line in Path(log).read_text().splitlines() if line.startswith(KEEP)))
    if code:
        print("\n".join(Path(log).read_text().splitlines()[-25:]))
        break
