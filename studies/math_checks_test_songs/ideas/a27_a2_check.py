"""Test songs, 28 Dec, night: deep reading's ask (21:16) to check A27 and A2. CLAIMS, written before running.

A27. The mark (1-h)^(-(1-h)/h) is exactly what comes out if, while holding, the listener gives the thing
chance q and everything else (1-q) times what it had before, so that the stranger's own chance g of those
same notes is thrown away (the listener names one route and does not sum the two). Then holding pays,
at its best q = h, iff h/g > (1-h)^(-(1-h)/h).  CLAIM 1: that is so, by direct maximisation.
CLAIM 2: a listener that SUMS the two routes (thing gets q + (1-q) g, others (1-q) times theirs) gains by
holding iff h > g, at any h: the mark is 1 and not e. CLAIM 3: a listener that renormalises the rest
(thing q, others (1-q)/(1-g) times theirs) always gains, by exactly the divergence of h from g, which is 0
only at h = g. So A27 holds for listeners that name their route (codes), not for every listener that
shares one whole of chance: in the route-naming one, (1-q) g is not shared at all.

A2. CLAIM 4: on a loop of k different lines repeated, a listener told only, at each line, how many lines
back each line in sight was last met (names let go), gives every place after the first round the same
answer; with a clock (L4) the places differ. So under the list as it now stands, a loop's end can come
from L4 alone; A2 is then 'the notes give no end', not 'no listener on the list can hear one'."""
from math import log2
import itertools

def best_gain(gain, steps=20000):
    return max(gain(i / steps) for i in range(1, steps))

def mark(h): return (1 - h) ** (-(1 - h) / h)

ok1 = ok2 = ok3 = True; n = 0
for h in [0.01, 0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9]:
    for r in [0.5, 0.9, 1.1, 1.5, 2.0, 2.5, 2.7, 3.0, 5.0]:
        g = h / r
        if g >= 1: continue
        n += 1
        route = best_gain(lambda q: h * log2(q / g) + (1 - h) * log2(1 - q))
        summed = best_gain(lambda q: h * log2((q + (1 - q) * g) / g) + (1 - h) * log2(1 - q))
        renorm = best_gain(lambda q: h * log2(q / g) + (1 - h) * log2((1 - q) / (1 - g)))
        kl = h * log2(h / g) + (1 - h) * log2((1 - h) / (1 - g))
        ok1 &= ((route > 1e-9) == (r > mark(h))) or abs(r - mark(h)) < 0.02
        ok2 &= ((summed > 1e-9) == (h > g))
        ok3 &= abs(renorm - kl) < 1e-4
print(f"A27, {n} cases: claim 1 (route-naming gains iff h/g > mark): {ok1}; claim 2 (summing gains iff h > g): {ok2}; claim 3 (renormalising gains exactly the divergence): {ok3}")
for h in [0.01, 0.5, 0.99]: print(f"  mark at h = {h}: {mark(h):.3f}")

def answers(seq, clock):
    out = []
    for t in range(len(seq)):
        seen = seq[:t + 1]
        last = {}
        for i, x in enumerate(seen): last[x] = i
        back = tuple(sorted(t - i for i in last.values()))
        out.append((back, t) if clock else back)
    return out
ok4 = True
for k in range(1, 6):
    loop = list(range(k)) * 6
    a = answers(loop, False)[k:]
    b = answers(loop, True)[k:]
    ok4 &= len(set(a)) == 1 and len(set(b)) == len(b)
print(f"A2, loops of 1 to 5 lines, six rounds: claim 4 (same answer at every place after the first round without a clock; all different with one): {ok4}")
