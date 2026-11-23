# Contact sheets (6 frames each, labelled by time only so no step ids leak) and neutral timelines for the child pass.
# Usage: python3 child_packet.py <out-folder> <video-start-s> <video-end-s> <walk-folder>:<prefix> [<walk-folder>:<prefix> ...]
# Example: python3 child_packet.py child-packet 68 250 play:main play-b:end
import re,glob,os,sys
from PIL import Image,ImageDraw
OUTD=sys.argv[1]; VA,VB=int(sys.argv[2]),int(sys.argv[3]); RUNS=[a.split(':') for a in sys.argv[4:]]
os.makedirs(OUTD,exist_ok=True)
UI=re.compile(r"^(Lesson|G\d\dC\d\dST\dJ\d.*|MAX is ready|Submit|Skip|Next|Check|C|\d+ of \d+ done.*|[0-9]|Not quite|Correct)$")
def parse(run):
    ev=[]
    for l in open(f'{run}/walk.log'):
        m=re.match(r'\s*(\d+) (\S+)\s+(.*)',l)
        if not m: continue
        t,k,v=int(m[1]),m[2],re.sub(r'^\[x\d+\] ','',m[3].strip())
        if k=='LINE' and not UI.match(v): ev.append((t,'SAID/SHOWN',v))
        elif k=='DO' and 'E_BUSY' not in v and '"ok":true' in v: ev.append((t,'CHILD','acts on the board'))
        elif k=='WRONG': ev.append((t,'CHILD','gives a wrong answer on the board'))
        elif k=='NEXT': ev.append((t,'CHILD','taps the blue arrow'))
        elif k=='PICK': ev.append((t,'CHILD','taps the button "'+v.split(' (')[0]+'"'))
        elif k=='IDLE': ev.append((t,'CHILD','does nothing for a while'))
    return ev
def frames(run,gap=12,only=None):
    out=[];last=-99;ev=[e[0] for e in parse(run)]
    for f in sorted(glob.glob(f'{run}/frames/*.png')):
        b=os.path.basename(f);m=re.match(r'(\d+)s-',b)
        if not m or re.search(r'-(btns|chips-gone)\.png',b): continue
        t=int(m[1])
        if only and not re.search(only,b): continue
        if only or t-last>=(45 if VA<t<VB else gap) or any(last<x<=t for x in ev): out.append((t,f));last=t
    return out
def sheet(fs,prefix):
    W,H=640,400;C=2;R=3;per=C*R;n=0
    for p in range(0,len(fs),per):
        g=fs[p:p+per];im=Image.new('RGB',(C*W,R*(H+30)),'white');d=ImageDraw.Draw(im)
        for i,(t,f) in enumerate(g):
            x,y=i%C*W,i//C*(H+30);im.paste(Image.open(f).convert('RGB').resize((W-4,H)),(x+2,y+28));d.text((x+4,y+6),f'{prefix} t={t}s',fill='black')
        im.save(f'{OUTD}/{prefix}-{p//per:02d}.jpg',quality=72);n+=1
    return n
for run,prefix in RUNS:
    only=None
    if not os.path.exists(f'{run}/walk.log'): continue
    A=parse(run);open(f'{OUTD}/timeline-{prefix}.txt','w').write('\n'.join(f'{t:5d} {k}: {v}' for t,k,v in A))
    F=frames(run,only=None if prefix=='main' else None); print(prefix,len(F),sheet(F,prefix))
