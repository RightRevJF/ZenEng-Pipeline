"""one_state_pace.py: deep reading's "the same at every speed", checked on made-up patterns (27 Dec; the maintainer's
ruling of 19:10, point 5: the late-return row first, then say whether it is a sixth object or a yardstick).

    least pace at i :   s(i) = the largest, over every earlier place j (the beginning included), of
                               ( W(i) - W(j) ) / ( T(i) - T(j) )        bits over beats

W(i) is what has been paid up to i and T(i) the beats up to the end of i.  Deep reading's page was written AFTER the
second reading's result and is marked so; so is this check.  Nothing here is a forecast.

Part 1  the page's own prices, the lines given (one_state_changes2.py, K = 16; a letter is a made-up four-note line,
        its last note held two beats: five beats a line).  The late-return row first.
Part 2  deep reading's claim that a tank with a pipe of c bits a beat and no ceiling is dry after i exactly when
        s(i) <= c: checked by running such a tank on 2,000 random made-up rows.  It could fail.
Part 3  the cuts NOT given: Paid note by note from the sum over the readings (one_state_walk.py, every reading held),
        with and without the told sign for a long note.  Where does s stand lower than before and after?
No song is opened.  Not in any instrument.
"""
import math, random
import one_state_changes2 as C2

LINE = {"A": (0, 4, 1, 6), "B": (3, 3, 9, 2), "C": (7, 2, 8, 8), "D": (5, 11, 4, 10), "E": (9, 1, 13, 5), "F": (12, 12, 6, 15)}


def pace(W, T):
    """s(i) for i = 1..n, and the place j the largest stretch starts from.  W and T are running totals with W[0] = T[0] = 0."""
    out = []
    for i in range(1, len(W)):
        best = max(range(i), key=lambda j: (W[i] - W[j]) / (T[i] - T[j]))
        out.append(((W[i] - W[best]) / (T[i] - T[best]), best))
    return out


def line_prices(pat):
    C2.K = 16
    tot = [0.0] + [-math.log2(C2.chance_units([LINE[c] for c in pat[:t]])) for t in range(1, len(pat) + 1)]
    return tot


def dry(W, T, c):
    """A tank with no ceiling: what is paid at a place arrives as that place begins and c bits a beat are put away."""
    q, out = 0.0, []
    for i in range(1, len(W)):
        q = max(0.0, q + (W[i] - W[i - 1]) - c * (T[i] - T[i - 1]))
        out.append(q <= 1e-12)
    return out


if __name__ == "__main__":
    print("PART 1.  The page's prices, the lines given.  s after each line, bits a beat (a * where the largest stretch is not the whole tune so far)")
    rows = (("A B C A", "ABCA", None), ("A B C D A", "ABCDA", None), ("A B C D E F A", "ABCDEFA", None),
            ("A B C B", "ABCB", None), ("A B C C", "ABCC", None), ("A B C A D", "ABCAD", None),
            ("A B C A, five beats of rest, D", "ABCAD", 4), ("A A A A", "AAAA", None), ("A B C A B C A", "ABCABCA", None),
            ("A A A A B C D", "AAAABCD", None))
    for name, pat, rest_after in rows:
        W = line_prices(pat)
        T = [0.0]
        for i in range(1, len(pat) + 1):
            T.append(T[-1] + 5 + (5 if rest_after == i else 0))
        s = pace(W, T)
        print("   %-32s %s" % (name, "  ".join("%.2f%s" % (x, "" if j == 0 else "*") for x, j in s)))
    print("   the price of each line, A B C D E F A: " + "  ".join("%.2f" % (b - a) for a, b in zip(line_prices("ABCDEFA"), line_prices("ABCDEFA")[1:])))

    print("\nPART 2.  Is a tank with a pipe of c and no ceiling dry after i exactly when s(i) <= c?")
    rng, bad, seen = random.Random(20261227), 0, 0
    for _ in range(2000):
        n = rng.randrange(3, 30)
        W, T = [0.0], [0.0]
        for _ in range(n):
            W.append(W[-1] + rng.choice((0.2, 0.5, 1.0, 3.0, 5.0, 7.0)) * rng.random())
            T.append(T[-1] + rng.choice((1, 1, 1, 2, 4)))
        c = rng.choice((0.5, 1.0, 2.0, 3.0, 4.0))
        s, d = pace(W, T), dry(W, T, c)
        for (x, _), y in zip(s, d):
            seen += 1
            bad += (x <= c + 1e-12) != y
    print("   %d places on 2,000 random rows: %d disagreements" % (seen, bad))

    print("\nPART 3.  The cuts not given.  Paid note by note, every reading held (one level, K = 5).")
    import one_calculation as C, one_state_walk as Wk
    tune = [0, 1, 2, 3, 1, 4, 2, 0, 3, 0, 4, 1, 0, 1, 2, 3]            # four lines of four notes: A B C A
    held = [0, 0, 0, 1] * 4                                            # the last note of each line held two beats
    for label, longs in (("the long notes priced as a sign (the page)", held), ("the long notes not priced, only timed", [0] * 16)):
        W, z_prev = [0.0], 1.0
        for t in range(1, len(tune) + 1):
            z = sum(Wk.weights(tune, longs, t).values())
            W.append(W[-1] - math.log2(z / z_prev)); z_prev = z
        T = [0.0]
        for h in held:
            T.append(T[-1] + (2 if h else 1))
        s = [x for x, _ in pace(W, T)]
        low = [i + 1 for i in range(len(s)) if (i == 0 or s[i] < s[i - 1]) and (i == len(s) - 1 or s[i] < s[i + 1])]
        print("   %s" % label)
        print("      paid  " + " ".join("%5.2f" % (b - a) for a, b in zip(W, W[1:])))
        print("      s     " + " ".join("%5.2f" % x for x in s))
        print("      s stands lower than before and after at notes %s (the lines end at 4, 8, 12, 16)" % low)
