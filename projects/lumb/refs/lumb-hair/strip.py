import sys
from PIL import Image
p,o,*n=sys.argv[1:]; I=[Image.open(p+x+".png").convert("RGB") for x in n]; W,H=I[0].size
r=Image.new("RGB",(W*len(I),H)); [r.paste(im,(W*i,0)) for i,im in enumerate(I)]; r.save(o)
