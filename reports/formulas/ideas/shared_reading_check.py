"""Counts for SHARED_one_tune_two_accounts.md: test songs' made-up tunes and two of mine, read by the plain
listener on test songs' code scale (a new note costs log2(26) bits, as in their unit_learner_check.py).

Made-up tunes only; no song is opened. A tune is a string of letters. The listener's bar is tried at 1, 2, 4 and
8 notes and the cheapest carving is kept (BUILD_3). "Turned over" is taken about the middle of the tune's own range.
Run: python3 shared_reading_check.py     (about a minute)
"""
import random, statistics as st
from math import log2
import plain_listener_check as P

RANGE = 26

def setup(notes):
    lo, hi = min(notes), max(notes)
    T = lambda x: tuple(lo + hi - p for p in x)
    P.CH = (("e", P.E), ("t", T), ("b", P.Bk), ("tb", lambda x: T(P.Bk(x))))

def bars_of(notes, p): return [tuple(notes[i * p:(i + 1) * p]) for i in range(len(notes) // p)]

def read(notes, p):
    setup(notes); P.FRESH = p * log2(RANGE); bb = bars_of(notes, p)
    L1, r1 = P.run(bb); L2, r2 = P.run(bb, start=L1); Lu, ru = P.run(bb, start=L1.used_only())
    paid = sum(a[0] for a in r1); news = sum(a[0] for a in r2); newsu = sum(a[0] for a in ru)
    lu = [a[0] - b[0] for a, b in zip(r1, ru)]; kinds = len({L1.key((b,)) for b in bb})
    return dict(paid=paid, learned=paid - news, und=paid - newsu, rote=newsu - news, und2=sum(lu[len(bb) // 2:]), kinds=kinds, X=sum(a[5] for a in r1))

def paid_only(notes, p):
    setup(notes); P.FRESH = p * log2(RANGE); return sum(a[0] for a in P.run(bars_of(notes, p))[1])

def worth(notes, p, unit=4, n=300, seed=1):
    rng = random.Random(seed); parts = [notes[i:i + unit] for i in range(0, len(notes), unit)]; xs = []
    for _ in range(n):
        q = parts[:]; rng.shuffle(q); xs.append(paid_only([x for part in q for x in part], p))
    return st.mean(xs) - paid_only(notes, p)

FORMS = {'G': 'abdc', 'T': 'dcab', 'B': 'cdba', 'R': 'bacd'}
TUNES = [("test songs' JOB_B song", 'abcd abce fgfg fgfh abcd abci fgfg fgfd'), ("test songs' difference first", 'dabc eabc gfgf hfgf dabc iabc gfgf dfgf'),
         ("test songs' loop", 'abcd ' * 8), ("test songs' noise", 'abcd efgh ijkl mnop qrst uvwx yzAB CDEF'),
         ("formulas' first song", ' '.join(FORMS[c] for c in 'GTGTBRGTBRBRGTGG')), ("formulas' third song", ' '.join(FORMS[c] for c in 'GTGTBRGTBRGRGTBT'))]

if __name__ == "__main__":
    for name, s in TUNES:
        letters = s.replace(' ', ''); notes = [ord(c) - 96 if c.islower() else ord(c) - 64 + 26 for c in letters]
        print("== %s (%d notes): %s" % (name, len(notes), s.strip()))
        rs = {p: read(notes, p) for p in (1, 2, 4, 8)}; best = min(rs, key=lambda p: rs[p]['paid'])
        for p, r in rs.items():
            print("   bars of %d%s: Paid %.1f; kinds of figure in the tune %d (room for 4); Learned %.1f = understood %.1f + rote %.1f; understood in the second half %.1f; crossings %d" % (
                  p, " (cheapest)" if p == best else "", r['paid'], r['kinds'], r['learned'], r['und'], r['rote'], r['und2'], r['X']))
        print("   order worth of its 4-note lines, at the cheapest carving: %+.1f" % worth(notes, best))
    # BUILD_5: the same tunes with likeness in part switched on
    for cap, fam in ((4, False), (6, False), (4, True)):
        P.PART = True; P.CAP = cap; P.FAMILY = fam
        print("== likeness in part on; room for %d; near-alike figures %s" % (cap, "share a place" if fam else "each take a place"))
        for name, s in TUNES:
            letters = s.replace(' ', ''); notes = [ord(c) - 96 if c.islower() else ord(c) - 64 + 26 for c in letters]
            rs = {p: read(notes, p) for p in (1, 2, 4, 8)}; best = min(rs, key=lambda p: rs[p]['paid']); r = rs[best]; r4 = rs[4]
            print("   %-30s cheapest: bars of %d, Paid %.1f | at bars of 4: Paid %.1f; Learned %.1f = understood %.1f + rote %.1f; understood in the second half %.1f" % (
                  name, best, r['paid'], r4['paid'], r4['learned'], r4['und'], r4['rote'], r4['und2']))
    P.PART = False; P.CAP = 4; P.FAMILY = False
