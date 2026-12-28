"""draw.py (test songs, 27 Dec): the twenty fresh tunes, drawn by RULE.md (committed at 4b1d8bda before this script was run).
No listener is run here.  Output: tunes.json."""
import json, random, sys
# seed and output file: 20261228 -> tunes.json (first draw); 20261229 -> tunes_2.json (second draw, RULE.md addendum)
SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 20261228
OUT = sys.argv[2] if len(sys.argv) > 2 else 'tunes.json'
CENTS = [0, 200, 400, 500, 700, 900, 1100]
EXCLUDED = [[0, 200, 400, 500], [700, 500, 900, 1100], [300, 800, 100, 600], [1000, 250, 650, 1200],
            [0, 300, 700, 200], [900, 400, 1100, 600], [500, 1000, 150, 800]]
rng = random.Random(SEED)
def steps(l): return tuple(b - a for a, b in zip(l, l[1:]))
def forms(l):
    """the line's four ways, in places and in steps: as it was, backwards, turned over, both"""
    p = tuple(l); inv = tuple(-x for x in p)
    s = steps(l)
    places = {p, p[::-1], inv, inv[::-1]}
    st = {s, tuple(-x for x in s[::-1]), tuple(-x for x in s), s[::-1]}   # steps of: as is, backwards, turned over, both
    return places, st
def one_apart(a, b): return len(a) == len(b) and sum(x != y for x, y in zip(a, b)) == 1
def pairs(l): return {(a, b) for a, b in zip(l, l[1:])}
def same_way(a, b):
    pa, sa = forms(a); return tuple(b) in pa or steps(b) in sa
def ok_self(l):
    """a line must not equal its own backwards, turned over or both, in places or in steps
    (the first run of this script tested this through sets, which could never fail; mended before the tunes were handed over)"""
    p = tuple(l); inv = tuple(-x for x in p); s = steps(l)
    other_places = [p[::-1], inv, inv[::-1]]
    other_steps = [tuple(-x for x in s[::-1]), tuple(-x for x in s), s[::-1]]
    return p not in other_places and s not in other_steps
def ok_pair(a, b):
    if same_way(a, b) or same_way(b, a): return False
    if one_apart(a, b) or one_apart(steps(a), steps(b)): return False
    if pairs(a) & pairs(b): return False
    if a[:2] == b[:2]: return False
    return True
def draw_line(prev_lines):
    while True:
        l = [rng.choice(CENTS)]
        while len(l) < 4:
            c = rng.choice(CENTS)
            if c != l[-1]: l.append(c)
        if l in EXCLUDED or not ok_self(l): continue
        if all(ok_pair(l, m) for m in prev_lines): return l
patterns = ['ABCA'] * 4 + ['ABCB'] * 3 + ['ABCC'] * 3 + ['ABCD'] * 10
tunes = []
for n, pat in enumerate(patterns, 1):
    lines = {}
    for name in 'ABCD':
        if name in pat and name not in lines:
            lines[name] = draw_line(list(lines.values()))
    seq = [lines[x] for x in pat]
    notes = [[1, c, 0] for l in seq for c in l]
    tunes.append(dict(tune=n, pattern=pat, lines={k: v for k, v in lines.items()}, notes=notes, true_line_ends=[4, 8, 12, 16]))
# checks: every condition of RULE.md, again, on the result
for t in tunes:
    ls = list(t['lines'].values())
    assert all(ok_self(l) for l in ls) and all(l not in EXCLUDED for l in ls)
    assert all(ok_pair(a, b) for i, a in enumerate(ls) for b in ls[i + 1:])
    assert all(n[0] == 1 and n[2] == 0 for n in t['notes']) and len(t['notes']) == 16
json.dump(dict(rule='RULE.md at 4b1d8bda (and its addendum for the second draw)', seed=SEED, tunes=tunes), open(OUT, 'w'), indent=1)
print('20 tunes written; all conditions checked.')
for t in tunes: print(t['tune'], t['pattern'], ' '.join('%s=%s' % (k, v) for k, v in t['lines'].items()))
rep = [(t['tune'], i + 1) for t in tunes for i in range(15) if t['notes'][i][1] == t['notes'][i + 1][1]]
print('pitch repeated across a line boundary (allowed by the rule; reported):', rep or 'none')
