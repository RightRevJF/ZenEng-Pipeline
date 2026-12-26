"""The three parts of a line's price (BUILD_11_three_parts_of_a_line.md). Formulas window, 26 Dec 2026.

MADE-UP tunes only, by the rule and seeds below; it opens no song, and no instrument of the reading.
It imports plain_listener_check.py and read_lines.py and changes neither. The listener is set exactly as the wrapper
sets it (the moved figure on, likeness in part on, families on).

For every line i of a tune:
  NEW(i)     what the line would cost a listener who had heard nothing: the price of its notes
  PAID(i)    what it costs this listener, first hearing
  LEFT(i)    what it still costs at a second hearing begun with only what foretold rightly in the first
Then, exactly:   NEW(i) = SPARED(i) + UNDERSTOOD(i) + LEFT(i)
  SPARED(i)      = NEW(i) - PAID(i)    what the song's own earlier lines saved the listener, there and then
  UNDERSTOOD(i)  = PAID(i) - LEFT(i)   what was paid once and need not be paid again
  LEFT(i)                               what is paid every time
The wrapper's V ("understood late") is the sum of UNDERSTOOD over the second half; its BESIDE is the sum over all lines.
Run: python3 three_parts.py
"""
import random, statistics as st
from math import log2
import plain_listener_check as P
import read_lines as RL

def walk(rng, n=7):
    d = rng.randrange(2, 9); ds = [d]
    for _ in range(n - 1): d = min(9, max(0, d + rng.choice((-1, 1, -1, 1, -2, 2, 0)))); ds.append(d)
    return ds
def parts(lines):
    """lines: tuples of (place, length). Returns per line (new, paid, left)"""
    ps = sorted({p for b in lines for p, _ in b}); rank = {p: i + 1 for i, p in enumerate(ps)}
    bb = [tuple((rank[p], float(r)) for p, r in b) for b in lines]; q = len(ps); m = len({r for b in bb for _, r in b})
    P.CH = RL.changes(1, q, True); P.PER_NOTE = log2(q) + log2(m); P.PART = True; P.FAMILY = True; P.JUNK = RL.JUNK
    try:
        L1, r1 = P.run(bb); Lu, ru = P.run(bb, start=L1.used_only())
        return [(P.price_new(b), a[0], u[0]) for b, a, u in zip(bb, r1, ru)]
    finally:
        P.CH = (("e", P.E), ("t", P.T), ("b", P.Bk), ("tb", P.TB)); P.PER_NOTE = None; P.PART = False; P.FAMILY = False; P.JUNK = None
def song(rng, plan):
    K = {k: tuple(zip(walk(rng), [1, 1, 1, 1, 1, 1, 2])) for k in sorted(set(plan))}; return [K[c] for c in plan]
def split(rows):
    new = sum(r[0] for r in rows); paid = sum(r[1] for r in rows); left = sum(r[2] for r in rows); return new, new - paid, paid - left, left

if __name__ == "__main__":
    plans = ("ABCDEFGH", "AAAAAAAA", "ABCDABCD", "ABACABAD", "AABBCCDD", "ABABCDCD", "ABCDEFEF", "ABCDABCE", "ABCDABEE", "ABACADAE", "AABACADD", "ABABACAC")
    rng = random.Random(7); ex = song(rng, "ABACABAD"); rows = parts(ex)
    print("-- one made-up tune, A B A C A B A D (seed 7), line by line: new = spared + understood + left")
    for i, (c, r) in enumerate(zip("ABACABAD", rows)): print("   line %d (%s): new %.2f = spared %.2f + understood %.2f + left %.2f   (paid %.2f)" % (i + 1, c, r[0], r[0] - r[1], r[1] - r[2], r[2], r[1]))
    for nm, rr in (("the whole song", rows), ("the second half", rows[4:])): print("   %s: new %.1f = spared %.1f + understood %.1f + left %.1f" % ((nm,) + split(rr)))
    print("\n-- twelve plans, 20 made-up tunes each (medians, bits; shares of NEW in brackets)")
    print("   %-10s | the whole song: spared, understood, left          | the second half: spared, understood (V), left" % "plan")
    md = st.median
    for plan in plans:
        W = []; H2 = []
        for s in range(20):
            rows = parts(song(random.Random(900 + s), plan)); W.append(split(rows)); H2.append(split(rows[4:]))
        f = lambda X: "%6.1f (%2.0f%%) %6.1f (%2.0f%%) %6.1f (%2.0f%%)" % tuple(v for k in (1, 2, 3) for v in (md([x[k] for x in X]), 100 * md([x[k] / x[0] for x in X])))
        print("   %-10s | %s | %s" % (plan, f(W), f(H2)))
