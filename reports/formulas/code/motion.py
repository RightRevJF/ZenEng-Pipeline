"""MOTION: a quantity of the whole path (formulas window, 17 Dec 2026, under ORDER_the_path.md).
For test songs' PATH_YARDSTICK.md: python3 path_test.py --measure <this file>. It defines P. Higher = a better path.

THE PATH. At each sounding note the song stands at a distance from its own home on four ladders, each counted in whole
steps of its own kind (assumed: one step counts alike on each; no fitted weight):
  harmony ... the sounding chord's root, in fifths from the home chord (home 0; the chords a fifth above and below 1;
              then 2, 3, 4, 5), 0 where no chord sounds
  between ... 0 if the tune's note is a tone of the sounding chord, 1 if it is not (the tune against the harmony)
  tune ...... the note's distance from the song's home pitch, in scale steps to the nearer home (0 to 3)
  bar ....... where the note starts: 0 on the bar's first beat, 1 on another beat, 2 between beats
X(t) = their sum = how far from home the song stands. Time is sounding time (rests are not walked), so a bar of silence
changes nothing; every ladder is counted from the song's own home, so transposing changes nothing.

THE QUANTITY (MOTION.md sections 3 and 4). A store charges while the song is away and is paid out when it comes back.
For every level L and every time r the path comes back down through L, having gone up through it at s:
      E(L, r) = integral from s to r of (X(t) - L) k(r - t) dt        what is in the store, above that level, at that return
      k(u) = (u + 1 beat)^(-1/2)                                      how long tension is carried (borrowed: the power-law
                                                                      forgetting of ACT-R, d = 0.5; the same the FRAMEWORK borrows)
A return is worth the square of what it pays out (assumed: worth as energy; MOTION.md Theorem 2 shows why it must grow
faster than the store itself, or no song would leave home).
      P = [ sum over levels and returns of E(L, r)^2 ] / [ (integral of X^2 dt) x (integral_0^T k^2) x (top level) ]
so 0 <= P <= 1: of all that the song spent on being away, the share its own returns pay back.

WHAT I EXPECT, written before any run of path_test.py:
  T1 sections shuffled ........ reads differently. But weakly: where two sections each end fully at home, changing their
                                order changes nothing here. I expect the mark of 0.10 s to be met, not by much.
  T2 lines shuffled ........... reads differently.
  T3 backwards ................ reads differently, and LOWER for most songs is not expected on made-up songs: their paths
                                were not built to rise toward returns. The mark only asks for a change. Met.
  T4 chords re-chosen ......... reads differently. Met.
  T5 every chord home ......... reads differently. Met (two ladders go to nothing).
  T6 rhythm re-dealt .......... reads differently. Met (the bar ladder and every length change).
  T7 transposed, T8 silence ... exact.
  T9 not a count of returns ... met: nothing here counts a return of material; twins move it.
  T10 gross damage lowers P on every song: I EXPECT A FAILURE. The generator's songs were not made to store and pay
                                back, so a scramble is as likely to raise P as to lower it. On songs that are good
                                paths it should fall; these are not known to be.
  T11 the clone test .......... I EXPECT A FAILURE on some part. P has one best kind of tension curve (long climbs paid
                                at their ends), and by IDENTITY.md 8.15 a climb pins what the measure reads. The notes
                                that realise that curve are free; the chord motion and home-chord share are not.
Constants: the exponent 0.5 and the one-beat offset of k (borrowed); the square (assumed). Nothing is fitted.
"""
import math
import numpy as np

SCALE = [0, 2, 4, 5, 7, 9, 11]
FIFTHS = {0: 0, 4: 1, 3: 1, 1: 2, 5: 3, 2: 4, 6: 5}


def _degree(m, key):
    pc = (m - 60 - key) % 12
    return max(i for i, v in enumerate(SCALE) if v <= pc)


def path(song):
    """(sounding-time onset, length, X) for every sounding note"""
    b = song["beats"]
    out, clock, sound = [], 0.0, 0.0
    for sec in song["sections"]:
        chords = sec.get("chords") or [[] for _ in sec["lines"]]
        for ln, chs in zip(sec["lines"], chords):
            bounds, a = [], 0.0
            for d, r in chs:
                bounds.append((a, a + d, r)); a += d
            u = 0.0
            for d, m in ln:
                if m is not None:
                    r = next((rr for (a0, a1, rr) in bounds if a0 - 1e-9 <= u < a1 - 1e-9), None)
                    deg = _degree(m, song["key"])
                    harmony = FIFTHS.get(r, 0) if r is not None else 0
                    between = 0 if r is None or (deg - r) % 7 in (0, 2, 4) else 1
                    tune = min(deg, 7 - deg)
                    pos = (clock + u) % b
                    bar = 0 if pos < 1e-9 or b - pos < 1e-9 else 1 if abs(pos - round(pos)) < 1e-9 else 2
                    out.append((sound, d, harmony + between + tune + bar))
                    sound += d
                u += d
            clock += u
    return out


def P(song):
    ev = path(song)
    n = len(ev)
    if n < 3:
        return 0.0
    on = np.array([e[0] for e in ev]); dur = np.array([e[1] for e in ev]); X = np.array([e[2] for e in ev], dtype=float)
    end = on + dur
    T = float(end[-1])
    cost = float((X * X * dur).sum())
    top = float(X.max())
    if cost <= 0 or top <= 0:
        return 0.0
    tot = 0.0
    Xi = X.astype(int)
    for j in range(1, n):
        if Xi[j] >= Xi[j - 1]:
            continue                                        # not a return at any level
        r = on[j]                                           # the moment the path comes down
        # each level this descent passes is one return; the journey above a lower level reaches further back
        start = j - 1
        for L in range(Xi[j - 1] - 1, Xi[j] - 1, -1):       # L = level's floor: the band [L, L+1]
            while start - 1 >= 0 and Xi[start - 1] > L:
                start -= 1
            seg = slice(start, j)
            wk = 2.0 * (np.sqrt(r - on[seg] + 1.0) - np.sqrt(r - end[seg] + 1.0))   # the integral of k over each note
            E = float(((X[seg] - (L + 0.5)) * wk).sum())    # read at the band's middle
            tot += E * E                                     # the band is one step wide
    G = math.log(T + 1.0)                                    # integral_0^T of k^2 = ln(T + 1)
    return tot / (cost * G * top)
