"""Tempo under version 4 (one clock, one span): what do the equations fix, beats or seconds? (formulas window, 18 Dec 2026; bare.)
Version 4's best journey lasts 16 to 32 seconds whatever the tempo. If so, the equations do not prefer slow as such:
they fix the length of a journey in SECONDS, and a faster song must have more bars to its lines and sections.
For each tempo, every form of 4 beats x (2, 4 or 8 bars to a line) x (2, 3 or 4 lines to a section) x 4 sections is
given its ceiling by the law of shares (each scale's best journey, effort shared by the law), read in seconds.

WHAT I EXPECT, written before the run:
 1. At each tempo the best form's SECTION lasts between 12 and 64 seconds; in bars it grows with the tempo
    (the best section at 180 a minute has at least twice the bars of the best at 60).
 2. Across tempos the best forms' ceilings differ by under 10%: once the form may change, tempo is nearly free.
 3. For a FIXED form of 8-bar sections (4 x 2 x 4) the best tempo lies between 60 and 120; for 16-bar sections
    (4 x 4 x 4) it is no slower.
"""
import math
import numpy as np
import equations as E

E.CLOCK = 1
E.KNOWN = 0


def ceiling(beats, bars, lines, secs, bpm):
    H = E.SPAN_SEC * bpm / 60.0
    e = 2 / (2 - E.P_WORTH)
    a = [E.rate(n, unit=u, H=H) for n, u in ((beats, 1), (bars, beats), (lines, beats * bars), (secs, beats * bars * lines))]
    return sum(x ** e for x in a) ** (1 / e) * (60.0 / bpm) ** (E.P_WORTH - 1)


if __name__ == "__main__":
    tempos = (60, 90, 120, 150, 180, 240)
    forms = [(4, b, l, 4) for b in (2, 4, 8) for l in (2, 3, 4)]
    table = {(f, t): ceiling(*f, t) for f in forms for t in tempos}
    print("form (beats x bars x lines x sections): ceiling in seconds' units, by tempo;  * the best form at that tempo")
    best = {t: max(forms, key=lambda f: table[(f, t)]) for t in tempos}
    for f in forms:
        print(f"  4 x {f[1]} x {f[2]} x 4  (section of {f[1] * f[2]:2d} bars): " + "  ".join(f"{t}: {table[(f, t)]:.3f}{'*' if best[t] == f else ' '}" for t in tempos)
              + f"    its best tempo: {max(tempos, key=lambda t: table[(f, t)])}")
    print()
    for t in tempos:
        f = best[t]; bars = f[1] * f[2]
        print(f"  at {t:3d} a minute the best form has sections of {bars:2d} bars = {bars * 4 * 60.0 / t:5.1f} seconds, lines of {f[1] * 4 * 60.0 / t:4.1f} seconds; ceiling {table[(f, t)]:.3f}")
