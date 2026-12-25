"""Two notes held as one (IDEA_two_as_one.md). Formulas window, 25 Dec 2026, by the writer's word: harmony.

MADE-UP frames and bars only; it opens no song. No table of chords and no table of intervals: every figure is worked
from two whole numbers.

Two notes whose periods are as a : b (lowest terms) come round together after a cycles of one and b of the other.
  ONE  = log2 a + log2 b   bits: said as one repeating pattern (how many cycles of each)
  TWO  = log2 q            bits: said apart (the second note's place among the q pitches the listener chooses from)
  HELD = the least of the two. The pair is one thing when a * b < q.
The ratio a : b of a sounding interval is the simplest one (least a * b) within the ear's tolerance. The tolerance
(20 cents) and the largest b tried (32) are research vectors' and test songs' constants, taken here by their names.
The same object reads two rhythms sounding at once: a notes of one voice against b of the other.
Run: python3 two_as_one.py
"""
from math import log2, gcd
from fractions import Fraction as Fr
TOL = 20.0; QMAX = 32

def cents(r): return 1200 * log2(float(r))
def simplest(c):
    """the ratio a/b >= 1 with least a*b within TOL cents of an interval of c cents (c >= 0)"""
    best = None
    for b in range(1, QMAX + 1):
        lo = int(b * 2 ** ((c - TOL) / 1200)); 
        for a in range(max(b, lo), int(b * 2 ** ((c + TOL) / 1200)) + 2):
            if gcd(a, b) == 1 and abs(cents(Fr(a, b)) - c) <= TOL and (best is None or a * b < best[0] * best[1]): best = (a, b)
    return best
def one(c): a, b = simplest(abs(c)); return log2(a) + log2(b), (a, b)
def held(c, q): o, r = one(c); return (o, "one", r) if o < log2(q) else (log2(q), "two", r)

if __name__ == "__main__":
    print("-- pairs that are ONE thing, by how many pitches the listener chooses from (a*b < q), up to three octaves")
    allr = sorted({Fr(a, b) for b in range(1, 17) for a in range(b, 8 * b + 1) if gcd(a, b) == 1}, key=lambda r: (r.numerator * r.denominator, r))
    for q in (4, 7, 10, 15, 24, 36):
        print("   q = %2d (apart: %.2f bits): %s" % (q, log2(q), " ".join("%d/%d" % (r.numerator, r.denominator) for r in allr if r.numerator * r.denominator < q and r <= 8)))
    print("\n-- a made-up frame: one relation (3:2) repeated four times, folded into the octave, over two octaves: q = 10 places")
    frame = sorted(Fr(3, 2) ** k / 2 ** int(log2(float(Fr(3, 2) ** k))) for k in range(5))
    print("   the frame: " + "  ".join("%s (%.0f cents)" % (r, cents(r)) for r in frame))
    q = 10; G = [frame[0] * 2, frame[1] * 2, frame[3] * 2, frame[2] * 2]        # the bar 1 2 4 3, in the upper octave
    print("   the bar 1 2 4 3 in the upper octave: " + "  ".join(str(r) for r in G) + "; all four apart from a held note: %.2f bits" % (4 * log2(q)))
    for u in frame:
        rows = [held(cents(x / u), q) for x in G]
        print("   held note %-6s under it: %s | in all %.2f bits, %d of 4 held as one" % (u, "  ".join("%d:%d %s %.2f" % (r[0], r[1], w, c) for c, w, r in rows), sum(c for c, _, _ in rows), sum(1 for _, w, _ in rows if w == "one")))
    print("\n-- the same frame over three octaves (q = 15): the fourth becomes one thing")
    for u in frame:
        rows = [held(cents(x / u), 15) for x in G]
        print("   held note %-6s: in all %.2f bits, %d of 4 held as one" % (u, sum(c for c, _, _ in rows), sum(1 for _, w, _ in rows if w == "one")))
    print("\n-- two voices of the frame moving together at a fixed distance in places (q = 10): bits a note to hold the pair")
    two = [f * o for o in (1, 2) for f in frame]
    for d in range(0, 8):
        cs = [held(cents(two[i + d] / two[i]), q) for i in range(len(two) - d)]
        print("   %d place%s apart: %.2f bits a note; held as one in %d of %d positions; ratios %s" % (d, "" if d == 1 else "s", sum(c for c, _, _ in cs) / len(cs), sum(1 for _, w, _ in cs if w == "one"), len(cs),
              " ".join(sorted({"%d:%d" % r for _, _, r in cs}))))
    print("\n-- BUILD_6 could not tell these apart: the bar 1 2 4 3 with itself under it, and with itself turned over under it (q = 10)")
    for nm, under in (("the same bar", [1, 2, 4, 3]), ("turned over", [4, 3, 1, 2]), ("backwards", [3, 4, 2, 1]), ("the same bar, five places down (an octave)", [-4, -3, -1, -2]), ("the same bar, three places down", [-2, -1, 1, 0])):
        place = lambda p: frame[(p - 1) % 5] * Fr(2) ** ((p - 1) // 5)
        cs = [held(abs(cents(place(x) / place(y))), q) for x, y in zip([1, 2, 4, 3], under)]
        print("   %-42s %s | %.2f bits to hold the four pairs" % (nm + ":", "  ".join("%d:%d %s %.2f" % (r[0], r[1], w, c) for c, w, r in cs), sum(c for c, _, _ in cs)))
    print("\n-- two rhythms sounding at once: a notes of one voice against b of the other, held as one pattern")
    for a, b in ((1, 1), (2, 1), (4, 1), (3, 1), (3, 2), (4, 3), (5, 4), (8, 1)):
        print("   %d against %d: %.2f bits" % (a, b, log2(a) + log2(b)))
    print("\n-- twelve equal steps, heard with the ear's tolerance of %d cents: the simplest ratio of each step" % TOL)
    print("   " + "  ".join("%d:%d/%d(%.1f)" % (s, *simplest(100.0 * s), log2(simplest(100.0 * s)[0] * simplest(100.0 * s)[1])) for s in range(0, 13)))
