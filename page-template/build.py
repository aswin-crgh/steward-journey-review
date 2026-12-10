# Build the review page, its Markdown copy and the owner's file from cards and sections.
# Usage: python3 build.py <review-folder> "<page title>"
# Reads, inside <review-folder>/page/:
#   cards.py      C = [ {card}, ... ] and, optional, SHORT, THEMES, START, OPEN_QUESTIONS, ORDER, INTRO, MD_TITLE, SEARCH (see cards.example.py).
#                 findings.py is read instead when there is no cards.py (reviews built before 2026-12-08).
#   body.html     the page sections, with these placeholders: %%WRONG%% (sections.html), %%SHORT%%, %%THEMES%%,
#                 %%START%%, %%OPENQ%%, %%TABLE%% (tags by source), and counts %%N%% %%FLAGS%% %%NEAR%% %%BREACH%% %%RULED%%
#                 %%CONFIG%% %%NORULE%% %%UNPROVEN%% %%HUMAN%% %%CLAUDE%% %%BOTH%%. Start from body.reviewer.html or the
#                 example-review body.
#   sections.html optional: wrong answers, tropes, words, reduced flow (a walk review)
#   after.html    optional: sections after the cards (e.g. "What this review covers")
#   owner.json    optional: {"file": "...-review-for-Name.html", "replace": [["from", "to"], ...], "leaks": ["word", ...]}
# and head.html, tail.html from this folder. Card images and embeds are paths relative to <review-folder> and page/.
#
# Card fields (REVIEW-STANDARD.md section 4):
#   required  id, sev (flag | near), beat, title, status, why, fix, rules, prov, buckets (one or more of vcc | ds | story)
#   reviewer  src (human | claude | both), says (the reviewer's pointer as written, with what each box and arrow asks for)
#   optional  hears (what plays today), img, img2 (a second screen or the reviewer's sketch), code, embed [(path, caption)],
#             overrides (the rule or Content Canvas default the fix goes against), pointer (general pointer id, e.g. P13)
#   walk      t (time in the walk), tag (journey | pattern | law), lens (child | cadence | config | trope | design | timing)
# Old bucket keys still read: vcd -> vcc, ui -> ds, content -> story.
# Writes page/review.html (a whole page), page/review.artifact.html (the same page for an Artifact, no doctype or head),
# <review-folder>/<folder name>.md, and the owner's file when owner.json is there.
import base64, io, html, json, os, re, sys, importlib.util
from PIL import Image

ROOT = os.path.abspath(sys.argv[1]); TITLE = sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda *a: os.path.join(ROOT, 'page', *a)
src = P('cards.py') if os.path.exists(P('cards.py')) else P('findings.py')
spec = importlib.util.spec_from_file_location('cards', src); M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
C = M.C
SHORT, THEMES, START, OPENQ, ORDER = (getattr(M, k, d) for k, d in
                                      (('SHORT', ''), ('THEMES', []), ('START', []), ('OPEN_QUESTIONS', ''), ('ORDER', [])))
E = html.escape

def img(p):
    im = Image.open(os.path.join(ROOT, p)).convert('RGB'); w = min(900, im.width); im = im.resize((w, int(im.height * w / im.width)))
    b = io.BytesIO(); im.save(b, 'JPEG', quality=68, optimize=True)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()

ST = {'breach': 'Breach', 'ruled': 'Ruled by the owner, still bites a child', 'config': 'Config gap', 'direction': "Reviewer's direction", 'norule': 'No rule covers it', 'unproven': 'Unproven'}
TG = {'journey': 'Journey fix', 'pattern': 'Pattern', 'law': 'Law gap'}
LN = {'child': 'Child', 'cadence': 'Cadence', 'config': 'Config', 'trope': 'Trope', 'design': 'Design', 'timing': 'Timing'}
BK = {'vcc': 'VCC', 'ds': 'Design system', 'story': 'Story/pedagogy'}
OLD = {'vcd': 'vcc', 'ui': 'ds', 'content': 'story'}
SRC = {'both': 'Found by both', 'human': 'Reviewer', 'claude': 'Claude'}
SEV = {'flag': 'Flag', 'near': 'Near flag'}
for c in C: c['buckets'] = list(dict.fromkeys(OLD.get(b, b) for b in c.get('buckets') or []))

