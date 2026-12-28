"""one_state_understood.py: a best share of returns for a listener that only listens?  (ledger F6; 28 Dec)

F6 asks for a quantity a listener gains that has a best point between the song that is all new and the loop.  A11 and A12
(deep reading) give one for a song that is to be sung back.  For a song that is only listened to, the page has had a
candidate since its first draft and nobody has looked at where it is greatest:

    UNDERSTOOD  =  what the tune cost  -  what a second hearing would cost a listener that kept only what was met again
                   (THE_ONE_STATE section 3; test songs' "taught").  What was both learned and used within the song.

BY HAND, written before the count, for lines that are strangers and a store that loses nothing:  a line never met again
adds nothing; a line met again adds about its own price, once, however often it returns.  So Understood is about
(the number of different lines that return) x (a line's price), which is at most the smaller of k and n - k for n lines
of which k are different, and greatest at k = n / 2: every line exactly twice, a share of returns of one half, in any order.
FORECAST: over every form of eight lines the greatest Understood is at four different lines each sung twice, and all 105
such forms come within 2 bits of each other; the form that is all new and the loop of one line are both under a quarter
of the greatest.

THE COUNT: all 4,140 forms of eight lines (every way lines can be the same or different), each line a made-up stranger of
four notes on sixteen places, one level, cuts given, the page's reference prices (one_state_changes2.py).
No song is opened.

THE COUNT, added after it (the forecast above is left as written).  A hill with its top at four different lines:
20.4, 37.3, 53.6, 69.8, 51.1, 32.9, 15.7, 0.0 bits for one to eight different lines.  All 105 forms with four lines each
sung twice give 69.78, the same to the last place, in any order.  All new: nothing.  HELD.
The loop of one line is 29% of the greatest, not under a quarter.  THAT PART OF THE FORECAST FAILED.
"""
import math, random, itertools
import one_state_changes2 as C2

C2.K = 16


def strangers(n, rng):
    out = []
    while len(out) < n:
        u = tuple(rng.randrange(16) for _ in range(4))
        if len(set(u)) < 3:
            continue
        if all(C2.given(u, s) == 0 and C2.given(s, u) == 0 for s in out):
            out.append(u)
    return out


def bits(units):
    return -math.log2(C2.chance_units(units)) if units else 0.0


def forms(n):
    """Every form of n lines as a string of labels, the first line always 0, each new label one more than the largest so far."""
    def rec(prefix, top):
        if len(prefix) == n:
            yield tuple(prefix); return
        for x in range(top + 2):
            yield from rec(prefix + [x], max(top, x))
    yield from rec([0], 0)


def understood(form, lines):
    tune = [lines[x] for x in form]
    paid = bits(tune)
    counts = {}
    for x in form:
        counts[x] = counts.get(x, 0) + 1
    kept = [lines[x] for x, c in sorted(counts.items()) if c >= 2 for _ in range(c)]
    second = bits(kept + tune) - bits(kept)
    return paid - second, paid


if __name__ == "__main__":
    rng = random.Random(20261228)
    lines = strangers(8, rng)
    rows = []
    for f in forms(8):
        u, paid = understood(f, lines)
        k = len(set(f))
        rows.append((u, k, f, paid))
    rows.sort(reverse=True)
    best = rows[0][0]
    print("Eight lines.  %d forms.  A new line costs about %.1f bits.\n" % (len(rows), bits([lines[0]])))
    print("By the number of different lines, the greatest Understood over all forms with that number (bits), and the least:")
    for k in range(1, 9):
        v = [r[0] for r in rows if r[1] == k]
        print("   %d different: %7.2f   %7.2f   (%d forms)" % (k, max(v), min(v), len(v)))
    twice = [r for r in rows if r[1] == 4 and all(r[2].count(x) == 2 for x in set(r[2]))]
    print("\nfour different lines, each sung twice: %d forms, Understood from %.2f to %.2f" % (len(twice), min(r[0] for r in twice), max(r[0] for r in twice)))
    name = lambda f: " ".join("ABCDEFGH"[x] for x in f)
    print("the ten greatest:")
    for u, k, f, paid in rows[:10]:
        print("   %s   %7.2f   (paid %.1f)" % (name(f), u, paid))
    for f in ((0, 1, 2, 3, 4, 5, 6, 7), (0,) * 8, (0, 1) * 4, (0, 1, 2, 3) * 2, (0, 0, 1, 1, 2, 2, 3, 3), (0, 1, 2, 0, 1, 2, 0, 1)):
        u, paid = understood(f, lines)
        print("   %-17s Understood %7.2f = %3.0f%% of the greatest   (paid %.1f)" % (name(f), u, 100 * u / best, paid))
