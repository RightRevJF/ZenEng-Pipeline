"""draw_border.py (test songs, 28 Dec): the twenty border tunes, drawn by RULE_border.md (committed at 03e52874 before this
script was run).  The pair conditions are draw.py's own (imported functions, unchanged).  No listener is run here."""
import json, random, sys
sys.argv = sys.argv[:1]                      # draw.py reads its seed from argv; keep its module-level draw from overwriting files
import importlib.util
spec = importlib.util.spec_from_file_location('d', 'draw.py'); src = open('draw.py').read()
# take only the definitions from draw.py (everything before its draw of tunes), so no tune file is rewritten
defs = src.split("patterns = ['ABCA']")[0]
D = {}; exec(compile(defs, 'draw.py (definitions)', 'exec'), D)
CENTS, ok_self, ok_pair = D['CENTS'], D['ok_self'], D['ok_pair']
rng = random.Random(20261230)
tunes = []
for n in range(1, 21):
    kept = rng.sample(CENTS, 2); rest = [c for c in CENTS if c not in kept]
    lines = []
    for name in 'ABCD':
        while True:
            l = [rng.choice(kept)]
            while len(l) < 4:
                c = rng.choice(rest)
                if c != l[-1]: l.append(c)
            if ok_self(l) and all(ok_pair(l, m) for m in lines): break
        lines.append(l)
    notes = [[1, c, 0] for l in lines for c in l]
    tunes.append(dict(tune=n, pattern='ABCD', kept=kept, lines=dict(zip('ABCD', lines)), notes=notes,
                      true_line_ends=[4, 8, 12, 16], true_borders_inside=[4, 8, 12]))
for t in tunes:
    ls = list(t['lines'].values()); k = t['kept']
    assert all(l[0] in k for l in ls) and all(c not in k for l in ls for c in l[1:])
    assert all(ok_self(l) for l in ls) and all(ok_pair(a, b) for i, a in enumerate(ls) for b in ls[i + 1:])
    assert len(t['notes']) == 16 and all(x[0] == 1 and x[2] == 0 for x in t['notes'])
json.dump(dict(rule='RULE_border.md at 03e52874', seed=20261230, tunes=tunes), open('tunes_border.json', 'w'), indent=1)
print('20 border tunes written; all conditions checked.')
for t in tunes: print(t['tune'], 'kept', t['kept'], ' '.join('%s=%s' % (a, b) for a, b in t['lines'].items()))
rep = [(t['tune'], i + 1) for t in tunes for i in range(15) if t['notes'][i][1] == t['notes'][i + 1][1]]
print('pitch repeated across a line boundary:', rep or 'none')
