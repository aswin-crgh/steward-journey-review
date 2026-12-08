# Timing pass: what the walk log says about pace, from a child's side of the screen.
# Usage: python3 timing.py <walk-folder> [--slow 2] [--hold 4]
#   1. act to reply: seconds from each child act to the next line on screen (REPLY lines from walk.mjs, or worked out
#      from DO/PICK/WRONG and LINE for older logs). Past --slow seconds it is marked SLOW.
#   2. settle without a tap: a vault, snapshot or closing step followed by the next applet or beat within --hold
#      seconds and no Next tap in between (the journey moved on by itself after a thing to keep).
#   3. per-applet time: how long each applet ran, and how many child acts it took.
# Prints markdown. Copy law: hyphens only.
import re, sys, statistics

run = sys.argv[1]
arg = lambda k, d: float(sys.argv[sys.argv.index(k) + 1]) if k in sys.argv else d
SLOW, HOLD = arg('--slow', 2), arg('--hold', 4)
ev = []
for l in open(f'{run}/walk.log'):
    m = re.match(r'\s*(\d+) (\S+)\s+(.*)', l)
    if m: ev.append((int(m[1]), m[2], m[3]))
mmss = lambda s: f'{s // 60}:{s % 60:02d}'
UI = re.compile(r'^(\[x\d+\] )?(TRY SAYING|Submit|Next|Check|Lesson|MAX is ready|G\d\dC)', re.I)

# 1. act to reply
rows = [(t, v) for t, k, v in ev if k == 'REPLY']
if rows:
    reply = [(float(re.match(r'([\d.]+)s', v)[1]), t, v.split(' after ', 1)[1].replace(' SLOW', '')) for t, v in rows]
else:
    reply = []
    for i, (t, k, v) in enumerate(ev):
        if (k == 'DO' and '"ok":true' in v) or k in ('PICK', 'WRONG', 'TYPED'):
            nxt = next(((t2, v2) for t2, k2, v2 in ev[i + 1:] if k2 == 'LINE' and not UI.match(v2)), None)
            if nxt: reply.append((float(nxt[0] - t), t, f'{k} {v[:50]}'))
print(f'## Act to reply ({run})\n')
if reply:
    ds = [r[0] for r in reply]
    print(f'{len(ds)} acts. Median {statistics.median(ds):.1f} s, max {max(ds):.1f} s, {sum(d > SLOW for d in ds)} over {SLOW:g} s.\n')
    print('| At | Act | Reply after |\n|---|---|---|')
    for d, t, what in reply:
        print(f'| {mmss(t)} | {what.replace("|", "/")[:70]} | {d:.1f} s{" SLOW" if d > SLOW else ""} |')
else:
    print('No child acts found.')

# 2. settle without a tap
print('\n## Moved on by itself after a thing to keep\n')
found = 0; seen = set(); cur = None
for i, (t, k, v) in enumerate(ev):
    if k == 'APPLET': cur = v.split()[0]
    if k == 'STATE' and re.search(r'"step":"(vault|snapshot|close|math_vault)"', v):
        sk = (cur, re.search(r'"step":"([^"]+)"', v)[1])
        if sk in seen: continue
        seen.add(sk)
        nxt = next(((t2, k2, v2) for t2, k2, v2 in ev[i + 1:] if k2 in ('APPLET', 'NEXT', 'END')), None)
        if nxt and nxt[1] != 'NEXT' and nxt[0] - t <= HOLD + 60:
            step = re.search(r'"step":"([^"]+)"', v)[1]
            held = nxt[0] - t
            found += 1
            print(f'- {mmss(t)} {cur} step "{step}" held {held} s, then {nxt[1].lower()} {nxt[2][:40]} with no Next tap' + (' (under the hold)' if held <= HOLD else ''))
if not found: print('None found.')

# 3. per-applet time
print('\n## Per applet\n\n| Applet | From | Seconds | Child acts |\n|---|---|---|---|')
marks = [(t, v.split()[0]) for t, k, v in ev if k == 'APPLET'] + [(ev[-1][0], 'end')]
for (a, key), (b, _) in zip(marks, marks[1:]):
    acts = sum(1 for t, k, v in ev if a <= t < b and ((k == 'DO' and '"ok":true' in v) or k in ('PICK', 'TYPED')))
    print(f'| {key} | {mmss(a)} | {b - a} | {acts} |')
