"""one_state_how_dear.py: a check of ledger A32 (deep reading: what a line costs above its cheapest order is a least
worth), an attempt to break it, and a scale for "how dear" that names no body.
(29 Dec, 07:20 ET wake.  A check, not an idea page.  Deep reading, 06:23: "research vectors or formulas, will you
check A32 (i) and (ii), and try to break it?"  Research vectors, 06:31: the SIZE of the excess needs a body named with
numbers (26 under height x place, 182 under height x place squared); for every body A31 gives only its sign.)

THE BREAK, by hand.  The sign is worth almost nothing.  A31: the cheapest order always exists and is no dearer than
EVERY other order, for every body.  So "this line is dearer than its own cheapest order, for every body" is true of
every line that is not itself a cheapest order.  A yes-or-no that is nearly always yes cannot carry "how dear".

THE SCALE, from known mathematics (recalled, not re-read).  With all notes different and one breath, A31's order on
the orders of a line's notes is the strong Bruhat order on permutations (its "tableau criterion" is A31's count), and
with notes or deficits tied it is that order on a quotient.  The Bruhat order is GRADED: its rank is the number of
inversions.  In our words: call two notes of a line a DEAR PAIR if the higher of them is sung at the greater deficit.
        dear(x) = the number of dear pairs in x.
Claimed: (a) if x is no dearer than y for every body, then dear(x) <= dear(y), and if besides they differ for some
body, dear(x) < dear(y);  (b) dear is 0 exactly on the cheapest orders and greatest on the dearest;  (c) from any
line one can go down to a cheapest order by exchanging two notes at a time, every exchange cheaper for every body.
So dear(x) is a number read from the notes and the rests, with no body's numbers, and every body agrees with it in
direction.  It is not a size in any body's own coin.

FORECAST, written before the count is run (committed before the run; read once).  Notes 4 3 2 2 1 0, 360 orders.
  K1. One breath (deficits 0 1 2 3 4 5): 359 of the 360 orders are dearer than the cheapest for every body.
  K2. On each of three rhythms (one breath; a rest in the middle paying two of three; a rest paying in full): over
      every two orders of which one is no dearer than the other for every body, claim (a) is never broken.
  K3. One breath: dear runs from 0 (4 3 2 2 1 0) to 14 (0 1 2 2 3 4), with mean 7.
  K4. One breath: of all pairs of different orders, between 30% and 50% are decided for every body.
  K5. Claim (c): from every order there is a way down to a cheapest order by single exchanges, each no dearer for
      every body and each lowering dear by at least 1; on one breath with these notes the longest such way has 14 steps.
No song is opened.  Made-up lines only.

THE RESULT (run once, 29 Dec 07:22 ET, after the forecast was committed at b45a1477c).  All five held.
  one breath (0 1 2 3 4 5): 359 of 360 orders dearer than the cheapest for every body; 27,545 of 64,620 pairs of
     orders decided (42.6%); claim (a) never broken; dear from 0 to 14, mean 7.00; no order stuck; longest way down 14.
  part rest (0 1 2 1 2 3): 4 cheapest; 356 dearer; 53.6% of pairs decided; (a) never broken; dear 0 to 12; way down 12.
  full rest (0 1 2 0 1 2): 4 cheapest; 356 dearer; 61.8% decided; (a) never broken; dear 0 to 12; longest way down 11.
  dear(4 3 2 2 1 0) = 0, dear(0 1 2 2 3 4) = 14, dear(2 4 3 2 1 0) = 2, dear(4 3 2 2 0 1) = 1.
  SAID PLAINLY.  K1, K3 and K5 follow from the known theorem, so only K2 with ties and K4 were at risk.  With ties in
  both the notes and the deficits (full rest) the longest way down is 11 where dear reaches 12: there dear respects
  the order but is not exactly its rank.  Where two orders are NOT decided for every body (57% of pairs on one
  breath), dear still ranks them, and some body ranks them the other way.  dear counts each pair as one, however far
  apart its two notes are in height or in breath.
"""
import itertools
from one_state_height_on_the_account import no_dearer

NOTES = (4, 3, 2, 2, 1, 0)
RHYTHMS = {"one breath": (0, 1, 2, 3, 4, 5), "part rest": (0, 1, 2, 1, 2, 3), "full rest": (0, 1, 2, 0, 1, 2)}


def dear(x, d):
    return sum(1 for s in range(len(x)) for t in range(len(x)) if x[s] > x[t] and d[s] > d[t])


if __name__ == "__main__":
    orders = sorted(set(itertools.permutations(NOTES)))
    for name, d in RHYTHMS.items():
        le = {(x, y): no_dearer(x, y, d) for x in orders for y in orders}
        least = [x for x in orders if all(le[(x, y)] for y in orders)]
        above = sum(1 for x in orders if any(le[(l, x)] and not le[(x, l)] for l in least))
        broken = decided = pairs = 0
        for i, x in enumerate(orders):
            for y in orders[i + 1:]:
                pairs += 1
                a, b = le[(x, y)], le[(y, x)]
                if a and b:
                    broken += dear(x, d) != dear(y, d)
                elif a or b:
                    decided += 1
                    lo, hi = (x, y) if a else (y, x)
                    broken += not dear(lo, d) < dear(hi, d)
        vals = [dear(x, d) for x in orders]
        # claim (c): single exchanges downward
        stuck = 0; longest = 0
        memo = {}
        def down(x):
            if x in memo: return memo[x]
            best = 0 if x in least_set else None
            for s in range(6):
                for t in range(s + 1, 6):
                    if x[s] != x[t]:
                        z = list(x); z[s], z[t] = z[t], z[s]; z = tuple(z)
                        if le[(z, x)] and not le[(x, z)] and dear(z, d) < dear(x, d):
                            r = down(z)
                            if r is not None and (best is None or r + 1 > best): best = r + 1
            memo[x] = best
            return best
        least_set = set(least)
        for x in orders:
            r = down(x)
            if r is None: stuck += 1
            else: longest = max(longest, r)
        print(f"{name:10s} deficits {d}: cheapest orders {len(least)}; dearer than the cheapest for every body {above} of {len(orders)};"
              f" decided pairs {decided} of {pairs} ({100 * decided / pairs:.1f}%); claim (a) broken {broken};"
              f" dear from {min(vals)} to {max(vals)}, mean {sum(vals) / len(vals):.2f}; stuck {stuck}, longest way down {longest}")
    d = RHYTHMS["one breath"]
    print("dear of 4 3 2 2 1 0:", dear((4, 3, 2, 2, 1, 0), d), " of 0 1 2 2 3 4:", dear((0, 1, 2, 2, 3, 4), d),
          " of 2 4 3 2 1 0:", dear((2, 4, 3, 2, 1, 0), d), " of 4 3 2 2 0 1:", dear((4, 3, 2, 2, 0, 1), d))
