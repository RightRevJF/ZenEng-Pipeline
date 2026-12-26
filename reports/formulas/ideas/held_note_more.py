"""Two things BUILD_7 left out: the held note counted by how long each pair sounds, and at other distances below the tune.
Formulas window, 26 Dec 2026. MADE-UP tunes only (the tunes of held_note_under.py); it opens no song. No table.
  BY NOTE   what the held note saves, each note of the tune counted once (BUILD_7: the Paid side)
  BY TIME   the same saving with each note counted by its length in beats (the Held side: what is held while it sounds)
Run: python3 held_note_more.py
"""
import random, statistics as st
from math import log2
from fractions import Fraction as Fr
import held_note_under as H

def saved(lines, u, by_time=False):
    q = len({d for ln in lines for d, _ in ln}); place = log2(q); s = 0.0
    for ln in lines:
        for d, r in ln:
            o, _ = H.one(H.pitch(d), u)
            if o < place: s += (place - o) * (r if by_time else 1)
    return s
def cheapest(lines, down=1, by_time=False):
    S = {c: saved(lines, H.FRAME[c] / Fr(2) ** down, by_time) for c in range(7)}; return max(sorted(S), key=lambda c: S[c]), S

if __name__ == "__main__":
    kinds = (("lines end long on one place (A B A C A B A D)", {}), ("a long note mid-line four places above the end; the end short", {"mid": 4}),
             ("a long note mid-line two places above the end; the end short", {"mid": 2}))
    for nm, kw in kinds:
        print("== %s (210 tunes)" % nm)
        for by_time in (False, True):
            for down in (0, 1, 2):
                hit_r = hit_e = hit_l = 0; sv = []
                for e in range(7):
                    for s in range(30):
                        L = H.tune(random.Random(1000 * e + s), e, long_mid=((e + kw["mid"]) % 7 if "mid" in kw else None))
                        b, S = cheapest(L, down, by_time); rc = H.rest_class(L); hit_r += b == rc; hit_e += b == e
                        hit_l += ("mid" in kw) and b == (e + kw["mid"]) % 7; sv.append(S[b])
                print("   %-8s the held note %d octave%s below the tune's lowest octave: it is the rest in %3d; the lines' end place %3d; the long notes' place %3d; saves a median %.1f" % (
                      "by time," if by_time else "by note,", down, "" if down == 1 else "s", hit_r, hit_e, hit_l, st.median(sv)))
