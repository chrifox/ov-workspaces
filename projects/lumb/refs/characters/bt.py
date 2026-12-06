import json,sys
c=json.load(open("player_starter.json"))
c["garments"]=[g for g in c["garments"] if g["name"]=="StarterBoots"]
c["output"]["dir"]="out/boot_test"; c.pop("install",None); c["bodies"].pop("suffixes",None); c["bodies"]["others"]=[]
B=c["garments"][0]
up=json.loads(sys.argv[1])
B["parts"].insert(1,dict({"type":"loft","axis":["{side}Foot","{side}ToeBase"],"sides":["Left","Right"],"weights":["{side}Foot","{side}ToeBase"],"s":[0.02,0.95],"rows":22,"segments":32,"ease":0.006,"material":"Sole","wrinkle":{"amp":0.001,"freq":5},"flare":-0.012,"flare_end":"high"},**up))
json.dump(c,open("boot_test.json","w"),indent=2)