def rank(c):
    s = {'flag': 0, 'near': 1}[c['sev']]
    if not ORDER: return (0, s)
    b = c['beat'].split(',')[0].split(' ')[0]
    for i, o in enumerate(ORDER):
        if b.startswith(o): return (i, s)
    return (len(ORDER), s)
C = sorted(C, key=rank)

cards = []
for c in C:
    alt = f'Screen at {c["t"]} in beat {c["beat"]}' if c.get('t') else c['title']
    pic = ''
    if c.get('img'):
        pic = f'<figure class="shot"><img loading="lazy" src="{img(c["img"])}" alt="{E(alt)}"></figure>'
        if c.get('img2'): pic += f'<figure class="shot"><img loading="lazy" src="{img(c["img2"])}" alt="{E(c["title"])}, second image"></figure>'
    elif c.get('code'): pic = f'<pre class="code">{E(c["code"])}</pre>'
    models = ''.join(f'<figure class="model"><iframe src="{E(u)}" title="{E(cap)}" loading="lazy"></iframe><figcaption>{E(cap)} <a href="{E(u)}" target="_blank" rel="noopener">Open full size</a></figcaption></figure>' for u, cap in c.get('embed') or [])
    says = f'<blockquote class="says"><span>Reviewer\'s pointer</span>{E(c["says"])}</blockquote>' if c.get('says') else ''
    hears = f'<p class="hears"><span>Today</span> {E(c["hears"])}</p>' if c.get('hears') else ''
    ovr = f'<p class="ovr"><b>Override.</b> {E(c["overrides"])}</p>' if c.get('overrides') else ''
    chips = ''.join(f'<span class="chip b-{b}">{BK[b]}</span>' for b in c['buckets']) + f'<span class="chip s-{c["status"]}">{ST[c["status"]]}</span>'
    if c.get('tag'): chips += f'<span class="chip">{TG[c["tag"]]}</span>'
    if c.get('lens'): chips += f'<span class="chip">{LN[c["lens"]]} pass</span>'
    if c.get('pointer'): chips += f'<span class="chip">General pointer {E(c["pointer"])}</span>'
    srcchip = f'<span class="src s-{c["src"]}">{SRC[c["src"]]}</span>' if c.get('src') else ''
    where = E(c['beat']) + (' at ' + E(c['t']) if c.get('t') else '')
    data = ' '.join(f'data-{k}="{E(str(c.get(k, "")))}"' for k in ('sev', 'status', 'tag', 'lens', 'src'))
    cards.append(f'''<article class="card {c['sev']}" id="{E(c['id'])}" {data} data-b="{' '.join(c['buckets'])}">
<div class="meta"><span class="cid">{E(c['id'])}</span><span class="where">{where}</span>{srcchip}</div>
<h3>{E(c['title'])}</h3><div class="chips">{chips}</div>
<div class="grid{'' if pic else ' solo'}"><div class="left">{pic}</div><div class="right">{says}{hears}
<p><b>Why it matters.</b> {E(c['why'])}</p><p><b>Fix.</b> {E(c['fix'])}</p>{ovr}
<p class="small"><b>Rules:</b> <code>{E(c['rules'])}</code></p><p class="small"><b>Proof:</b> {E(c['prov'])}</p></div></div>{models}</article>''')
if not cards:
    cards = ['<div class="panel empty"><p><b>No pointers yet.</b> Each pointer becomes a card here: the reviewer\'s words, checked against the journey, with a fix, its tags and the rule it rests on.</p></div>']

