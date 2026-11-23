import sys
from PIL import Image
out=sys.argv[1]; fs=sys.argv[2:]
W,H=1000,625; im=Image.new('RGB',(W,2*H+14),'white')
for i,f in enumerate(fs[:2]): im.paste(Image.open(f).convert('RGB').resize((W,H)),(0,i*(H+14)))
im.save(out,quality=85)
