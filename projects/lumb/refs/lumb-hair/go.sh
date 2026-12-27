. ./env.sh; O=B:/Users/confo/lumb-hair; rm -f renders/sw/[ae]v_*.png
j(){ blend swing2.py -- $1 $2 $O/out/$3_braid.npz $O/renders/sw/$4 $5 $6 $7 $8 | grep -E "tip|pinned|Error|line"; }
export TH=3
for r in "0 45" "45 90"; do set -- $r; j $A/PlayerFemale.fbx $A/Female/female_ alma av_ $1 $2 .815 .32 & j $A/PlayerMale.fbx $A/Male/male_ elias ev_ $1 $2 .85 .2 & done; wait
python - <<'P'
from PIL import Image
r=Image.new('RGB',(560*4,1400))
for k,w in enumerate(('av_','ev_')):
    for i,f in enumerate((0,14,24,46)): r.paste(Image.open('renders/sw/%s%03d.png'%(w,f)).convert('RGB'),(560*i,700*k))
r.save('renders/swing3.png')
P
