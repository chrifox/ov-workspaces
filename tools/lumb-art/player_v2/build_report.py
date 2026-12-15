import base64, io, os, shutil
from PIL import Image
S="B:/Users/confo/ov-workspace/projects/lumb/refs/player_v2/shots/"; D="B:/Users/confo/Downloads/PlayerRebuild/shots/"; os.makedirs(D,exist_ok=True)
M="B:/Users/confo/Downloads/Alma/matched/"
items=[
("1. Colour matching (Alma skin and hair toward Elias)",M+"before_after.png","Approved earlier."),
("2. Elias v6: side profile (full body)",S+"v8/v8_male_body_side.png","Rest pose. Head over the shoulders, short bridge collar between head and body."),
("3. Alma v6: side profile (full body)",S+"v8/v8_female_body_side.png","Head moved back so her neck opening sits over the torso neck opening; no long diagonal collar any more."),
("4. Alma v6: neck side",S+"v8/v8_female_neck_side.png","3-ring collar, Body material, UVs on a dedicated skin strip."),
("5. Alma v6: neck back (braid)",S+"v8/v8_female_neck_back.png","Head braid bridges down to the body braid. The braid sleeve between them is a flat-colour placeholder (no weave): paint or sculpt it."),
("6. Elias v6: neck front",S+"v8/v8_male_neck_front.png","Short collar; still shaded dark under the beard (baked chin shadow in the head texture)."),
("7. Elias v6: neck back",S+"v8/v8_male_neck_back.png","Small tan sliver on the upper back below the collar is a texture mark, not geometry (not removed)."),
("8. Pose test, Elias (Mixamo clips)",S+"v7/v7_male_poses.png","Top front, bottom side: rest, kneel, kneel end, bow aim, axe swings. World-direction retarget (the old local-rotation copy twisted limbs on the untouched original rig too)."),
("9. Pose test, Alma (Mixamo clips)",S+"v7/v7_female_poses.png","Same clips."),
("10. Elias v8: neck side",S+"v8/v8_male_neck_side.png","Collar texture now continues the head and body skin; no horizontal bands."),
("11. Alma v8: neck front",S+"v8/v8_female_neck_front.png","Continuous skin; faint soft edge at the collar top and mild streaks remain (head texture neck edge)."),
]
html=['<!doctype html><meta charset=utf-8><title>Player models v2 - process</title><style>body{font:15px system-ui;background:#16181c;color:#ddd;max-width:1300px;margin:auto;padding:20px}img{max-width:100%;border:1px solid #333}h2{margin-top:36px}code{background:#222;padding:1px 4px}li{margin:3px 0}</style><h1>Elias and Alma v2: process</h1>']
html.append('''<h2>State (v8; installed in Unity on branch player-models-v2, nothing committed)</h2><ul>
<li><b>Bridge collar:</b> 3 edge loops between the head neck loop and the body neck loop, Body material, angle-matched loops, smoothed normals (0 verts with a crease above 30 deg at either end), weights blended Head/Neck to Neck/Spine2 and clamped to 4 influences.</li>
<li><b>Alma:</b> head translated back 0.057 BU (about 10 cm at 1.75 m) so the neck openings stack; Head and HeadTop_End bones moved with it. Torso is no longer bent.</li>
<li><b>Collar UVs:</b> a 1024x96 px strip painted into an unused rectangle of the body albedo/mask/normal textures (continues the body texture upward and the head texture downward, crossfaded; albedo, mask and normal).</li>
<li><b>Checks:</b> 65 bones, rest axes 0 of 65 differ from the original on both characters, max 4 influences, weights sum to 1, 0 zero-area triangles, rendered with backface culling on: no holes at the collar.</li>
<li><b>Not done:</b> hair cards, LODs, sockets. Braid sleeve is a flat placeholder; Elias front collar is dark and Alma collar top has a faint edge (hand paint pass).</li></ul>''')
for t,p,c in items:
    im=Image.open(p).convert("RGB"); im.thumbnail((2000,2000)); b=io.BytesIO(); im.save(b,"JPEG",quality=86)
    shutil.copy(p,D+os.path.basename(os.path.dirname(p))+"_"+os.path.basename(p))
    html.append(f'<h2>{t}</h2><p>{c}</p><img src="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}">')
open("B:/Users/confo/Downloads/PlayerRebuild_report.html","w",encoding="utf-8").write("\n".join(html))
print(os.path.getsize("B:/Users/confo/Downloads/PlayerRebuild_report.html")//1024,"KB")
