"""Where does Q want a line's long note? (formulas window, 18 Dec 2026). A bare path, one stream; no song.

Five mends were tried against "time away is cheap" (EQUATIONS 5.6); none cured it, and leaving the bar stream out only
took away its worst symptom. This check states the fault that is left in one picture.
A line of 8 beats: 1.5, 3, 2, 1, 0 (up to the top on its second note, walked home). One note is 4 beats long.
   (a) the last, at home: the held line end every song has, and the engine's own shape;
   (b) the top.
DERIVED BEFORE THE RUN. Above the line's mean both hold the same store (3.75), but (a) spends effort 5.7 on it and
(b) 3.5: low and long beats high and short. So Q should read (b) above (a) by about (5.7/3.5)^(p/2) = 1.37, less
whatever foresight gives (a) for its walked fall.
EXPECTED: (b) over (a) between 1.1 and 1.6. That is the set saying "hold the summit, clip the cadence".
FALSE IF (b) over (a) is under 1: then the fault is not what I think it is.
"""
import equations as E
import equations_two_properties as B

E.CLOCK = 1
E.KNOWN = 0

if __name__ == "__main__":
    lv = [1.5, 3.0, 2.0, 1.0, 0.0]
    a = B.q(lv * 12, [1, 1, 1, 1, 4] * 12, 8.0)
    b = B.q(lv * 12, [1, 4, 1, 1, 1] * 12, 8.0)
    c = B.q(lv * 12, [4, 1, 1, 1, 1] * 12, 8.0)
    print(f"long note at home, the line's end (a): {a:.4f}")
    print(f"long note at the top (b):               {b:.4f}    (b) over (a) {b / a:.3f}")
    print(f"long note on the way up (first note):   {c:.4f}    over (a) {c / a:.3f}")