cnt = lambda f: sum(1 for c in C if f(c))
n = lambda k, v: str(cnt(lambda c: c.get(k) == v))
filters = [('all', 'All'), ('sev:flag', 'Flags'), ('sev:near', 'Near flags')] + [(f'b:{k}', v) for k, v in BK.items()]
if any(c.get('src') for c in C): filters += [(f'src:{k}', v) for k, v in SRC.items() if any(c.get('src') == k for c in C)]
filters += [(f'status:{k}', v.split(',')[0]) for k, v in ST.items() if any(c['status'] == k for c in C)]
if any(c.get('lens') for c in C): filters += [(f'lens:{k}', v) for k, v in LN.items() if any(c.get('lens') == k for c in C)]
if any(c.get('tag') == 'pattern' for c in C): filters += [('tag:pattern', 'Pattern')]
bar = ''.join(f'<button class="f" data-k="{k}" aria-pressed="{"true" if k == "all" else "false"}">{v}</button>' for k, v in filters)
tab = ''.join(f'<tr><td>{BK[b]}</td>' + ''.join(f'<td>{cnt(lambda c, b=b, s=s: b in c["buckets"] and c.get("src") == s)}</td>' for s in ('both', 'human', 'claude')) +
              f'<td><b>{cnt(lambda c, b=b: b in c["buckets"])}</b></td></tr>' for b in BK)
sections = open(P('sections.html')).read() if os.path.exists(P('sections.html')) else ''
body = open(P('body.html')).read().replace('%%WRONG%%', sections)
for k, v in {'N': len(C), 'FLAGS': n('sev', 'flag'), 'NEAR': n('sev', 'near'), 'BREACH': n('status', 'breach'), 'RULED': n('status', 'ruled'),
             'CONFIG': n('status', 'config'), 'NORULE': n('status', 'norule'), 'UNPROVEN': n('status', 'unproven'),
             'HUMAN': n('src', 'human'), 'CLAUDE': n('src', 'claude'), 'BOTH': n('src', 'both'), 'TABLE': tab,
             'SHORT': E(SHORT) or '<i>Written once the review is complete.</i>',
             'THEMES': ''.join(f'<li><b>{E(a)}</b> {E(b)}</li>' for a, b in THEMES),
             'START': ''.join(f'<li><b>{E(a)}</b> {E(b)}</li>' for a, b in START) or '<li><i>Written once the review is complete.</i></li>',
             'OPENQ': E(OPENQ)}.items():
    body = body.replace(f'%%{k}%%', str(v))
SEARCH = getattr(M, 'SEARCH', '')  # optional: the page's claude:search description, set right after its <title>
out = (open(os.path.join(HERE, 'head.html')).read().replace('%%TITLE%%', E(TITLE)).replace('</title>', '</title>\n' + (f'<meta name="claude:search" content="{E(SEARCH)}">' if SEARCH else ''), 1) + body +
       open(os.path.join(HERE, 'tail.html')).read().replace('%%FILTERS%%', bar).replace('%%CARDS%%', '\n'.join(cards))
       .replace('%%AFTER%%', open(P('after.html')).read() if os.path.exists(P('after.html')) else ''))
FIT = ('\n<script>/* each embedded model takes its own height */\ndocument.querySelectorAll(".model iframe").forEach(f=>{const fit=()=>{try{'
       'const h=f.contentDocument.documentElement.scrollHeight;if(h>200)f.style.height=(h+4)+"px"}catch(e){}};f.addEventListener("load",()=>'
       '{fit();setTimeout(fit,600)});addEventListener("resize",fit)});\n</script>') if any(c.get('embed') for c in C) else ''
doc = lambda s: '<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">\n' + s.replace('</style>', '</style></head><body>', 1) + FIT + '\n</body></html>\n'
text = lambda s: re.sub(r'data:image[^"]+', '', s)
dash = lambda s: len(re.findall('[–—]', text(s)))

