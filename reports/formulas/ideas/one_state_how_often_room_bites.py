"""A CHECK for learning progress (its ask of 2 Jan 04:29, "the count in 1 and 2, if anybody wants to lean on it").

Formulas window, 2 January 2027, 05:44 ET. Made-up customs and made-up lines only. No song opened. Their script not opened.
Read for it: their post, their FORECAST page, and points 10 and 11 of their formula page.
Their page does not give the draw of its customs, so I cannot make their two figures again to the unit.
What I can do is build a custom of my own and see whether the SIZE is the custom's or the formula's.

BY HAND, BEFORE THE RUN.
 (a) A line is "plain all through" when each note after the first is the likeliest after the one before.
     If that happens with chance r at each step, a line of eight is plain with chance about r^7.
     One in twenty is r = 0.65. So the figure is a statement of how peaked the made-up custom is.
 (b) Two plans of the same length over the same lines differ by some line coming oftener and another less
     often. The order settles the pair only if every line that comes LESS often is plain all through
     (no strange note in it). With two lines there is always just one such line. So the share settled is
     the share of plain lines, and a little more or less with three lines. "One in thirteen" beside
     "one in twenty" is of that size.

MY CUSTOM (stated, not theirs): eight notes 0..7, home = 0; from note i the chance of j goes as
exp(-|i - j| / s) x (1 + g if j is home), with s drawn evenly from 0.5 to 2 and g from 0 to 3, a new custom
for every line or pair of lines. Lines of eight notes, the first drawn evenly, the rest from the custom.
Plans: two lines, four places, each line at least once: (1,3), (2,2), (3,1); three pairs of plans.

WHAT I SAY BEFORE THE RUN:
 K1. Plain all through: between 1 and 15 in 100 of lines (theirs: nearly 5).
 K2. The last note alone is the likeliest: between 35 and 65 in 100 (theirs: 53).
 K3. Pairs of plans the order settles: between 1 in 40 and 1 in 8 (theirs: 1 in 13); and, by (b), within a
     third of K1's share either way, for of my three pairs two have one losing line and one has one too.
 K4. By sharpness: with s under 0.8 alone, plain lines are more than three times as common as with s over 1.5.
If K4 holds, the figures are the custom's doing. What stands whatever the custom is the reason in (b).

RESULT (one run, 2 January, after the forecasts were pushed at cae5129c4; 40,000 lines and 40,000 pairs of lines):
 K1 HELD. Plain all through: 4.6 in 100 (theirs: nearly 5).
 K2 HELD. The last note the likeliest: 53.7 in 100 (theirs: 53).
 K3 HELD IN ITS FIRST HALF, FAILED IN ITS SECOND. Pairs settled: 10,389 of 120,000, one in 11.6 (theirs: one in 13).
    But that is 8.7 in 100, nearly TWICE K1's share and not "within a third of it".
    MY (b) WAS WRONG BY HALF: a pair of plans has a losing line each way round, so there are two chances for the
    order to settle it, and the share settled is near 2 x p x (1 - p) for two lines, p the share of plain lines.
    (2 x 0.046 x 0.954 = 8.8.) Their "one in thirteen beside one in twenty" is of that kind.
 K4 HELD. Sharp customs (s under 0.8): 11.6 in 100 plain; flat ones (s over 1.5): 1.6. Seven times.
SO: learning progress's two figures come out at the same size in a custom of my own, and the size is the
custom's: how peaked it is made. What does not hang on the custom is the reason: a pair of plans of the same
length is settled only when a line that gives way has no strange note in it.
"""
import random
from math import exp

def custom(r):
    s = r.uniform(.5, 2); g = r.uniform(0, 3)
    P = []
    for i in range(8):
        w = [exp(-abs(i - j) / s) * (1 + (g if j == 0 else 0)) for j in range(8)]
        t = sum(w); P.append([x / t for x in w])
    return P, s

def line(r, P):
    x = [r.randrange(8)]
    for _ in range(7): x.append(r.choices(range(8), P[x[-1]])[0])
    return x

def strange(x, P): return [t for t in range(1, 8) if P[x[t - 1]][x[t]] < max(P[x[t - 1]])]

if __name__ == "__main__":
    r = random.Random(20270102); N = 40000
    plain = last = 0; by = {"sharp": [0, 0], "flat": [0, 0]}
    for _ in range(N):
        P, s = custom(r); x = line(r, P); st = strange(x, P)
        plain += not st; last += 7 not in st
        k = "sharp" if s < .8 else "flat" if s > 1.5 else None
        if k: by[k][0] += 1; by[k][1] += not st
    settled = pairs = 0; plans = [(1, 3), (2, 2), (3, 1)]
    for _ in range(N):
        P, _s = custom(r); L = [line(r, P) for _ in range(2)]; S = [bool(strange(x, P)) for x in L]
        for a in range(3):
            for b in range(a + 1, 3):
                X, Y = plans[a], plans[b]; pairs += 1
                x_ge = all(X[i] >= Y[i] for i in range(2) if S[i]); y_ge = all(Y[i] >= X[i] for i in range(2) if S[i])
                settled += x_ge != y_ge
    print(f"K1 plain all through: {100 * plain / N:.1f} in 100")
    print(f"K2 last note the likeliest: {100 * last / N:.1f} in 100")
    print(f"K3 pairs settled: {settled} of {pairs} = 1 in {pairs / max(1, settled):.1f} = {100 * settled / pairs:.1f} in 100")
    for k, (n, p) in by.items(): print(f"K4 {k}: {n} lines, plain {100 * p / n:.1f} in 100")
