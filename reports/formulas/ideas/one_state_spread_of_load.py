"""one_state_spread_of_load.py: a check of first principles' NOTE_where_W_belongs, section 2, on my own build.
(30 Dec, 01:50 ET wake.  A check of another window's count; not an idea page.)

THE CLAIM CHECKED.  Among the 101 lines of six different notes with 7 dear pairs (A40's twins), let the load at a place
be the surprise there plus the unsureness there, under the singer's habit of A36.  "Of two lines with the same total
load, the one that spreads it more evenly is the easier, for EVERY strain that bends upward" (Hardy, Littlewood and
Polya; Karamata).  "This alone orders 63 to 71 in 100 of the pairs, and W agrees with it on 93 to 100 in 100 of those,
over four values of theta."

HOW IT IS BUILT HERE.  At a place with m notes left, choosing a note that has k of the remaining notes above it makes k
dear pairs, so its chance is q^k / (1 + q + ... + q^(m-1)), q = 2^(-theta).  The surprise is -log2 of that; the
unsureness is the entropy of that choice, which depends on m alone.  "More evenly" is majorisation of the six loads.
W = -(sum over places of unsureness x surprise) is deep reading's.

EXPECTED (first principles' figures, not a forecast of mine): between 63 and 71 in 100 ordered; W agreeing on 93 to
100 in 100 of those.  I do not know its four values of theta; I take 0.5, 1, 1.5 and 2 and say so.
MINE, by hand, before the count: every twin has the same total load and the same unsureness at each place (an
identity); and no pair is ordered BOTH ways unless the two have the same six loads in another order.
No song is opened.  Made-up lines only.

THE RESULT (run once, 30 Dec 01:52 ET, after the file was committed at 06b44a4a7).  First principles' count holds.
  theta 0.5: 3,462 of 5,050 pairs ordered (68.6 in 100); W agrees on 95.9 in 100 of them.
  theta 1, 1.5, 2: 3,585 ordered (71.0 in 100); W agrees on 92.4, 92.6, 92.2 in 100.
  (First principles: 63 to 71, and 93 to 100, at its own four values of theta, which I do not know.  Mine fall inside
  the first range and a little under the second at theta of 1 and more.)
  The identities hold: one total load, the same unsureness at each place, 101 different W.  No pair is ordered both
  ways.  Best by W 5 3 0 1 2 4, worst 0 3 5 4 2 1, as deep reading has them, at every theta.
  NOTED: in 4 to 8 pairs of every 100 that EVERY upward-bending strain orders, W alone orders them the other way.
  So W by itself is not the order of strain; it is one term of it, as first principles' section 3 says.
"""
import itertools, math


def places(x, theta):
    q = 2.0 ** (-theta)
    rem = sorted(x); out = []
    for v in x:
        m = len(rem); k = sum(1 for u in rem if u > v)
        z = sum(q ** i for i in range(m))
        s = -math.log2(q ** k / z)
        H = -sum((q ** i / z) * math.log2(q ** i / z) for i in range(m))
        out.append((s, H)); rem.remove(v)
    return out


def majorised_by(a, b):
    """a is spread at least as evenly as b (same total): every partial sum of a's largest is <= b's."""
    sa, sb = sorted(a, reverse=True), sorted(b, reverse=True)
    ca = cb = 0.0
    for p, r in zip(sa, sb):
        ca += p; cb += r
        if ca > cb + 1e-9: return False
    return True


if __name__ == "__main__":
    dear = lambda x: sum(1 for s in range(6) for t in range(s + 1, 6) if x[s] < x[t])
    B = [x for x in itertools.permutations(range(6)) if dear(x) == 7]
    for theta in (0.5, 1.0, 1.5, 2.0):
        P = {x: places(x, theta) for x in B}
        load = {x: [s + H for s, H in P[x]] for x in B}
        W = {x: -sum(s * H for s, H in P[x]) for x in B}
        tot = {round(sum(load[x]), 9) for x in B}
        sameH = len({tuple(round(H, 9) for _, H in P[x]) for x in B}) == 1
        ordered = both = agree = pairs = 0
        for i, x in enumerate(B):
            for y in B[i + 1:]:
                pairs += 1
                a, b = majorised_by(load[x], load[y]), majorised_by(load[y], load[x])
                if a and b: both += 1
                elif a or b:
                    ordered += 1
                    easy, hard = (x, y) if a else (y, x)
                    agree += W[easy] > W[hard]
        best, worst = max(B, key=W.get), min(B, key=W.get)
        print(f"theta {theta}: one total load {len(tot) == 1}; same unsureness at each place {sameH}; distinct W {len({round(v, 9) for v in W.values()})};"
              f" ordered {ordered} of {pairs} ({100 * ordered / pairs:.1f} in 100); same loads reordered {both};"
              f" W agrees on {100 * agree / ordered:.1f} in 100; best by W {best}, worst {worst}")
