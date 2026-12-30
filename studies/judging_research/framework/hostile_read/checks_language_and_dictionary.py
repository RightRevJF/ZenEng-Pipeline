"""Judging research, 30 Dec 2026 02:17 pass: arithmetic for the hostile reading of deep
reading's READING_is_music_a_language.md and DICTIONARY_first_edition.md (branch
deep-reading at 144de274). Made-up lines only; no song opened; no data of any study is
held here: only the published design (24 orders of four notes) and the published
coefficients of Eerola, Friberg and Bresin 2013, Table 1, as read through the tool.
Written without reading the other windows' scripts."""
import itertools
from collections import Counter
from math import comb, log2
import numpy as np

def dear(x):  # pairs with the higher note later (A40's cost)
    return sum(1 for i in range(len(x)) for j in range(i + 1, len(x)) if x[j] > x[i])
def steps(l): return [l[i + 1] - l[i] for i in range(len(l) - 1)]

# ---- READING section 5: what Sievers's two moving signs part among A40's 505
P6 = list(itertools.permutations(range(6)))
A = [p for p in P6 if dear(p) == 1]; B = [p for p in P6 if dear(p) == 7]
songs = [a + a + b + a for a in A for b in B]
lines = lambda s: [s[i:i + 6] for i in range(0, 24, 6)]
def parts(f):
    c = Counter(f(s) for s in songs)
    return 1 - sum(comb(v, 2) for v in c.values()) / comb(len(songs), 2)
up    = lambda s: tuple(sum(d > 0 for d in steps(l)) for l in lines(s))
span  = lambda s: tuple(sum(abs(d) for d in steps(l)) for l in lines(s))
big1  = lambda s: tuple(sum(abs(d) > 1 for d in steps(l)) for l in lines(s))
big2  = lambda s: tuple(sum(abs(d) > 2 for d in steps(l)) for l in lines(s))
print("[READING 5] A =", len(A), " B =", len(B), " songs =", len(songs))
print("  direction (rising steps, line by line):          %.1f in 100" % (100 * parts(up)))
print("  size as summed span of the steps, line by line:  %.1f" % (100 * parts(span)))
print("  both:                                            %.1f" % (100 * parts(lambda s: (up(s), span(s)))))
print("  size as Sievers's share of big steps (big = 2+): %.1f ; with direction %.1f"
      % (100 * parts(big1), 100 * parts(lambda s: (up(s), big1(s)))))
print("  size as share of big steps (big = 3+):           %.1f ; with direction %.1f"
      % (100 * parts(big2), 100 * parts(lambda s: (up(s), big2(s)))))

# ---- DICTIONARY section 5: the design of Mednicoff and others 2018 (24 orders of 4 notes)
P4 = list(itertools.permutations(range(4)))
d = np.array([dear(p) for p in P4]); last = np.array([p[-1] for p in P4], float)
print("\n[DICTIONARY 5] cost classes of the 24 orders:", sorted(Counter(d.tolist()).items()))
eq = [(i, j) for i in range(24) for j in range(i + 1, 24) if d[i] == d[j]]
print("  pairs of equal cost:", len(eq), " of them ending on different notes:",
      sum(P4[i][-1] != P4[j][-1] for i, j in eq), "(the page: 33)")
def within(y):
    y = np.asarray(y, float); tot = ((y - y.mean()) ** 2).sum()
    return sum(((y[d == k] - y[d == k].mean()) ** 2).sum() for k in set(d.tolist())) / tot
for name, H in [("ranks", [0, 1, 2, 3]), ("semitones, major", [0, 4, 7, 12]), ("semitones, minor", [0, 3, 7, 12])]:
    h = np.array([H[p[-1]] for p in P4], float)
    print(f"  share of variance between twins, heights as {name}: ending alone {within(h):.3f}; effort alone {within(d):.3f}")
y = 0.06 * d + 0.18 * last
print("  the page's fitted line 0.06 x dear + 0.18 x (last note's rank): share between twins %.3f" % within(y))
print("  a rise INTO the last note: the last note's rank = rises into it, so it counts 0.06 + 0.18 = 0.24, %.1f times 0.06" % (0.24 / 0.06))
print("  bits: +0.35 for 0.66 implies a base of %.3f; with base 0.5: %+.2f and %+.2f; between the two orders %.2f bits"
      % (0.66 / 2 ** 0.35, log2(.66 / .5), log2(.48 / .5), log2(.66 / .48)))

# ---- DICTIONARY section 3: Eerola 2013 Table 1 (beta per level, linear coding) x (levels - 1)
levels = {"mode": 2, "tempo": 5, "register": 6, "dynamics": 5, "articulation": 4}
beta = {"mode": (1.77, -1.6, 0.43, -0.74), "tempo": (0.25, -0.32, -0.27, 0.07),
        "register": (0.18, -0.05, 0.15, -0.23), "dynamics": (-0.01, -0.05, -0.28, 0.20),
        "articulation": (0.14, -0.18, -0.10, -0.03)}
print("\n[DICTIONARY 3] end to end = beta x (levels - 1); happy, sad, peaceful, scary:")
for k, b in beta.items():
    print(f"  {k:12s}", "  ".join(f"{x * (levels[k] - 1):+.2f}" for x in b))
