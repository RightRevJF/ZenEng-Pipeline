"""A check of (b), (c) and (d) under ledger A51 (first principles, 31 Dec 03:36 ET: "why the
repeat always wins"), in a learner of my own.  Made-up forms only: lines are letters.

(b) set a line against this song's own average and not against custom,
        right here = log2[P(x | what came just before) / P(x | anywhere in this song)],
    and a loop comes to nothing exactly, as a song of lines all different does.
(c) then the ROUND wins: A B C A B C A B of all 4,140 forms of eight lines.
(d) no weighted sum of rightness and news has a middle: a(H - U) + bU is greatest at a round
    if b < a and at noise if b > a.  H = how varied the lines are; U = how unsure he is of
    the next, having heard the last.

MY LEARNERS (first principles' script was scratch and is not in the repository, so its
figures 5.7 and 5.1 are not expected to come out to the digit; the ORDER is what is checked):
  m = the number of different lines heard so far.  For a line heard before,
     just before:  (times this line has followed the last one + 1/2) / (times the last one has been followed + m/2)
     anywhere:     (times this line has been sung + 1/2) / (lines sung so far + m/2)
  A new line costs both hearers the same, so it adds nothing; and so the chance of a new
  line drops out of every term.

FORECASTS (written 31 Dec 03:5x ET, before any run):
  F1  (b): the loop is 0 exactly, and eight different lines are 0 exactly.
  F2  (c): of the 4,140 forms of eight lines the top is A B C A B C A B (by hand: 4.65, with
      A B A B A B A B 4.32 and A B C D A B C D 4.22).  The five highest are all rounds or
      rounds with one line astray.
  F3  (c): of the 115,975 forms of ten lines the top is A B C A B C A B C A.
  F4  (d): for 20,000 chains on four lines drawn at random, the point (H, U) of the settled
      chain lies in the triangle 0 <= U <= H <= 2 bits, whose corners are the loop (0, 0),
      the round (2, 0) and noise (2, 2).  So no chain beats the best corner for any weights.
  F5  mine: H and U are the same for a settled chain and for that chain run backwards (to
      1e-9).  So no sum of rightness and news tells a song from the song backwards.
  F6  mine, the edge of (d): it is about SUMS.  The product (H - U) * U is 0 at all three
      corners and 1.00 at a chain on four lines in which each line is followed by one of two
      others, evenly (H = 2, U = 1).

RESULT: (to be written after the one run)
"""
import math, random

def forms(n):
    def rec(prefix, k):
        if len(prefix) == n:
            yield tuple(prefix); return
        for c in range(k + 1):
            yield from rec(prefix + [c], max(k, c + 1))
    yield from rec([0], 1)

def right_here(f):
    tot = 0.0; cnt = {}; foll = {}; pair = {}
    for t, x in enumerate(f):
        if t > 0 and x in cnt:
            m = len(cnt); b = f[t - 1]
            p = (pair.get((b, x), 0) + 0.5) / (foll.get(b, 0) + m / 2)
            q = (cnt[x] + 0.5) / (t + m / 2)
            tot += math.log2(p / q)
        if t > 0:
            b = f[t - 1]; foll[b] = foll.get(b, 0) + 1; pair[(b, x)] = pair.get((b, x), 0) + 1
        cnt[x] = cnt.get(x, 0) + 1
    return tot

def name(f): return " ".join("ABCDEFGHIJ"[c] for c in f)

def settled(T):
    K = len(T); pi = [1 / K] * K
    for _ in range(4000):
        pi = [sum(pi[i] * T[i][j] for i in range(K)) for j in range(K)]
    return pi
def ent(p): return -sum(x * math.log2(x) for x in p if x > 0)
def HU(T):
    pi = settled(T)
    return ent(pi), sum(pi[i] * ent(T[i]) for i in range(len(T))), pi

def main():
    print(f"F1 loop {right_here((0,) * 8):.3f}; all different {right_here(tuple(range(8))):.3f}")
    for n in (8, 10):
        sc = sorted(((right_here(f), f) for f in forms(n)), reverse=True)
        print(f"F{2 if n == 8 else 3} {len(sc)} forms of {n}; top five:")
        for v, f in sc[:5]: print(f"     {v:.2f}  {name(f)}")
        if n == 8:
            for g in ((0, 1) * 4, (0, 1, 2, 3) * 2, (0, 0, 1, 1) * 2):
                print(f"     {right_here(g):.2f}  {name(g)}")
            print(f"     lowest {sc[-1][0]:.2f}  {name(sc[-1][1])}")
    rng = random.Random(20261231); K = 4; out = 0; worst = 0.0; best = {}
    W = [(1, 0.5), (1, 2), (1, 1), (0.3, 1), (2, 0.1)]
    for _ in range(20000):
        T = []
        for i in range(K):
            w = [rng.expovariate(1) ** rng.choice((1, 3, 6)) for _ in range(K)]
            s = sum(w); T.append([x / s for x in w])
        H, U, pi = HU(T)
        out += not (-1e-9 <= U <= H + 1e-9 <= 2 + 2e-9)
        for a, b in W: best[(a, b)] = max(best.get((a, b), -9), a * (H - U) + b * U)
        Tb = [[pi[j] * T[j][i] / pi[i] for j in range(K)] for i in range(K)]
        Hb, Ub, _ = HU(Tb)
        worst = max(worst, abs(H - Hb), abs(U - Ub))
    print(f"F4 chains outside the triangle: {out} of 20000; best found against best corner:",
          {w: (round(best[w], 3), round(max(0, 2 * w[0], 2 * w[1]), 3)) for w in W})
    print(f"F5 worst difference forwards against backwards: {worst:.1e}")
    T = [[0, .5, .5, 0], [0, 0, .5, .5], [.5, 0, 0, .5], [.5, .5, 0, 0]]
    H, U, _ = HU(T)
    print(f"F6 H = {H:.2f}, U = {U:.2f}, product {(H - U) * U:.2f}; corners 0, 0, 0")

if __name__ == "__main__":
    main()
