# Build the review page and the owner's file from cards and sections.
# Usage: python3 build.py <review-folder> "<page title>"
# Reads, inside <review-folder>/page/:
#   findings.py   C = [ {card}, ... ]  (see findings.example.py)
#   body.html     the page sections, with %%WRONG%% where sections.html goes and %%FLAGS%% style counts
#   sections.html optional: wrong answers, tropes, words, reduced flow
#   owner.json    optional: {"file": "...-review-for-Name.html", "replace": [["from", "to"], ...], "leaks": ["word", ...]}
# and head.html, tail.html from this folder. Card images are paths relative to <review-folder>.
# Optional card fields: buckets (a list of vcd | ui | content), src (both | human | claude, for a review merged with a
# human reviewer's play) and says (the human reviewer's pointer, quoted as written). Filters for them appear only when used.
# Writes <review-folder>/page/review.html (for the private artifact) and the owner's file next to it.
import base64, io, html, json, os, re, sys, importlib.util
from PIL import Image

ROOT = os.path.abspath(sys.argv[1]); TITLE = sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda *a: os.path.join(ROOT, 'page', *a)
spec = importlib.util.spec_from_file_location('findings', P('findings.py')); F = importlib.util.module_from_spec(spec); spec.loader.exec_module(F); C = F.C
E = html.escape

def img(p):
    im = Image.open(os.path.join(ROOT, p)).convert('RGB'); im = im.resize((900, int(im.height * 900 / im.width)))
    b = io.BytesIO(); im.save(b, 'JPEG', quality=68, optimize=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()

ST = {'breach': 'Breach', 'ruled': 'Ruled by the owner, still bites a child', 'config': 'Config gap', 'direction': "Reviewer's direction", 'norule': 'No rule covers it', 'unproven': 'Unproven'}
TG = {'journey': 'Journey fix', 'pattern': 'Pattern', 'law': 'Law gap'}
LN = {'child': 'Child', 'cadence': 'Cadence', 'config': 'Config', 'trope': 'Trope', 'design': 'Design', 'timing': 'Timing'}
BK = {'vcd': 'Visual design', 'ui': 'UI', 'content': 'Content and story'}
SRC = {'both': 'Found by both', 'human': 'Reviewer', 'claude': 'Claude'}
C = sorted(C, key=lambda c: {'flag': 0, 'near': 1}[c['sev']])
cards = []
for c in C:
    pic = ''
    if c.get('img'): pic = f'<figure class="shot"><img loading="lazy" src="{img(c["img"])}" alt="Screen at {E(c["t"])} in beat {E(c["beat"])}"></figure>'
    elif c.get('code'): pic = f'<pre class="code">{E(c["code"])}</pre>'
    hears = f'<p class="hears"><span>Heard</span> {E(c["hears"])}</p>' if c.get('hears') else ''
    says = f'<blockquote class="says"><span>Reviewer\'s pointer</span>{E(c["says"])}</blockquote>' if c.get('says') else ''
    bks = c.get('buckets') or []
    bchips = ''.join(f'<span class="chip b-{b}">{BK[b]}</span>' for b in bks)
    srcchip = f'<span class="src s-{c["src"]}">{SRC[c["src"]]}</span>' if c.get('src') else ''
    cards.append(f'''<article class="card {c['sev']}" id="{c['id']}" data-sev="{c['sev']}" data-status="{c['status']}" data-tag="{c['tag']}" data-lens="{c['lens']}" data-b="{' '.join(bks)}" data-src="{c.get('src', '')}">
<div class="meta"><span class="cid">{c['id']}</span><span class="where">{E(c['beat'])}{' at ' + E(c['t']) if c['t'] else ''}</span>{srcchip}</div>
<h3>{E(c['title'])}</h3>
<div class="chips"><span class="chip s-{c['status']}">{ST[c['status']]}</span><span class="chip">{TG[c['tag']]}</span><span class="chip">{LN[c['lens']]} pass</span>{bchips}</div>
<div class="grid"><div class="left">{pic}</div><div class="right">{says}{hears}
<p><b>Why it seems wrong.</b> {E(c['why'])}</p><p><b>Possible fix.</b> {E(c['fix'])}</p>
<p class="small"><b>Rules:</b> <code>{E(c['rules'])}</code></p><p class="small"><b>Proof:</b> {E(c['prov'])}</p></div></div></article>''')

n = lambda k, v: str(sum(1 for c in C if c.get(k) == v))
extra = ''
if any(c.get('buckets') for c in C): extra += ''.join(f'<button class="f" data-k="b:{k}" aria-pressed="false">{v}</button>' for k, v in BK.items())
if any(c.get('src') for c in C): extra += ''.join(f'<button class="f" data-k="src:{k}" aria-pressed="false">{v}</button>' for k, v in SRC.items())
sections = open(P('sections.html')).read() if os.path.exists(P('sections.html')) else ''
out = open(os.path.join(HERE, 'head.html')).read().replace('%%TITLE%%', E(TITLE)) + open(P('body.html')).read().replace('%%WRONG%%', sections) + open(os.path.join(HERE, 'tail.html')).read().replace('%%CARDS%%', '\n'.join(cards)).replace('<span id="n"></span>', extra + '<span id="n"></span>', 1)
for k, v in [('FLAGS', n('sev', 'flag')), ('NEAR', n('sev', 'near')), ('BREACH', n('status', 'breach')), ('RULED', n('status', 'ruled')), ('CONFIG', n('status', 'config')), ('NORULE', n('status', 'norule')), ('UNPROVEN', n('status', 'unproven'))]:
    out = out.replace(f'%%{k}%%', v)
doc = lambda s: '<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">\n' + s.replace('</style>', '</style></head><body>', 1) + '\n</body></html>\n'
text = lambda s: re.sub(r'data:image[^"]+', '', s)

open(P('review.html'), 'w').write(doc(out))
print('page', os.path.getsize(P('review.html')) // 1024, 'KB, cards', len(C), 'flags', n('sev', 'flag'), 'near', n('sev', 'near'),
      'dashes', len(re.findall('[\u2013\u2014]', text(out))))

if os.path.exists(P('owner.json')):
    O = json.load(open(P('owner.json'))); s = out.replace('Ruled by the owner, still bites a child', 'Ruled by you, still bites a child')
    s = re.sub(r'<meta name="claude:viewport-fit-sides"[^>]*>\n?', '', s)
    for a, b in O.get('replace', []): s = s.replace(a, b)
    open(P(O['file']), 'w').write(doc(s))
    leaks = sorted(set(w for w in O.get('leaks', []) + ['walk.log', 'net.log', 'live.json', '.scratch', '/Users'] if w in text(s)))
    print('owner file', O['file'], os.path.getsize(P(O['file'])) // 1024, 'KB, dashes', len(re.findall('[\u2013\u2014]', text(s))), 'leaks', leaks)
