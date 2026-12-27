"""one_state_alive.py: deep reading's count, "how many lines heard so far are still to come back", beside the page's own
FORETOLD, on deep reading's four made-up orders (27 Dec; the maintainer's ruling of 13:04, point 8).

A letter is a LINE: a made-up figure of four notes, the four of them unlike each other by places, by steps, backwards and
turned over.  The cuts are given at the line ends, as deep reading gives its lines, so this is one reading, not the sum.

alive(t)     deep reading's count: the different lines heard by t that are heard again after t.
FORETOLD(t)  THE_ONE_STATE section 3 on that one reading: the rest of the tune's cost to a listener beginning with nothing
             at t, less its cost to one who has heard everything so far.  Prices and kinds as one_state_changes2.py.
S            the price of a line when new and first: 4 notes x (log2 16 + 1) = 20 bits.
No signs.  No limit: every line heard is kept.  No song is opened.
"""
import math
import one_state_changes2 as C2

C2.K = 16
LINE = {"A": (0, 4, 1, 6), "B": (3, 3, 9, 2), "C": (7, 2, 8, 8), "D": (5, 11, 4, 10)}


def bits(pat):
    return -math.log2(C2.chance_units([LINE[c] for c in pat])) if pat else 0.0


def alive(pat):
    return [len({x for x in pat[:t] if x in pat[t:]}) for t in range(1, len(pat) + 1)]


def foretold(pat):
    return [bits(pat[t:]) - (bits(pat) - bits(pat[:t])) for t in range(1, len(pat) + 1)]


if __name__ == "__main__":
    for pat in ("AABBCCDD", "ABABCDCD", "ABCDDCBA", "ABCDABCD", "ABCA", "ABCB", "ABCC", "ABCD", "ABCABCA", "ABCAD"):
        a, f = alive(pat), foretold(pat)
        print("%-15s alive    %s" % (" ".join(pat), " ".join("%6d" % x for x in a)))
        print("%-15s foretold %s" % ("", " ".join("%6.1f" % x for x in f)))
        print("%-15s a line   %s\n" % ("", " ".join("%6.1f" % (x / y) if y else "     ." for x, y in zip(f, a))))
