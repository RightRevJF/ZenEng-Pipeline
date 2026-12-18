"""The candidate "a return is collected on the one clock" on bare paths (formulas window, 18 Dec 2026).
The same bare paths as equations_two_properties.py (one stream, H = 8 beats), read with the switch off and on.
No song, no yardstick, no probe: those are test songs' to read first.

EXPECTED, written before the run, each derived in equations_join_collect.py:
  C1  short-long over long-short: between 0.60 and 0.69 (was 1.549; by the law 2^(-p/2) = 0.637, exact kappa 0.646).
  C2  a bar of three over a bar of four: between 0.87 and 0.91, as before (0.888): NOT mended.
  C3  the seven lines of T3, forwards over backwards: each within 0.05 of its value with the switch off: NOT mended.
  C4  a line of 8 beats walked home with its last h beats held: Q with 2 held over Q with none between 1.9 and 2.5
      (switch off: 0.96); with 4 held over none between 3.6 and 4.8 (switch off: 0.87).
  C5  two levels, a note a third of a beat, away for k thirds of a 2-beat unit: Q is highest at k = 2 of 6 (f = 1/3).
FALSE IF C1 is above 1 (then collection does not answer "time away is cheap"), or C5 peaks elsewhere than f = 1/3.
"""
import numpy as np
import equations as E
import equations_two_properties as B

E.CLOCK = 1
E.KNOWN = 0

if __name__ == "__main__":
    for sw in (0, 1):
        E.COLLECT = sw
        print(f"\nswitch {'ON (the candidate)' if sw else 'off (as frozen)'}")
        f = B.q([0, 1] * 64, [2 / 3, 1 / 3] * 64, 2.0); b = B.q([0, 1] * 64, [1 / 3, 2 / 3] * 64, 2.0)
        print(f"  C1  short-long over long-short {b / f:.3f}")
        three = B.q([0, 1, 1] * 32, [1.0] * 96, 3.0); four = B.q([0, 1, 1, 1] * 24, [1.0] * 96, 4.0)
        print(f"  C2  three over four {three / four:.3f}")
        held = {}
        for n, hs in ((8, (0, 2, 4, 5)), (6, (0, 2, 3))):
            for h in hs:
                lv, du = B.line(n, h); reps = 96 // n
                fw = B.q(lv * reps, du * reps, float(n)); bw = B.q(lv[::-1] * reps, du[::-1] * reps, float(n))
                held[(n, h)] = fw
                print(f"  C3  line of {n}, {h} held: forwards over backwards {fw / bw:.3f}")
        print(f"  C4  8 beats: 2 held over none {held[(8, 2)] / held[(8, 0)]:.3f}; 4 held over none {held[(8, 4)] / held[(8, 0)]:.3f}; 5 held over none {held[(8, 5)] / held[(8, 0)]:.3f}")
        row = []
        for k in range(1, 6):
            row.append(B.q([0, 1] * 48, [(6 - k) / 3, k / 3] * 48, 2.0))
        print("  C5  away k sixths of the unit, k = 1..5: " + "  ".join(f"{v:.4f}" for v in row) + f"   highest at k = {int(np.argmax(row)) + 1}")
