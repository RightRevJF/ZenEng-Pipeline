"""Why might the engine's verses read higher with their lines in reverse order? A bare-path check of one cause
(formulas window, 18 Dec 2026, 21:45 ET). No song.

THE FACTS TO EXPLAIN (the maintainer, 16:07 and 19:12): in songs 76 and 79 the line scale's worth rises 41% and 61%
when each verse's lines are put in reverse order, with no change in effort; yet their lines and verses peak EARLY
(a line's top at 0.32 of its length; 76's verses at line 3 or 4), which is the quick rise and long fall Q is meant to
like. My two predictions that they peak late were false.

THE CAUSE I NOW DERIVE. In the set "a fall" is Z ONLY COMING DOWN: one unbroken descent is one return. A quick rise is
two or three steps and is clean. A long fall in any real tune is not: it comes down with small steps back up (the
paper's gap-fill, Window 51, is exactly a descent that changes direction). The set then reads the long fall as many
short falls, each paying a small share with almost nothing seen coming, because foresight by pace is bounded by the
length of the unbroken descent. Turn the song round and the clean stretch, which was the rise, becomes the fall:
ONE return, paid whole, seen coming over its whole length. So a wandering fall reads better backwards. My bare lines
this morning all walked home without a step back; the toy flattered the set.

THE CHECK. A line of 14 beats: up 2, 4, 6 and then home. Two ways home with the SAME notes in a different order:
   clean:      5.5 5 4.5 4 3.5 3 2.5 2 1.5 1 0.5
   wandering:  5 5.5 4 4.5 3 3.5 2 2.5 1 1.5 0.5      (each pair turned round: down two, up one)
EXPECTED, written before the run:
  W1  clean: forwards over backwards above 1.3.
  W2  wandering: forwards over backwards UNDER 1.0.
  W3  forwards, the wandering line reads at least 20% under the clean one (same notes, same store, same effort).
FALSE IF W2 is 1.1 or more: then the broken fall is not why, and I have no cause.
"""
import equations as E
import equations_two_properties as B

E.CLOCK = 1
E.KNOWN = 0

RISE = [2.0, 4.0, 6.0]
CLEAN = [5.5, 5, 4.5, 4, 3.5, 3, 2.5, 2, 1.5, 1, 0.5]
WANDER = [5, 5.5, 4, 4.5, 3, 3.5, 2, 2.5, 1, 1.5, 0.5]

if __name__ == "__main__":
    out = {}
    for nm, fall in (("clean", CLEAN), ("wandering", WANDER)):
        lv = RISE + fall
        fw = B.q(lv * 8, [1.0] * (len(lv) * 8), float(len(lv)))
        bw = B.q(lv[::-1] * 8, [1.0] * (len(lv) * 8), float(len(lv)))
        out[nm] = fw
        print(f"  {nm:10s} forwards {fw:.4f}; backwards {bw:.4f}; forwards over backwards {fw / bw:.3f}")
    print(f"  W3: wandering over clean, forwards {out['wandering'] / out['clean']:.3f}")
