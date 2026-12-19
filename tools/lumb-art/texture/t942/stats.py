import sys
from PIL import Image
import numpy as np
d=sys.argv[1]
o=sys.argv[2]
for n in ['Fence_Wood','Slate_Roof']:
    for k in ['Albedo','Normal','Mask']:
        im=Image.open(f'{d}/{n}_{k}.png')
        a=np.asarray(im,dtype=float)/255
        print(n,k,a.mean((0,1)).round(3),a.std((0,1)).round(3),a.min((0,1)).round(2),a.max((0,1)).round(2))
        if k!='Mask': im.resize((512,512)).save(f'{o}/{n}_{k}_old.png')
