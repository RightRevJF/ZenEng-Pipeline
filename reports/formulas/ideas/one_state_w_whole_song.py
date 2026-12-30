"""one_state_w_whole_song.py: what W says about a WHOLE song, for a listener who is still learning it.
(30 Dec, 09:14 ET wake.  The maintainer, 09:03, by the writer's word: the work goes to W and the second book;
"first principles and formulas: W and the second book."  Needed for W: "whether it survives a listener still
learning the habit; what it says about a WHOLE song and not one line."  A count on deep reading's W; not an idea page.)

W = -(sum over places of unsureness there x surprise there)   (deep reading, from Cheung and others; ledger A43).

THE FAMILY.  A song in which one line comes back n times.  At each return it comes back as it was, or changed.  The
listener does not know how often this song changes its line; he learns it as he goes, fairly (Krichevsky and
Trofimov's rule: after t returns of which v were changed, his chance of a change is (v + 1/2)/(t + 1)).  His
unsureness at a return is the entropy of that chance; his surprise is -log2 of the chance he gave to what came.
BY HAND: every way of placing k changes among n returns costs this listener the SAME total bits (his rule depends on
the counts alone).  So they are twins of one another, of a whole song's size, and the equation cannot tell them apart.
W can.

FORECAST, written before the count is run (committed before the run; read once).  n = 8 returns.
  Q1. For k = 2 all 28 placings cost the same bits (an identity).
  Q2. W is best (nearest nothing) with both changes at the LAST two returns, and worst with both at the first two.
      By hand: -4.83 against -7.21.
  Q3. For k = 1, W gets better at every step as the change is moved later.
  Q4. For a listener who is TOLD the song's rate of change beforehand (he knows his habit), W is the same for every
      placing.  So in this family W orders nothing for the knowing listener and everything for the learning one.
  Q5. First principles' strain, the square of (surprise + unsureness) summed over the returns, also has the last
      return changed in its best placing for k = 2.
No song is opened.  Made-up forms only.

THE RESULT (run once, 30 Dec 09:16 ET, after the forecast was committed at 0280b74ed).
  Q1 HELD: one cost for every placing (6.26 bits for one change, 8.37 for two, 9.51 for three).
  Q2: the best HELD: both changes at the last two returns, W = -4.83.  The worst FAILED in its place: not the first
      two (-7.21) but (1, 3), (1, 4), (2, 3), (2, 4), all -7.82.  Early, as forecast; not the very first two.
  Q3 FAILED at its first step: a change at the first return and at the second give the same W (-5.53).  After that
      it gets better at every step: -4.92 -4.40 -3.98 -3.64 -3.36 -3.12.
  Q4 HELD: told the rate beforehand, every placing has the same W.
  Q5 HELD: the strain's best placing for two changes is (1, 8), which has the last return changed.
  WHAT I DID NOT FORECAST, read after the run: the strain and W mostly OPPOSE each other here.  For one change the
  strain is least with the change FIRST (24.2 against 26.6 last), and W is best with it LAST.  Over the 28 placings
  of two changes they agree on 116 of 367 pairs.  A late change is one large surprise where he is sure: W forgives
  it (the unsureness there is small), and a strain that bends upward does not (the surprise is squared).
"""
import itertools, math


def h2(p):
    return 0.0 if p <= 0 or p >= 1 else -p * math.log2(p) - (1 - p) * math.log2(1 - p)


def walk(changes, n, told=None):
    """changes: set of returns (1..n) that come back changed.  Returns (bits, W, strain)."""
    v = 0; bits = W = strain = 0.0
    for t in range(1, n + 1):
        p = told if told is not None else (v + 0.5) / t
        H = h2(p)
        s = -math.log2(p if t in changes else 1 - p)
        bits += s; W -= H * s; strain += (s + H) ** 2
        v += t in changes
    return bits, W, strain


if __name__ == "__main__":
    n = 8
    for k in (1, 2, 3):
        rows = [(c, *walk(set(c), n)) for c in itertools.combinations(range(1, n + 1), k)]
        bits = {round(r[1], 9) for r in rows}
        best, worst = max(rows, key=lambda r: r[2]), min(rows, key=lambda r: r[2])
        bs = min(rows, key=lambda r: r[3])
        print(f"k = {k}: {len(rows)} placings; one cost in bits: {len(bits) == 1} ({rows[0][1]:.2f});"
              f" W best {best[2]:.2f} at {best[0]}, worst {worst[2]:.2f} at {worst[0]}; least strain {bs[3]:.1f} at {bs[0]}")
        if k == 1:
            print("   W as the one change moves from the first return to the last: " + " ".join(f"{r[2]:.2f}" for r in rows))
        if k == 2:
            told = {round(walk(set(c), n, told=k / n)[1], 9) for c in itertools.combinations(range(1, n + 1), k)}
            print(f"   told the rate beforehand ({k}/{n}): different W among the placings: {len(told)}")
            order = sorted(rows, key=lambda r: -r[2])
            print("   best five by W: " + "; ".join(f"{r[0]} {r[2]:.2f}" for r in order[:5]))
            print("   worst three by W: " + "; ".join(f"{r[0]} {r[2]:.2f}" for r in order[-3:]))
