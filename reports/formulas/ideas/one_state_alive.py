"""one_state_alive.py: deep reading's count, "how many lines heard so far are still to come back", beside the page's own
FORETOLD, on deep reading's four made-up orders (27 Dec; the maintainer's ruling of 13:04, point 8).  A letter is a line.

alive(t)     deep reading's count: the different lines heard by t that are heard again after t.  It needs the lines given.
FORETOLD(t)  THE_ONE_STATE section 3: the rest of the tune's cost to a listener beginning with nothing at t, less its cost
             to one who has heard everything so far.  Every reading held, no bound: the page's listener with no limit.
             It needs no lines given: it is read from the things heard, whatever they are.
A new line costs 5 bits here (K = 16).  No signs.  No song is opened.
"""
import math
import one_calculation as C, one_state_walk as W, one_listener_ledger as L

KK = 16
C.K = W.K = KK
W.P_END = W.P_IN = 0.5


def exact(tune, longs, t):
    return sorted((-math.log2(w), g) for g, w in W.weights(tune, longs, t).items() if w > 0)


def alive(pat):
    return [len({x for x in pat[:t] if x in pat[t:]}) for t in range(1, len(pat) + 1)]


if __name__ == "__main__":
    for pat in ("AABBCCDD", "ABABCDCD", "ABCDDCBA", "ABCDABCD", "ABCA", "ABCB", "ABCC", "ABCD"):
        tune = [ord(c) - 65 for c in pat]
        led = L.ledger(exact, tune, [0] * len(tune), KK)
        a = alive(pat)
        f = [r["foretold"] for r in led["rows"]]
        print("%-9s alive    %s" % (" ".join(pat), " ".join("%6d" % x for x in a)))
        print("%-9s foretold %s" % ("", " ".join("%6.2f" % x for x in f)))
        strict = [t + 1 for t, x in enumerate(a) if x == 0]
        low = [t + 1 for t, x in enumerate(f) if x < 0.5]
        print("%-9s strict ends (alive = 0) after lines %s; foretold under half a bit after lines %s\n" % ("", strict, low))
