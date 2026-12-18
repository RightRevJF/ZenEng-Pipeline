"""My answers to test songs' round-2 probes against the join (formulas window, 18 Dec 2026, 05:35 ET).
The joined module as frozen (7c6fc5e2), which test songs read first; their probes from counterexamples.py on main.

THE WALTZ (the nursery in 3/4 reads 38 percentile points under its 4/4 self at the same 100 beats a minute).
Derived before running: Q fixes a journey's length in SECONDS. At one tempo a bar of three beats lasts three quarters
of a bar of four, and a line of two such bars 3.6 seconds against 4.8; on the rising side of the journey-length table
(EQUATIONS 5.2) that is a lower reading, whatever the metre. So the waltz is marked down for being short, not for
being in three.
WHAT I EXPECT, written before the run:
  the waltz at 75 beats a minute (each bar as long in seconds as the 4/4 bar at 100) stands within 15 percentile points
  of the 4/4 nursery at 100; and the 4/4 nursery at 133 (each bar as long as the waltz's at 100) falls to within
  15 points of the waltz at 100.
  If both fail, Q has a fault with three that is not about seconds, and the page will say so.

THE RIFF (one two-bar riff in every section, a note changed each time: 0th percentile). No run. By the law of shares
0.72 of a song's worth lies in its journeys of lines and of sections, and a song that is one two-bar idea has none:
every line stands where every other does. Q must read it low, and does. That is the vamp's fault in another stream:
Q has no way to hear what such a song does with its sameness. It stands against the set (EQUATIONS part 9).
"""
import copy, sys
import numpy as np
sys.path.append("/tmp/yard")
import path_test as PT
import counterexamples as CE
import equations_join as J

if __name__ == "__main__":
    ref = np.array([J.Q(s) for s in PT.songs(200)])
    pc = lambda s: (float(J.Q(s)), float(np.mean(ref < J.Q(s)) * 100))
    n, w = CE.nursery(), CE.waltz()
    rows = [("nursery in 4/4 at 100 (bar 2.4 s)", n), ("waltz at 100 (bar 1.8 s)", w), ("waltz at 75 (bar 2.4 s)", {**copy.deepcopy(w), "bpm": 75}),
            ("nursery in 4/4 at 133 (bar 1.8 s)", {**copy.deepcopy(n), "bpm": 133.33}), ("waltz at 60", {**copy.deepcopy(w), "bpm": 60})]
    for nm, s in rows:
        q, p = pc(s)
        print(f"  {nm:36s} Q {q:.3f}   {p:.1f}th percentile")
