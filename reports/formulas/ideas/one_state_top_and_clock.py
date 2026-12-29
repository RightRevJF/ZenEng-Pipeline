"""one_state_top_and_clock.py: a check of ledger A33 (deep reading: only past the half can a top be known for the
top), from the listener's side.  (29 Dec, 09:11 ET wake.  A check, not an idea page.)

A33 (iii): at line t of n the best heard so far is the best of the whole song with the chance t/n.
TWO THINGS A33 DOES NOT SAY, both by hand, from the theory of records (Renyi; recalled, not re-read):
 (1) THE CHANCE OWES NOTHING TO THE SOUND.  For a listener who has only the order of what he has heard, and has been
     told nothing of how songs order their lines, the chance that the top has already come is t/n WHATEVER the first
     t lines did: whether line t was itself a new best, or the best came first, or the lines only fell.  So a new best
     at line t tells him nothing about whether it is the last one.  What he feels past the half he feels for whatever
     is then the best so far, true top or false.  The maker cannot change how SURE he is; only whether he is RIGHT.
 (2) SO THE HALF HAS TWO SIDES.  His better guess is "not yet" before the half and "it has come" after it.  With the
     top at line T that guess is wrong at every line between T and the half: early, he is still waiting for a top
     that has gone by; late, he holds a false top for the top.  It is right at every line only with the top AT the
     half.  "Past the half" is therefore not "the later the better".

FORECAST, written before the count is run (committed before the run; read once).  L2 and L3 are by hand.
  L1. Six lines, all 720 orders: for every t and every one of the 873 patterns the first t lines can make, the share
      of orders in which the top is among the first t is exactly t/6.
  L2. Twelve lines: the lines at which the better guess is wrong number 0 with the top at line 6 or 7, and 5 with the
      top at line 1 or at line 12.
  L3. Twelve lines: the listener's whole surprise at the question "has the top come?", asked after every line, is
      least with the top at line 6 or 7 (5.3 bits) and greatest, and equal, at line 1 and line 12 (14.2 bits).
No song is opened.  Orders of made-up ranks only.

THE RESULT (run once, 29 Dec 09:13 ET, after the forecast was committed at 96203deb9).  All three held.
  L1: 873 patterns, none where the chance is not t/6.
  L2, L3 (twelve lines; top at line: lines wrong, bits):  1: 5, 14.18;  2: 4, 10.72;  3: 3, 8.40;  4: 2, 6.82;
     5: 1, 5.82;  6: 0, 5.33;  7: 0, 5.33;  8: 1, 5.82;  9: 2, 6.82;  10: 3, 8.40;  11: 4, 10.72;  12: 5, 14.18.
  SAID PLAINLY.  L1 is a known theorem and L2, L3 were by hand, so the count checks my algebra.  The bits of L3 add up
  one belief asked again after every line; those askings are not separate, so the sum is NOT what the song costs
  (the top's place costs log2(12) = 3.58 bits wherever it falls).  It says how long, and how badly, the standing
  belief is wrong.  For a listener who expects tops late, the half moves to the middle of what he expects.
"""
import itertools, math
from fractions import Fraction


def pattern(seq):
    s = sorted(seq)
    return tuple(s.index(v) for v in seq)


if __name__ == "__main__":
    n = 6
    tab = {}
    for p in itertools.permutations(range(n)):
        for t in range(1, n + 1):
            k = (t, pattern(p[:t]))
            a, b = tab.get(k, (0, 0))
            tab[k] = (a + (max(p[:t]) == n - 1), b + 1)
    bad = sum(1 for (t, _), (a, b) in tab.items() if Fraction(a, b) != Fraction(t, n))
    print(f"L1 six lines: {len(tab)} patterns; those where the chance is not t/6: {bad}")
    n = 12
    for T in range(1, n + 1):
        wrong = sum(1 for t in range(1, n + 1) if (2 * t > n and t < T) or (2 * t < n and t >= T))
        bits = sum(-math.log2(t / n) if t >= T else -math.log2(1 - t / n) for t in range(1, n + 1))
        print(f"   top at line {T:2d}: better guess wrong at {wrong} lines; surprise {bits:5.2f} bits")
