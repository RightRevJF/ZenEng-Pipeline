"""CORRECTION (18 Dec, after the run): under Property 2 below I wrote that a store paid in m pieces is worth less.
Wrong: a whole descent is paid once, at its landing. What the store alone prefers in a climb and a drop is that a
store built late has faded less. The expectations and the reading are untouched.

Why the joined set reads some songs higher backwards, a bar of three lower than a bar of four, and A B A B above
A A B A: two properties of Q, derived, then checked on bare paths (formulas window, 18 Dec 2026).
No module is changed. No song. The frame is version 4's (one clock), which the join keeps; no listener (bare paths).

PROPERTY 1. TIME AWAY IS CHEAP.  Take one stream on two levels, home and D above it, away for a fraction f of the
time T, in n equal journeys. Above the unit's mean the stream stands (1-f)D while away. Then
     store paid at each return   E = (1-f) D f T / n            (height x time: linear in both)
     worth                       W = n E^p
     effort                      C = f (1-f)^2 D^2 T            (height SQUARED x time)
     Q = (W/T) / (C/T)^(p/2)  =  n^(1-p) T^(p-1) f^(p/2)        (memory's fade and foresight left out)
 D has gone, as it must. What is left: Q RISES with the share of time spent away, as f^(p/2), and FALLS with the number
 of journeys the same time away is divided into, as n^(1-p). Low and long beats high and short for the same store.
 What it explains, each a counterexample already read by another window:
   a. A long note begun between beats stands away in the bar stream for its whole length. Long-short (away a third of
      the beat) turned round is short-long (away two thirds): 2^(p/2) = 1.57 times higher backwards. (Research vectors,
      06:17: 6/8 read in two, 24 of 24 higher backwards.)
   b. A bar of three against a bar of four, the same notes, a note a beat: away 2/3 against 3/4 of the time, and 4/3 as
      many journeys: (4/3)^(1-p) (8/9)^(p/2) = 0.850 in the bar stream. (Test songs, 05:34: Q 9% lower in three.)
   c. A B A B against A A B A: f = 1/2 in two journeys against 1/4 in one: 2^(1-p) 2^(p/2) = 2^(1-p/2) = 1.274.
      (Mine, 05:18. I wrote then that Q "pays for dividing" the going away. Wrong way round: it CHARGES for dividing,
      0.81, and PAYS for the doubled time away, 1.57.)
   d. Why the solver's songs sounded the home chord in 2% of bars until I laid a floor (H0), and why the vamp, a stream
      that never leaves, is the other end of the same law.

PROPERTY 2. THE ARROW LIVES ONLY IN FORESIGHT, AND FORESIGHT NEEDS A FALL LONG ENOUGH TO SEE.
 The store alone prefers a climb and a drop to a quick rise and a long fall (version 1 read the nursery higher
 backwards for that reason): paid in one piece a store is worth E^p, paid in m pieces less, down to m^(1-p) of it, and
 a store built late has faded less. Only (1 + g A) answers that, and A is never more than 1 - exp(-(the fall's
 length)/H). So where a line holds its last note, the walk home is short, A is small, and turning the line round is
 near a shift of the same repeating figure by the length of the held note.

EXPECTED, written before the run (bare paths, one stream, H = 8 beats = 4 seconds at 120):
  T1  long-short against short-long (a. above): backwards/forwards between 1.50 and 1.62.
  T2  a bar of three against a bar of four (b. above): three/four between 0.84 and 0.90 (the fade helps three a little).
  T3  a line of 8 beats, top on its second note, walked home, the last h beats held at home; and a line of 6 beats in
      the same way. Forwards/backwards: above 1.3 with nothing held (h = 0, 8 beats); FALLING as h grows;
      between 0.85 and 1.15 (a coin) where only three notes move (8 beats with 5 held; 6 beats with 3 held).
FALSE IF T1 or T2 falls outside its band (then property 1 is not what the counterexamples show), or if T3's ratio
does not fall as the held note grows (then property 2 is not why held ends read higher backwards).
"""
import numpy as np
import equations as E

E.CLOCK = 1
E.KNOWN = 0
H = 8.0


def q(levels, durs, unit):
    levels, durs = np.asarray(levels, float), np.asarray(durs, float)
    on = np.concatenate([[0.0], np.cumsum(durs)[:-1]])
    T = float(durs.sum())
    return E.core(on, durs, levels, [("unit", np.arange(0, T + 1e-9, unit))], H=H)


def line(n, h):
    m = n - h                                            # the notes that move, a beat each; then one held note at home
    top = 3.0
    lv = [top / 2, top] + list(np.linspace(top, 0, m)[1:-1]) if m > 3 else [top / 2, top, top / 2][:m]
    lv = lv[:m]
    return (lv + [0.0], [1.0] * m + [float(h)]) if h else (lv, [1.0] * m)


if __name__ == "__main__":
    p = E.P_WORTH
    f = q([0, 1] * 64, [2 / 3, 1 / 3] * 64, 2.0); b = q([0, 1] * 64, [1 / 3, 2 / 3] * 64, 2.0)
    print(f"T1  long-short {f:.4f}; short-long {b:.4f}; backwards/forwards {b / f:.3f}   (derived, bare: {2 ** (p / 2):.3f})")
    three = q([0, 1, 1] * 32, [1.0] * 96, 3.0); four = q([0, 1, 1, 1] * 24, [1.0] * 96, 4.0)
    print(f"T2  bar of three {three:.4f}; bar of four {four:.4f}; three/four {three / four:.3f}   (derived, bare: {(4 / 3) ** (1 - p) * (8 / 9) ** (p / 2):.3f})")
    for n, hs in ((8, (0, 2, 4, 5)), (6, (0, 2, 3))):
        for h in hs:
            lv, du = line(n, h)
            reps = 96 // n
            fw = q(lv * reps, du * reps, float(n)); bw = q(lv[::-1] * reps, du[::-1] * reps, float(n))
            print(f"T3  line of {n} beats, {h} held, {n - h} moving {['%.1f' % x for x in lv]}: forwards {fw:.4f}; backwards {bw:.4f}; forwards/backwards {fw / bw:.3f}")
