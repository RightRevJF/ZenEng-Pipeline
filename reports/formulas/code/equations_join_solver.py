"""Gap 3 of EQUATIONS.md: the solver's songs read under the joined module (formulas window, 18 Dec 2026).
The joined module as frozen (7c6fc5e2; test songs read it first at 02:56). The solver is equations.write, which still
solves version 4's quantity with my own listener; the join changed only what the listener holds at a return. So this
asks: does a song written to the old listener still stand high to the new one, and how far under its own ceiling?

Songs: write(order, seed) for A B A B and A A B A, seeds 1 to 10, at the default size and 120 beats a minute.
Against: test songs' made-up songs PT.songs(200).

EXPECTED, written before the run:
  E1  at least 16 of the 20 solver songs read above the 90th percentile of the made-up songs; median above the 95th.
  E2  the solver's songs fall short of the written field: the median of Q over the 20 is between 0.80 and 0.98 of the
      best of the 20 (the rungs and the seed cost something, but not a fifth).
  E3  A A B A reads above A B A B in the median (the order of sections derived in version 4: A A B A best of four).
FALSE IF the median solver song is under the 75th percentile: then the solver does not write to the joined quantity
and gap 3 is not a gap of polish but a broken link between parts 2 and 4.
"""
import sys
import numpy as np
sys.path.append("/tmp/yard")
import path_test as PT
import equations as E
import equations_join as J

if __name__ == "__main__":
    ref = np.array([J.Q(s) for s in PT.songs(200)])
    out = {}
    for order in ("ABAB", "AABA"):
        q = np.array([J.Q(E.write(order, seed)) for seed in range(1, 11)])
        out[order] = q
        pcs = [float(np.mean(ref < v) * 100) for v in q]
        print(f"  {order}: Q median {np.median(q):.3f} (least {q.min():.3f}, most {q.max():.3f}); percentiles among made-up: "
              f"least {min(pcs):.1f}, median {np.median(pcs):.1f}; above the 90th: {sum(p > 90 for p in pcs)} of 10")
    allq = np.concatenate(list(out.values()))
    print(f"  made-up songs: median {np.median(ref):.3f}, 90th percentile {np.percentile(ref, 90):.3f}, most {ref.max():.3f}")
    print(f"  E2: median solver song / best solver song = {np.median(allq) / allq.max():.3f}")
    print(f"  E3: A A B A median {np.median(out['AABA']):.3f} against A B A B {np.median(out['ABAB']):.3f}")
