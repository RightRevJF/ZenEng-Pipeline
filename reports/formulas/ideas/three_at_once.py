"""Three or more notes held at once (IDEA_many_as_one.md). Formulas window, 26 Dec 2026: harmony, seventh step.

MADE-UP frames only; it opens no song. No table of chords and no table of intervals: every figure is worked from whole
numbers. It leans on two_as_one.py (the pair, the ear's tolerance of 20 cents and the limit of 32, taken from research
vectors and test songs by name).

Notes sounding together, the lowest taken as given. Three ways to hold them, and the least is taken:
  APART    every other note by its place: (k - 1) * log2 n, n the pitches in play
  LINKED   a chain of pairs: each note joined to some note already held, by the pair's price (log2 a + log2 b) or, if
           that is dearer, by its place. The cheapest such chain is the least spanning tree of the notes.
  ALL ONE  one repeating pattern: the frequencies as whole numbers x : y : z in lowest terms, log2 x + log2 y + log2 z
Run: python3 three_at_once.py
"""
import itertools
from math import log2, gcd
from functools import reduce
import two_as_one as TA

def pair(c):                       # (bits, (a, b)) for an interval of c cents
    a, b = TA.simplest(abs(c)); return log2(a) + log2(b), (a, b)
def all_one(cs, top=48):
    """the whole numbers x1 <= x2 <= ... of least product whose every pair is within the ear's tolerance; None if none"""
    cs = sorted(cs); best = None
    for x in range(1, top + 1):
        xs = [x]
        for c in cs[1:]:
            y = round(x * 2 ** ((c - cs[0]) / 1200)); xs.append(y)
        if any(abs(TA.cents(xs[j] / xs[i]) - (cs[j] - cs[i])) > TA.TOL for i in range(len(xs)) for j in range(i + 1, len(xs))): continue
        g = reduce(gcd, xs); xs = [v // g for v in xs]; pr = 1
        for v in xs: pr *= v
        if best is None or pr < best[0]: best = (pr, tuple(xs))
    return (log2(best[0]), best[1]) if best else (None, None)
def linked(cs, n):
    """least spanning tree; an edge costs the pair's price or a place, whichever is less. Returns (bits, edges)"""
    k = len(cs); inn = {0}; tot = 0.0; edges = []
    w = lambda i, j: min(pair(cs[j] - cs[i])[0], log2(n))
    while len(inn) < k:
        c, i, j = min((w(i, j), i, j) for i in inn for j in range(k) if j not in inn)
        how = "%d:%d" % tuple(reversed(sorted(pair(cs[j] - cs[i])[1]))) if pair(cs[j] - cs[i])[0] < log2(n) else "a place"
        tot += c; inn.add(j); edges.append((i, j, how, c))
    return tot, edges
def held(cs, n):
    cs = sorted(cs); ap = (len(cs) - 1) * log2(n); lk, edges = linked(cs, n); ao, xs = all_one(cs)
    ways = {"apart": ap, "linked": lk}
    if ao is not None: ways["all one"] = ao
    w = min(ways, key=lambda k: (ways[k], k != "apart")); return ways[w], w, ways, edges, xs

if __name__ == "__main__":
    print("-- one set by hand: steps 0, 4, 7 of twelve equal steps, n = 12 pitches in play (a place: %.2f bits)" % log2(12))
    h, w, ways, edges, xs = held([0, 400, 700], 12)
    for i, j in ((0, 1), (0, 2), (1, 2)):
        c = [0, 400, 700]; b, r = pair(c[j] - c[i]); print("   the pair of steps %d and %d: %d cents, taken as %d:%d, %.2f bits" % (c[i] // 100, c[j] // 100, c[j] - c[i], max(r), min(r), b))
    print("   apart %.2f; linked %.2f (%s); all one %s = %.2f -> held %.2f, %s" % (ways["apart"], ways["linked"], ", ".join("%s" % e[2] for e in edges), ":".join(map(str, xs)), ways["all one"], h, w))
    for n in (7, 12, 24):
        print("\n-- every set of three among twelve equal steps, lowest note given, within two octaves; n = %d (apart: %.2f)" % (n, 2 * log2(n)))
        rows = []
        for i, j in itertools.combinations(range(1, 25), 2):
            h, w, ways, edges, xs = held([0, 100 * i, 100 * j], n); rows.append((h, i, j, w, ways, edges, xs))
        rows.sort(key=lambda r: (round(r[0], 6), r[2], r[1]))
        one = [r for r in rows if r[0] < 2 * log2(n) - 1e-9]
        print("   %d of %d sets cost less than apart. The cheapest sixteen:" % (len(one), len(rows)))
        for h, i, j, w, ways, edges, xs in rows[:16]:
            print("      steps 0 %2d %2d: %.2f bits, %-7s (linked %.2f by %s; all one %s)" % (i, j, h, w, ways["linked"], ", ".join(e[2] for e in edges), ("%s = %.2f" % (":".join(map(str, xs)), ways["all one"])) if xs else "none"))
        inoct = [r for r in rows if r[2] < 12]
        print("   within one octave, the cheapest eight: " + "; ".join("0 %d %d: %.2f %s" % (i, j, h, w) for h, i, j, w, *_ in inoct[:8]))
    print("\n-- the frame of BUILD_7 (3:2 repeated, seven notes, exact ratios) over two octaves; n = 14")
    import held_note_under as H
    notes = [H.pitch(d) for d in range(0, 14)]; rows = []
    for a, b, c in itertools.combinations(range(14), 3):
        cs = [TA.cents(notes[a]), TA.cents(notes[b]), TA.cents(notes[c])]; h, w, ways, edges, xs = held(cs, 14); rows.append((h, (a, b, c), w, edges, xs))
    rows.sort(key=lambda r: (round(r[0], 6), r[1])); print("   %d of %d sets cost less than apart (%.2f). The cheapest ten:" % (sum(1 for r in rows if r[0] < 2 * log2(14) - 1e-9), len(rows), 2 * log2(14)))
    for h, pl, w, edges, xs in rows[:10]: print("      places %s: %.2f bits, %s (%s)" % (pl, h, w, ", ".join(e[2] for e in edges)))
    print("\n-- four at once, twelve equal steps, n = 24: the cheapest ten within an octave and a half")
    rows = []
    for i, j, k in itertools.combinations(range(1, 19), 3):
        h, w, ways, edges, xs = held([0, 100 * i, 100 * j, 100 * k], 24); rows.append((h, (0, i, j, k), w, ways, xs))
    rows.sort(key=lambda r: (round(r[0], 6), r[1]))
    for h, st_, w, ways, xs in rows[:10]: print("      steps %s: %.2f bits, %s (linked %.2f; all one %s)" % (st_, h, w, ways["linked"], ("%s = %.2f" % (":".join(map(str, xs)), ways["all one"])) if xs else "none"))

def two_held_count():
    """two notes held under a whole tune (the tunes and frame of BUILD_7): each note of the tune joins whichever is cheaper"""
    import random, statistics as st, collections
    import held_note_under as H
    from fractions import Fraction as Fr
    res = []; links = collections.Counter(); rest_in = 0; rest_and = collections.Counter()
    for e in range(7):
        for s in range(30):
            L = H.tune(random.Random(1000 * e + s), e); q = len({d for ln in L for d, _ in ln}); place = log2(q)
            notes = [H.pitch(d) for ln in L for d, _ in ln]
            def sv(us): return sum(place - min([place] + [H.one(x, u)[0] for u in us]) for x in notes)
            one1 = max(range(7), key=lambda c: sv([H.FRAME[c] / 2]))
            best = max(itertools.combinations(range(7), 2), key=lambda p: sv([H.FRAME[p[0]] / 2, H.FRAME[p[1]] / 2]) - min(place, H.one(max(H.FRAME[p[0]], H.FRAME[p[1]]) / 2, min(H.FRAME[p[0]], H.FRAME[p[1]]) / 2)[0]))
            u = [H.FRAME[best[0]] / 2, H.FRAME[best[1]] / 2]; own = min(place, H.one(max(u), min(u))[0])
            res.append((sv([H.FRAME[one1] / 2]), sv(u), own)); d = abs(H.LINK[best[0]] - H.LINK[best[1]]); links[d] += 1
            rc = H.rest_class(L); rest_in += rc in best
            if rc in best:
                o = best[0] if best[1] == rc else best[1]; rest_and[H.LINK[o] - H.LINK[rc]] += 1
    md = st.median
    print("\n-- two notes held under a whole tune (210 made-up tunes of BUILD_7; the second held note pays its pair with the first)")
    print("   one held note saves a median %.1f bits; the best two save %.1f, and the second costs %.2f to hold with the first: %.1f more in all" % (md([r[0] for r in res]), md([r[1] for r in res]), md([r[2] for r in res]), md([r[1] - r[2] - r[0] for r in res])))
    print("   the two held notes are apart, in links of the chain: " + "; ".join("%d link%s: %d tunes" % (k, "" if k == 1 else "s", v) for k, v in sorted(links.items())))
    print("   the tune's rest is one of the two in %d of 210; the other is then, in links from the rest: %s" % (rest_in, "; ".join("%+d: %d" % (k, v) for k, v in sorted(rest_and.items()))))

if __name__ == "__main__":
    two_held_count()
