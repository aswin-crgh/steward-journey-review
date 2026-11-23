import sys
from PIL import Image,ImageDraw
out=sys.argv[1]; fs=sys.argv[2:]
W,H=640,400; im=Image.new('RGB',(2*W,2*(H+24)),'white'); d=ImageDraw.Draw(im)
for i,f in enumerate(fs[:4]):
    x,y=i%2*W,i//2*(H+24); im.paste(Image.open(f).convert('RGB').resize((W-4,H)),(x+2,y+22)); d.text((x+4,y+5),f.split('/')[-1][:60],fill='black')
im.save(out,quality=80)
