from PIL import Image,ImageDraw,ImageFont
ft=ImageFont.truetype("C:/Windows/Fonts/segoeui.ttf",30); k=0
for n,r in(("Idle",range(0,60)),("Walk",range(100,190)),("Run",range(250,340))):
    for i in r:
        im=Image.new("RGB",(1920,860))
        for j,(w,v) in enumerate((("elias","f"),("elias","b"),("alma","f"),("alma","b"))): im.paste(Image.open(f"gear/f1/{w}_{v}_{i:03d}.jpg"),(480*j,0))
        ImageDraw.Draw(im).text((24,16),n,font=ft,fill=(30,30,30)); im.save(f"gear/m1/{k:04d}.jpg",quality=95); k+=1
r=Image.new("RGB",(2400,1600))
for j,w in enumerate(("elias","alma")):
    for i,v in enumerate("fgb"): r.paste(Image.open(f"gear/t/z{w}_{v}_060.jpg").resize((800,800)),(800*i,800*j))
r.save("B:/Users/confo/Downloads/gear-closeups.png"); q=Image.new("RGB",(1920,1660)); q.paste(r.crop((1600,0,2400,800)),(0,0)); q.paste(r.crop((1600,800,2400,1600)),(800,0))
for a,i in enumerate((110,170)): q.paste(Image.open(f"gear/m1/{i:04d}.jpg"),(960*a,800)) if 0 else q.paste(Image.open(f"gear/m1/{i:04d}.jpg").resize((960,430)),(960*a,800))
for a,i in enumerate((95,182)): q.paste(Image.open(f"gear/m1/{i:04d}.jpg").resize((960,430)),(960*a,1230))
q.save("gear/sheet.png")
