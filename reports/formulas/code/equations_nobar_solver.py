"""The solver re-made for three streams, and its songs read under the module of record (formulas window, 18 Dec 2026).
The module of record is equations_join_nobar.py (the bar stream out; read first by research vectors and test songs).
The solver's change (equations.write under NO_BAR): the field is shared among harmony, between and tune only; Q no
longer says where in the bar a note begins, so a note begins on every beat, and a note that would repeat the last one
within the bar is held instead. Both of those are FREE CHOICES, not derived.

EXPECTED, written before the run (ten seeds an order; against test songs' 200 made-up songs):
  S1  the three-stream A B A B songs read above the 90th percentile on 8 of 10 or more; median above the 95th.
  S2  walked backwards, the three-stream songs (both orders, 20) read LOWER on 0.7 or more.
  S3  a line's last note is 2 beats or longer in half the lines or more: where the field lies at its ground the tune
      stays on one note, and a repeated note is held. (A consequence of the limit H0 and a free choice, not of Q.)
  S4  the three-stream A B A B songs read above the OLD solver's A B A B songs under the same module, in the median:
      nothing is spent on a stream Q no longer reads.
  S5  A A B A still reads under A B A B (the order of sections is not reached: gap 3a), by between 1.15 and 1.45.
FALSE IF the median three-stream A B A B song is under the 75th percentile: then the solver does not write to the
module of record.
"""
import sys
import numpy as np
sys.path.append("/tmp/yard")
import path_test as PT
import equations as E
import equations_join_nobar as J            # sets NO_BAR = 1


def songs(order, three):
    E.NO_BAR = 1 if three else 0
    out = [E.write(order, seed) for seed in range(1, 11)]
    E.NO_BAR = 1
    return out


if __name__ == "__main__":
    ref = np.array([J.Q(s) for s in PT.songs(200)])
    pc = lambda v: float(np.mean(ref < v) * 100)
    q = {}
    for order in ("ABAB", "AABA"):
        for three in (1, 0):
            ss = songs(order, three)
            v = np.array([J.Q(s) for s in ss]); q[(order, three)] = v
            line = f"  {' '.join(order)}, written for {'three' if three else 'four '} streams: Q median {np.median(v):.3f}; percentile median {np.median([pc(x) for x in v]):.1f}; above the 90th on {sum(pc(x) > 90 for x in v)} of 10"
            if three:
                bk = np.array([J.Q(PT.backwards(s)) for s in ss])
                ends = [ln[-1][0] for s in ss for sec in s["sections"] for ln in sec["lines"]]
                hc = np.mean([r == 0 for s in ss for sec in s["sections"] for c in sec["chords"] for _, r in c])
                line += f"; lower backwards on {int(np.sum(bk < v))} of 10; lines ending on 2 beats or more {np.mean(np.array(ends) >= 2):.2f}; home chord in {hc:.2f} of bars"
            print(line)
    print(f"  S4: three over four streams, A B A B medians {np.median(q[('ABAB', 1)]) / np.median(q[('ABAB', 0)]):.3f}")
    print(f"  S5: A B A B over A A B A, three streams {np.median(q[('ABAB', 1)]) / np.median(q[('AABA', 1)]):.3f}")
    print(f"  made-up songs under the module of record: median {np.median(ref):.3f}, 90th percentile {np.percentile(ref, 90):.3f}")
