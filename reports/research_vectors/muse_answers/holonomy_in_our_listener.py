"""The Muse's holonomy (IDEA_holonomy.md) read with research vectors' own key listener (PATH §12, moving_home.belief:
a hidden Markov model over 24 keys, Krumhansl-Kessler evidence, RHO = 1/64 a half-beat), unchanged. No new rule.
H = the listener's most likely key at the returning sonority, in fifths from its most likely key at the departure.
The Muse's three made-up songs, one chord a bar (whole-note triads), no tune."""
import sys, numpy as np
sys.path.insert(0, "../path")
import expectation_path as EP, moving_home as MH
FIFTHS = {pc: (pc * 7) % 12 for pc in range(12)}       # pc -> position on the circle of fifths (C=0, G=1, ...)
def fifths(a, b):
    d = (FIFTHS[b % 12] - FIFTHS[a % 12]) % 12; return d - 12 if d > 6 else d
def song(chords):
    har = [(4.0 * i, 4.0, r, q) for i, (r, q) in enumerate(chords)]
    return EP.song([], har)
def key_at(T, B, t):
    i = int(np.argmin(abs(T - t))); k = int(np.argmax(B[i])); return k % 12, ("maj" if k < 12 else "min")
cases = {"A: C F G C": [(0, ""), (5, ""), (7, ""), (0, "")],
         "B: C F Bb C G C": [(0, ""), (5, ""), (10, ""), (0, ""), (7, ""), (0, "")],
         "Lazy: (C Am F G) x4, C": [(0, ""), (9, "m"), (5, ""), (7, "")] * 4 + [(0, "")]}
for name, ch in cases.items():
    T, B = MH.belief(song(ch))
    k0 = key_at(T, B, 3.5)                      # end of the first C bar
    rets = [i for i, c in enumerate(ch) if c == (0, "") and i > 0]
    out = []
    for i in rets:
        k = key_at(T, B, 4.0 * i + 3.5); out.append((i, k, fifths(k0[0], k[0])))
    print(name, "| key after the first C:", k0, "| at each return to C (bar, key, H in fifths):", out)
# a stronger journey, added after the three above were read (said so): more bars in F's region before C returns
extra = {"B2: C F Bb F Bb F C G C": [(0, ""), (5, ""), (10, ""), (5, ""), (10, ""), (5, ""), (0, ""), (7, ""), (0, "")],
         "B3: C (F Bb Gm C7 F) x2 C G C": [(0, "")] + [(5, ""), (10, ""), (7, "m"), (0, "7"), (5, "")] * 2 + [(0, ""), (7, ""), (0, "")]}
for name, ch in extra.items():
    T, B = MH.belief(song(ch))
    k0 = key_at(T, B, 3.5); rets = [i for i, c in enumerate(ch) if c[0] == 0 and c[1] == "" and i > 0]
    print(name, "| first:", k0, "| returns:", [(i, key_at(T, B, 4.0 * i + 3.5), fifths(k0[0], key_at(T, B, 4.0 * i + 3.5)[0])) for i in rets])
