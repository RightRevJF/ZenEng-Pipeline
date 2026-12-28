"""one_state_guard.py: deep reading's guard against small likenesses, b > log2(n L), put beside the page's own prices
(28 Dec; deep reading's question of 00:55: "does log2(n L) stand up as the guard at the page's own prices, or does the
price for a returning unit already pay some of it?").

b on the page: what a unit met again spares against the same unit new.  A new unit of m notes costs
log2(N + 1) + m (log2 K + 1); the same unit met from a stored one of count c costs log2((N + 1) / c) - log2 given.
The log2(N + 1) is in both, so   b = m (log2 K + 1) + log2 c + log2 given,   with no N, no n and no L in it.
Prices as one_state_changes2.py, K = 7 (the fresh tunes' seven pitch classes).  Made-up units; and the two units from
test songs' first-draw tunes 6 and 7 that the cheapest cutting took.  No song is opened.
"""
import math
import one_state_changes2 as C2

C2.K = 7
PER = math.log2(7) + 1


def spare(u, s):
    g = C2.given(tuple(u), tuple(s))
    return len(u) * PER + math.log2(g) if g > 0 else float("-inf")


if __name__ == "__main__":
    ask = math.log2(16 * 12)
    print("What each likeness spares, bits: by deep reading's count (log2 7 a note, less the way) and at the page's prices.")
    print("Asked at the distance of A B C A's return (16 notes heard, 12 back): %.1f bits\n" % ask)
    rows = (("two notes the same", (1, 3), (1, 3), 5.6), ("three notes the same", (1, 3, 6), (1, 3, 6), 8.4),
            ("four notes the same", (1, 0, 3, 2), (1, 0, 3, 2), 11.2), ("three notes alike by steps", (0, 2, 5), (1, 3, 6), 4.6),
            ("four notes, one changed", (1, 0, 3, 5), (1, 0, 3, 2), 3.8), ("five notes, one changed", (3, 6, 3, 4, 1), (1, 6, 3, 4, 1), 6.3),
            ("seven notes, one changed", (0, 6, 2, 5, 1, 4, 2), (0, 3, 2, 5, 1, 4, 2), None))
    print("   %-28s %12s %10s   %s" % ("likeness", "deep reading", "the page", "at the page's prices"))
    for name, u, s, dr in rows:
        b = spare(u, s)
        print("   %-28s %12s %10.2f   %s" % (name, "%.1f" % dr if dr else "-", b, "passes" if b > ask else "does not pass"))
    print("   a single note the same       %12s %10.2f   does not pass" % ("2.8", spare((3,), (3,))))

    print("\nDoes the number of units kept enter the choice between met and new?  The same pair after N other units:")
    for N in (1, 3, 10, 30):
        others = [tuple((i * 3 + j * 2) % 7 for j in range(5)) for i in range(N - 1)]
        base = [(1, 3, 6)] + others
        z0 = C2.chance_units(base)
        met = C2.chance_units(base + [(0, 2, 5)]) / z0
        # the same unit priced as new by hand: 1 / (n + 1) x K^-3 x 2^-3
        new = (1.0 / (len(base) + 1)) * 7 ** -3 * 0.5 ** 3
        print("   N = %2d: met-or-new %.2f bits, new alone %.2f, spared %.2f" % (len(base), -math.log2(met), -math.log2(new), math.log2(met / new)))

    print("\nThe two units the cheapest cutting took on test songs' first draw:")
    b6, ask6 = spare((0, 2, 5), (1, 3, 6)), math.log2(11 * 8)
    print("   tune 6: 0 2 5 heard as 1 3 6 moved, 8 notes back with 11 heard: spares %.2f, asked %.2f: %s" % (b6, ask6, "passes" if b6 > ask6 else "does not pass"))
    b7 = spare((0, 6, 2, 5, 1, 4, 2), (0, 3, 2, 5, 1, 4, 2)); bB = spare((5, 1, 4, 2), (5, 1, 4, 2)); ask7 = math.log2(16 * 8)
    print("   tune 7: seven notes with one changed spare %.2f; the returning line alone, four notes the same, %.2f; asked %.2f" % (b7, bB, ask7))
    print("           the longer is the stronger by %.2f bits.  What the three added notes spare, %.2f, is under what is asked." % (b7 - bB, b7 - bB))
