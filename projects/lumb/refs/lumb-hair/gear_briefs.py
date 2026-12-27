import json,os,shutil
B="B:/Users/confo/ov-workspace/projects/lumb/concept_art/board.json"; D="B:/Users/confo/Downloads/lumb-gear-concepts/"
KEEP="""Use the first attached image as the exact base: same person, body proportions, pose, clothes, hair, three views (front, right side, back), scale and spacing. Use the second attached image only for painting style and face. Add the gear below on top and change nothing else.
Keep the tunic loose and hanging straight. The strap lies over it and presses only a shallow crease along its own line. No sash and no belt, and nothing ties or pulls in the waist."""
CLEAR="""Leave these places empty, because weapons hang there in the game: the wearer's left hip (sword) and the upper back between the shoulder blades (shield, bow, quiver)."""
LOOK="""Look: poor medieval Nordic traveller, everything old, mended and hand-made. Thick cracked leather, coarse wool and linen, hemp cord, dull iron or bone fittings, big uneven hand stitches. Large simple shapes that read from 10 metres, no fiddly detail. No shiny metal, no emblem, no fantasy ornament, no glow, no weapons, no lantern, no modern buckles, zips or webbing."""
SHEET="""Output: one landscape image, plain flat mid-grey background, soft even light, no cast shadows. Front, right side and back in a row at the same scale on one baseline, straight-on with no perspective. Full body, nothing cropped. The gear must be identical in all three views and stay on the same side of the body. Semi-realistic painterly concept art with crisp edges. No text, labels or arrows."""
PIECES="""Use the attached picture as the only source: redraw exactly the same gear, off the body. No person, no clothes.
Show each piece on its own, well apart, nothing overlapping, each from the front, side and back at the same scale:"""
PSHEET="""Pieces that hang or move are drawn hanging straight down. Add three small close-ups at the edge of the image: the strap fastening, how a pouch is attached, and one worn edge.
Output: one landscape image, plain flat mid-grey background, soft even light, no cast shadows, straight-on with no perspective, crisp edges, clear materials. Wear is painted on the surface, not into the lighting. No text, labels or arrows."""
E1=KEEP+"""
Add to the man:
1. One wide leather strap across the body, from the wearer's left shoulder down to the right hip, front and back. It is about 6 cm wide, with a strip of faded, muted rust-orange cloth stitched along it. It closes on the chest with a plain iron ring and a knotted leather end that hangs loose about 15 cm.
2. Two pouches on the strap at the right hip: one the size of two fists, one half that size. Soft sagging leather, flap tops tied with cord, each hanging from its own short loop so it can swing.
3. A thick bedroll lying level across the lower back, just above the hips, as wide as his shoulders. Rolled grey-brown wool blanket with an uneven spiral at each end, tied with two hemp cords whose loose ends hang 10 to 15 cm, and hung from the strap.
4. A short notched alder stick on a leather thong, hanging from the lower front of the strap.
Recolour the forearm wraps to the same faded rust-orange. Nothing else is orange.
"""+CLEAR+"\n"+LOOK+"\n"+SHEET
A1=KEEP+"""
Add to the woman:
1. One narrow leather strap across the body, from the wearer's left shoulder down to the right hip, front and back. It is about 4 cm wide, with a strip of dull, dark blue-teal cloth (hex 2F6F8F) stitched along it. It closes on the chest with a carved bone toggle and a loose leather end that hangs about 12 cm.
2. One flat satchel pouch at the right hip, about 20 cm wide, with a mended flap, and one small round drawstring pouch beside it. Each hangs from its own short loop so it can swing.
3. A short notched alder stick on a cord around the neck, resting on the chest.
Recolour the forearm wraps to the same dull blue-teal. It is plain dyed cloth and never glows. Nothing else is blue.
The braid hangs straight down the middle of the back, outside the tunic and over the strap. No bedroll, cloak or hood.
Her outline stays narrower and lighter than the man's.
"""+CLEAR+"\n"+LOOK+"\n"+SHEET
E2=PIECES+"""
1. The strap with its rust-orange cloth, iron ring and loose end, laid out as the loop it makes when worn.
2. The large pouch.
3. The small pouch.
4. The bedroll with its two cords and loose ends, plus one view of a rolled end.
5. The notched stick on its thong.
"""+PSHEET
A2=PIECES+"""
1. The strap with its blue-teal cloth, bone toggle and loose end, laid out as the loop it makes when worn.
2. The satchel pouch.
3. The small drawstring pouch.
4. The notched stick on its neck cord.
"""+PSHEET
S=[("Elias, gear worn",E1,"sheet"),("Alma, gear worn",A1,"sheet"),("Elias, gear pieces",E2,"model-ref"),("Alma, gear pieces",A2,"model-ref")]
raw=open(B,encoding="utf8",newline="").read(); b=json.loads(raw)
def dump(x): return json.dumps(x,indent=2,ensure_ascii=False).replace("&","\\u0026").replace("<","\\u003c").replace(">","\\u003e")+"\n"
print("round trip same:",dump(b)==raw)
assert not any(s["id"]=="worn-gear" for s in b["scenes"])
i=max(k for k,s in enumerate(b["scenes"]) if s.get("chapter")=="equipment")
b["scenes"].insert(i+1,dict(id="worn-gear",title="Worn gear: straps, pouches and bedroll",purpose="The gear Elias and Alma wear over the loose linen tunic, for the 3D models in T-1127. Paste each brief as it is, without the profile text. Make the two worn sheets first, then make the pieces from the approved worn sheet.",round="Round 3",chapter="equipment",shots=[dict(label=l,status="needed",brief=t,profile=p) for l,t,p in S]))
shutil.copy(B,"B:/Users/confo/lumb-hair/board.before-gear.json"); open(B+".tmp","w",encoding="utf8",newline="").write(dump(b)); os.replace(B+".tmp",B)
names=["1-elias-worn","2-alma-worn","3-elias-pieces","4-alma-pieces"]
for n,(l,t,p) in zip(names,S): open(D+n+".txt","w",encoding="utf8").write(t+"\n")
c=json.loads(open(B,encoding="utf8").read()); print(len(b["scenes"]),[ (x["label"],x["status"],len(x["brief"])) for s in c["scenes"] if s["id"]=="worn-gear" for x in s["shots"]])
