"""THE SOLVER'S SECTION LEVELS WERE WRONGLY SIZED SINCE VERSION 4. Mended, and its songs read again
(formulas window, 18 Dec 2026, 16:20 ET). Module of record: equations_join_nobar.py. Made-up and solver songs only.

WHAT WAS WRONG. best_levels() sizes how far apart the kinds of section stand, by the law of shares, from a rate r.
On the one clock r is read in real lengths and has to be taken per unit (rate() does so; best_levels() did not). So
from version 4 on (17 Dec 23:54) the kinds stood 800 to 1250 steps apart where the field inside a section spans 54.
Shared out over rungs that go no higher than 8, that leaves nothing inside a section: EVERY SONG THE SOLVER HAS
WRITTEN ON THE ONE CLOCK WAS A SQUARE WAVE OF SECTIONS, flat at the top of its rungs or flat at home (in A B A B the
whole of B is the home note on the home chord for 32 seconds; the section scale carried 0.91 of the worth).
I found it by reading one of the solver's songs scale by scale (equations_explain.py), which I should have done on
17 Dec. Q itself is untouched: the joined module reads every made-up song as before, to ten places.
WHAT IT SPOILS (all to be said in the post): every reading of "the solver's songs" since version 4, mine and
research vectors', was a reading of square waves. Mine: 05:18 (A B A B against A A B A on written songs) and 12:41
(99.5th percentile; lower backwards 20 of 20; held line ends). Theirs: the head-read listener's P1, HOME's two
orders, and "Q's arrow lives in the order of lines and sections" (16:05).

SEEN BEFORE THESE EXPECTATIONS WERE WRITTEN, and so not counted: one mended song, A B A B seed 3, reads Q 4.19
(the square wave of the same seed 3.02), its worth spread note 0.06, bar 0.43, line 0.41, section 0.10.
EXPECTED of the rest, written before the run (ten seeds an order, against 200 made-up songs):
  M1  mended A B A B songs: median Q at least 1.2 times the square waves' median; above the 95th percentile of the
      made-up songs on 8 of 10 or more. (The law of shares on written songs: spread effort beats one scale.)
  M2  walked backwards, the mended songs (both orders, 20) read lower on 0.7 or more. NOT a safe call: research
      vectors found the square waves' arrow only in the order of sections. Now the field's own shapes are inside.
  M3  no scale carries more than 0.6 of the worth, in the median mended song.
  M4  A B A B over A A B A between 0.95 and 1.2 (it was 1.30 when the section was nine tenths of the worth).
  M5  the home chord sounds in 0.3 to 0.6 of the bars.
FALSE IF the mended songs' median Q is under the square waves': then the law of shares fails on written songs, and
the solver's fault was hiding a worse one.
"""
import sys
import numpy as np
sys.path.append("/tmp/yard")
import path_test as PT
import equations as E
import equations_join_nobar as J


def songs(order, bug):
    E.LEVELS_BUG = bug
    out = [E.write(order, seed) for seed in range(1, 11)]
    E.LEVELS_BUG = 0
    return out


if __name__ == "__main__":
    ref = np.array([J.Q(s) for s in PT.songs(200)])
    pc = lambda v: float(np.mean(ref < v) * 100)
    med = {}
    for order in ("ABAB", "AABA"):
        for bug in (1, 0):
            ss = songs(order, bug)
            v = np.array([J.Q(s) for s in ss]); med[(order, bug)] = float(np.median(v))
            bk = np.array([J.Q(PT.backwards(s)) for s in ss])
            hc = np.mean([r == 0 for s in ss for sec in s["sections"] for c in sec["chords"] for _, r in c])
            shares = []
            for s in ss:
                _, parts = J.Q(s, detail=True)
                tw = sum(x[0] for x in parts.values())
                shares.append([x[0] / tw for x in parts.values()])
            sh = np.median(np.array(shares), axis=0)
            print(f"  {' '.join(order)} {'square waves (as written until now)' if bug else 'MENDED':36s}: Q median {np.median(v):.3f}; percentile median {np.median([pc(x) for x in v]):.1f}; "
                  f"above the 95th on {sum(pc(x) > 95 for x in v)} of 10; lower backwards on {int(np.sum(bk < v))} of 10; home chord {hc:.2f}; "
                  f"worth by scale (note, bar, line, section) {' '.join('%.2f' % x for x in sh)}")
    print(f"  M1: mended over square waves, A B A B {med[('ABAB', 0)] / med[('ABAB', 1)]:.3f}; A A B A {med[('AABA', 0)] / med[('AABA', 1)]:.3f}")
    print(f"  M4: A B A B over A A B A, mended {med[('ABAB', 0)] / med[('AABA', 0)]:.3f}  (square waves {med[('ABAB', 1)] / med[('AABA', 1)]:.3f})")
    print(f"  made-up songs: median {np.median(ref):.3f}, 95th percentile {np.percentile(ref, 95):.3f}, most {ref.max():.3f}")
