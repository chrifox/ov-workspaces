import json,sys
c=json.load(open("player_starter.json"))
c["garments"]=[g for g in c["garments"] if g["name"] in ("StarterShorts","StarterTunic")]
c["output"]["dir"]="out/drape_test"; c.pop("install",None)
if len(sys.argv)>1: c["bodies"].pop("suffixes",None)
json.dump(c,open("drape_test.json","w"),indent=2)
