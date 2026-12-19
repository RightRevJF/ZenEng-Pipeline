"""Is a wandering fall a fault of the set, or of a missing rung in its ladder of scales? Bare paths
(formulas window, 18 Dec 2026, 23:45 ET). No song.

WHERE THINGS STAND. I found that a fall which wanders reads as many small returns and so reads higher backwards, and
proposed TREND (a fall goes on through a step back). TREND mended the engine's thirteen (5 to 3 higher backwards; 76
and 79 no longer gain from reversed lines: both my expectations there held) and FAILED on made-up songs (damage 0.73):
it pays a scramble's wandering as whole returns too. It is dropped. The fault is real; the mend was wrong.
A SECOND LOOK AT MY OWN CHECK. The bare line of equations_wiggle_check.py was read with ONE scale above the note: the
line. The set has more: a wander at one scale is exactly what the scale above is for. Taken in twos, the wandering
fall's means come down cleanly (3, 5.5, 4.75, 3.75, 2.75, 1.75, 1), so a bar scale between note and line should pay it
as ONE return there, with no change to what a fall is. And a scramble's wandering does not survive averaging, which
is what TREND got wrong.
SO THE PREDICTION: the fault lives where the ladder of scales has a rung missing. In the object the rungs are note,
bar, line, section. Between a line and a section there is none, and the engine's verse-only songs put six to eight
lines in a section (the made-up songs and the solver's: four). 76 and 79 gained in the LINE scale's worth when a
verse's lines were reversed.

EXPECTED, written before the run (H = 8 beats; no TREND):
  G1  the wandering line of equations_wiggle_check.py read with a rung of 2 beats between note and line:
      forwards over backwards ABOVE 1.0 (it was 0.725 with no such rung).
  G2  the clean line with the same rung: forwards over backwards still above 1.2.
  G3  eight units in a section, wandering down (6 8 7.5 6 6.5 4.5 5 3 ...), read as units in a section only:
      forwards over backwards UNDER 1.0; read with a rung of PAIRS between: ABOVE 1.0.
  G4  the same eight units SCRAMBLED (a fixed shuffle), with the rung of pairs: reads under the wandering original
      forwards (averaging does not pay a scramble as TREND did).
FALSE IF G1 or G3's second half fails: then a missing rung is not the cause, and I have no mend.
"""
import numpy as np
import equations as E
import equations_wiggle_check as W

E.CLOCK = 1
E.KNOWN = 0
H = 8.0


def q(levels, unit, rungs, reps=8):
    lv = np.array(list(levels) * reps, float)
    du = np.full(len(lv), float(unit))
    on = np.concatenate([[0.0], np.cumsum(du)[:-1]])
    T = float(du.sum())
    scales = [(f"r{r}", np.arange(0, T + 1e-9, r * unit)) for r in rungs]
    return E.core(on, du, lv, scales, H=H)


if __name__ == "__main__":
    for nm, fall in (("clean", W.CLEAN), ("wandering", W.WANDER)):
        lv = W.RISE + fall
        for rungs, tag in (((14,), "note, line"), ((2, 14), "note, twos, line")):
            fw, bw = q(lv, 1.0, rungs), q(lv[::-1], 1.0, rungs)
            print(f"  {nm:10s} scales {tag:18s}: forwards {fw:.4f}; backwards {bw:.4f}; forwards over backwards {fw / bw:.3f}")
    sec = [6.0, 8.0, 7.5, 6.0, 6.5, 4.5, 5.0, 3.0]              # eight lines of a verse, by mean height: up, then wandering down
    rng = np.random.default_rng(7); scr = list(rng.permutation(sec))
    for rungs, tag in (((8,), "lines in a section"), ((2, 8), "lines, pairs, section")):
        fw, bw, sc = q(sec, 8.0, rungs, reps=6), q(sec[::-1], 8.0, rungs, reps=6), q(scr, 8.0, rungs, reps=6)
        print(f"  eight lines, {tag:22s}: forwards {fw:.4f}; backwards {bw:.4f}; forwards over backwards {fw / bw:.3f}; scrambled {sc:.4f} ({sc / fw:.2f} of forwards)")
