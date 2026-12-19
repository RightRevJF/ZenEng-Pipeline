"""A candidate change to what one fall is: A FALL GOES ON THROUGH A STEP BACK (formulas window, 18 Dec 2026).
Bare paths only. No song.

THE FAULT (equations_wiggle_check.py, expectations first, all met): the same eleven notes of a fall, walked home
cleanly or with each pair turned round (down two, up one), read 1.72 against 0.75, and the wandering line reads
HIGHER BACKWARDS (forwards over backwards 0.725; the clean line 1.45). The set calls a fall "Z only coming down", so a
fall that wanders is many small returns, each a small share with nothing seen coming, while the clean rise, turned
round, is one return paid whole.
THE CHANGE, with no constant: a fall goes on through a step back up as long as that step back stays under the height
of the one before it and the next low goes under the last low (lower highs and lower lows are one coming-down). The
whole fall is one return, paid at its lowest point: one share sigma = 1 - Z(low)/Z(top), one store, and foresight by
pace over its whole length (where the last step was a step back, the pace of the fall so far is carried forward).
A fall that never steps back is read exactly as before.

EXPECTED, written before the run (the two lines of equations_wiggle_check.py; H = 8 beats):
  R1  the clean line reads the same as before to three places (1.725 forwards; forwards over backwards 1.450).
  R2  the wandering line: forwards over backwards ABOVE 1.0.
  R3  forwards, the wandering line reads at least 0.8 of the clean one (it was 0.435).
  R4  a deeper wander (down three, up two: 6 3 5 2 4 1 3 0.5 ...) is still one fall forwards: forwards over backwards
      above 1.0.
FALSE IF R2 is 1.0 or under.
"""
import equations as E
import equations_two_properties as B
import equations_wiggle_check as W

E.CLOCK = 1
E.KNOWN = 0
DEEP = [3.0, 5.0, 2.0, 4.0, 1.0, 3.0, 0.5, 2.5, 0.4, 1.5, 0.3]

if __name__ == "__main__":
    for sw in (0, 1):
        E.TREND = sw
        print(f"\n{'TREND (the candidate)' if sw else 'as now'}")
        out = {}
        for nm, fall in (("clean", W.CLEAN), ("wandering", W.WANDER), ("deep wander", DEEP)):
            lv = W.RISE + fall
            fw = B.q(lv * 8, [1.0] * (len(lv) * 8), float(len(lv)))
            bw = B.q(lv[::-1] * 8, [1.0] * (len(lv) * 8), float(len(lv)))
            out[nm] = fw
            print(f"  {nm:12s} forwards {fw:.4f}; backwards {bw:.4f}; forwards over backwards {fw / bw:.3f}")
        print(f"  wandering over clean, forwards {out['wandering'] / out['clean']:.3f}")
