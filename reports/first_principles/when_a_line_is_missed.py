"""when_a_line_is_missed.py: the count for RULE_when_a_line_is_missed.md, written before it may be run.
31 Dec 2026, first principles. NOT RUN on the 505. It waits for judging research's reading of A52, A54 and A55 (the maintainer, 30 Dec 23:06).
`python3 when_a_line_is_missed.py`        tries the parts on two lines worked by hand (nothing of the 505).
`python3 when_a_line_is_missed.py --run`  the count itself, once, when it is allowed.

A line: six different notes, 0 to 5. A song: A A B A, A of 1 dear pair (5 lines), B of 7 (101 lines): 505 songs.
A miss: one note, not the first, falls one place nearer to the note before it; the next is sung true.
How often: in proportion to the size of the move missed ("size"), or every move alike ("even", reported beside it).
Heard: if two neighbours have become one note. Let go: otherwise.
  (a) what a miss does to the cost, on the average: with dear pairs; and with the full body (dear pairs; height x place; steps; squared steps), four numbers.
  (b) the share of a line's misses that are let go.
Reported beside: the carried way (the whole rest of the line goes with the missed note).
A song's number is the sum over its four lines (for b: over its lines' misses). Exact fractions throughout, so a tie is a tie."""
import sys, itertools
from fractions import Fraction as Q
from collections import Counter
def dear(l): return sum(1 for i, j in itertools.combinations(range(len(l)), 2) if l[i] < l[j])
def body(l): return (dear(l), sum(h * (i + 1) for i, h in enumerate(l)), sum(abs(a - b) for a, b in zip(l, l[1:])), sum((a - b) ** 2 for a, b in zip(l, l[1:])))
def misses(l, carried=False, even=False):
    for i in range(1, len(l)):
        d = l[i] - l[i - 1]
        if d == 0: continue
        s = -1 if d > 0 else 1
        m = l[:i] + ((l[i] + s,) + l[i + 1:] if not carried else tuple(x + s for x in l[i:]))
        yield m, (1 if even else abs(d))
def heard(m): return any(a == b for a, b in zip(m, m[1:]))
def numbers(l, **k):
    W = 0; A = [0, 0, 0, 0]; go = 0; b0 = body(l)
    for m, w in misses(l, **k):
        W += w; bm = body(m); A = [x + w * (y - z) for x, y, z in zip(A, bm, b0)]; go += 0 if heard(m) else w
    return W, tuple(A), go
def song(A, B, **k):
    a, b = numbers(A, **k), numbers(B, **k); W = 3 * a[0] + b[0]
    return tuple(Q(3 * x + y, W) for x, y in zip(a[1], b[1])), Q(3 * a[2] + b[2], W)
def cost(A, B):   # the full cost of the song as written, with the steps between its lines (the recount of 30 December)
    L = [A, A, B, A]; c = [sum(v) for v in zip(*map(body, L))]; j = [abs(p[-1] - q[0]) for p, q in zip(L, L[1:])]
    return c[0], c[1], c[2] + sum(j), c[3] + sum(x * x for x in j)
def kinds(vals): return len(set(vals))
def parted(vals, pairs): return sum(vals[i] != vals[j] for i, j in pairs), len(pairs)
def turned(l): return tuple(5 - x for x in reversed(l))
if '--run' not in sys.argv:
    l = (0, 2, 1)      # by hand: 2 falls to 1 (move of 2): 0 1 1, heard; 1 rises to 2 (move of 1): 0 2 2, heard
    assert sorted(misses(l)) == [((0, 1, 1), 2), ((0, 2, 2), 1)] and numbers(l)[2] == 0
    l = (0, 3, 1)      # 3 falls to 2: 0 2 1, let go, weight 3; 1 rises to 2: 0 3 2, let go, weight 2
    assert sorted(misses(l)) == [((0, 2, 1), 3), ((0, 3, 2), 2)] and numbers(l) == (5, (0, 3 * -2 + 2 * 3, 3 * -2 + 2 * -1, 3 * (5 - 13) + 2 * (10 - 13)), 5)
    assert sorted(misses(l, carried=True)) == [((0, 2, 0), 3), ((0, 3, 2), 2)]
    print('the parts agree with two lines worked by hand. The 505 have not been touched.'); sys.exit()
P = list(itertools.permutations(range(6))); As = [l for l in P if dear(l) == 1]; Bs = [l for l in P if dear(l) == 7]
S = [(a, b) for a in As for b in Bs]; assert len(S) == 505
allpairs = list(itertools.combinations(range(505), 2)); C = [cost(*s) for s in S]
twins = [(i, j) for i, j in allpairs if C[i] == C[j]]; near = [c[2] for c in C]
print('pairs of the 505:', len(allpairs), '| parted by plain nearness:', round(parted(near, allpairs)[0] / len(allpairs), 3), '| pairs alike in the whole cost:', len(twins))
for name, k in (('as in the rule', {}), ('every move alike often', {'even': True}), ('the rest carried along', {'carried': True})):
    V = [song(a, b, **k) for a, b in S]
    for what, v in (('(a) dear pairs', [x[0][0] for x in V]), ('(a) full body', [x[0] for x in V]), ('(b) let go', [x[1] for x in V])):
        p, n = parted(v, allpairs); q, m = parted(v, twins); print(f'{name:24s} {what:16s} kinds {kinds(v):4d} | parts {p / n:.3f} of all pairs | {q} of the {m} pairs alike in cost')
    n = [numbers(b, **k) for b in Bs]; t = [numbers(turned(b), **k) for b in Bs]; r = lambda x: (tuple(Q(y, x[0]) for y in x[1]), Q(x[2], x[0]))
    d = [(r(x), r(y)) for x, y, b in zip(n, t, Bs) if turned(b) != b]
    print(f'{name:24s} the last twin: parted by (a) dear pairs {sum(x[0][0] != y[0][0] for x, y in d)}, (a) full body {sum(x[0] != y[0] for x, y in d)}, (b) {sum(x[1] != y[1] for x, y in d)} of {len(d)} lines; kinds of B: (a) dear pairs {kinds([r(x)[0][0] for x in n])}, (b) {kinds([r(x)[1] for x in n])}')
for A, B in (((4, 5, 3, 2, 1, 0), (4, 5, 0, 1, 2, 3)), ((5, 3, 4, 2, 1, 0), (5, 3, 0, 1, 2, 4))):
    i = S.index((A, B)); V = [song(a, b)[1] for a, b in S]; D = [song(a, b)[0][0] for a, b in S]
    print("A53's song", A, B, '| let go', float(V[i]), 'rank from the most', sum(v > V[i] for v in V) + 1, '| downhill', float(D[i]), 'rank from the least', sum(v > D[i] for v in D) + 1, 'of 505')