open(P('review.html'), 'w').write(doc(out))
open(P('review.artifact.html'), 'w').write(out + FIT + '\n')
print('page', os.path.getsize(P('review.html')) // 1024, 'KB, cards', len(C), 'flags', n('sev', 'flag'), 'near', n('sev', 'near'), 'dashes', dash(out))

# ---------- the Markdown copy: same cards, same order ----------
MD = os.path.join(ROOT, os.path.basename(ROOT) + '.md')
INTRO = getattr(M, 'INTRO', [])  # optional: lines under the .md title (the build reviewed, the review doc, the share link)
md = [f'# {getattr(M, "MD_TITLE", TITLE)}', ''] + ([*INTRO, ''] if INTRO else []) + ['## The short version', '', SHORT or '_Written once the review is complete._', '']
md += [f'- **{a}** {b}' for a, b in THEMES] + ([''] if THEMES else [])
md += ['| Tag | Cards |', '|---|---|'] + [f'| {v} | {cnt(lambda c, b=b: b in c["buckets"])} |' for b, v in BK.items()] + ['']
md += [f'{len(C)} cards: {n("src", "human")} from the reviewer, {n("src", "claude")} from Claude, {n("src", "both")} found by both. A card can carry more than one tag.', '',
       '## Where to start', '']
md += ([f'{i}. **{a}** {b}' for i, (a, b) in enumerate(START, 1)] or ['_Written once the review is complete._']) + ['']
if OPENQ: md += [OPENQ, '']
md += ['## Tags', '', '- **VCC**: visual content communication, how the board shows and moves the idea, in step with the voice.',
       '- **Design system**: Content Canvas components, states, tokens and layout rules.',
       '- **Story/pedagogy**: what is said and taught, in what order: words, voice, characters, questions and taps, flow.', '',
       '## Pointers', '', '| Card | Beat | Tags | Severity | Title |', '|---|---|---|---|---|']
md += [f'| [{c["id"]}](#{c["id"].lower()}) | {c["beat"]} | {", ".join(BK[b] for b in c["buckets"])} | {SEV[c["sev"]]} | {c["title"].replace("|", "/")} |' for c in C]
for c in C:
    md += ['', f'### {c["id"]}', '', f'**{c["title"]}**', '',
           f'Beat {c["beat"]} · {", ".join(BK[b] for b in c["buckets"])} · {SEV[c["sev"]]} · {ST[c["status"]]}' + (f' · general pointer {c["pointer"]}' if c.get('pointer') else ''), '']
    for k in ('img', 'img2'):
        if c.get(k): md += [f'![{c["id"]}]({c[k]})', '']
    if c.get('code'): md += ['```', c['code'], '```', '']
    for u, cap in c.get('embed') or []: md += [f'**Model:** [{os.path.basename(u)}](page/{u}): {cap}', '']
    if c.get('says'): md += [f'> **Reviewer\'s pointer.** {c["says"]}', '']
    if c.get('hears'): md += [f'**Today.** {c["hears"]}', '']
    md += [f'**Why it matters.** {c["why"]}', '', f'**Fix.** {c["fix"]}', '']
    if c.get('overrides'): md += [f'**Override.** {c["overrides"]}', '']
    md += [f'**Rules:** `{c["rules"]}`', '', f'**Proof:** {c["prov"]}']
open(MD, 'w').write('\n'.join(md) + '\n')
print('md', os.path.basename(MD), 'dashes', dash('\n'.join(md)))

# ---------- the owner's file ----------
if os.path.exists(P('owner.json')):
    O = json.load(open(P('owner.json'))); s = out.replace('Ruled by the owner, still bites a child', 'Ruled by you, still bites a child')
    s = re.sub(r'<meta name="claude:viewport-fit-sides"[^>]*>\n?', '', s)
    for a, b in O.get('replace', []): s = s.replace(a, b)
    open(P(O['file']), 'w').write(doc(s))
    leaks = sorted(set(w for w in O.get('leaks', []) + ['walk.log', 'net.log', 'live.json', '.scratch', '/Users'] if w in text(s)))
    print('owner file', O['file'], os.path.getsize(P(O['file'])) // 1024, 'KB, dashes', dash(s), 'leaks', leaks)
