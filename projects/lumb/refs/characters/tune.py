import json,sys
def edit(f):
    c=json.load(open(f))
    G={g["name"]:g for g in c["garments"]}
    T=G["StarterTrousers"]; V=G["StarterVest"]
    T["parts"][0].update({"ease_ends":[0.016,0.006],"s":[0.03,0.74]}); T["parts"][0]["bloom"]["amp"]=0.008
    T["parts"][1]["z"]=[0.44,0.545]
    V["parts"][0]["z"]=[0.43,0.835]; V["parts"][0]["ease_ends"]=[0.034,0.012]
    json.dump(c,open(f,"w"),indent=2)
for f in sys.argv[1:]: edit(f)
