"""After the result, not counted (judging research, 28 Dec 2026, 18:30 ET).
Formulas' question (28 Dec 12:52): do B2's moved lines go round the top of the seven classes?
Reads only records_b2.json (built by this window) and READ_B2.json (the read of record, already reported).
For each pool line p: its notes as scale degrees 0..13; its moved form; whether the steps between degree
classes (degree mod 7) are the same for both (no going round) or not; and the mean over k of
bits(moved) - bits(as it was), which equals gain(as it was) - gain(moved) since both share the control."""
import json, statistics as st, os
H = os.path.dirname(os.path.abspath(__file__))
rec = json.load(open(os.path.join(H, 'records_b2.json')))
per = json.load(open(os.path.join(H, 'READ_B2.json')))['per_record']
SCALE = [0, 200, 400, 500, 700, 900, 1100]
def deg(c):
    o, r = divmod(int(round(c)), 1200); return 7 * o + SCALE.index(r)
cls = lambda L: [(L[i + 1] % 7) - (L[i] % 7) for i in range(len(L) - 1)]
rows = []
for p in range(12):
    n = [deg(x[1]) for x in rec['F_p%02d_k1_moved' % p]['notes']]
    a, b = n[:7], n[7:14]
    same = cls(a) == cls(b)
    diffs = [per['F_p%02d_k%d_moved' % (p, k)]['bits'] - per['F_p%02d_k%d_as_it_was' % (p, k)]['bits'] for k in range(1, 9)]
    rows.append((p, b[0] - a[0], a, same, st.mean(diffs)))
    print('pool %2d  moved %+d  line %s  class steps kept: %-5s  moved - as it was, mean of 8: %5.1f bits' % (p, b[0] - a[0], a, same, st.mean(diffs)))
kept = [r[4] for r in rows if r[3]]; rnd = [r[4] for r in rows if not r[3]]
print('go round: %d of 12; mean cost of going round %.1f bits (n=%d); not going round %s' % (len(rnd), st.mean(rnd), len(rnd), kept))
