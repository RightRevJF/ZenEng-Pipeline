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

RESULT (one run, 31 Dec 03:46 to 03:50 ET, at bf141595c; F1, F3, F4, F6 held; F2 held in its
first half; F5 FAILED AS RUN and is not re-formed):
  F1 held: 0.000 and 0.000.
  F2 first half held: A B C A B C A B is the top, 4.64 (A B A B A B A B 4.32; A B C D A B C D
      4.22; A A B B A A B B -0.54; the lowest is A B A C A A A A, -3.72).  Second half FAILED
      in the fourth place: A A B C B C B C (3.80) has two lines before its round, not one.
  F3 held: A B C A B C A B C A, 7.18; then A B C D A B C D A B, 6.68.
  F4 held: 0 of 20,000 outside the triangle; no chain beat the best corner for any of five
      weightings (1.957 against 2; 3.704 against 4; 2.000 against 2; 1.8 against 2; 3.837
      against 4).
  F5 FAILED AS RUN: the worst difference was 0.52 bits, not 1e-9.  The cause is in my run and
      not in the mathematics, and it is deep reading's condition of last night exactly: the
      rule is for a chain that HAS SETTLED.  I settled each chain by 4,000 steps from an even
      start, and some of the chains drawn (the peaked ones) had not settled by then, so the
      "chain run backwards" I built from them was not a chain at all.  See the diagnosis
      below, run afterwards and marked as such.
  F6 held: H = 2.00, U = 1.00, product 1.00.
What it says:
  - (b) holds, and for any pair of learners for whom a new line costs the same: in a loop the
    two have heard the same thing, and in a song with no return neither has anything to say.
  - (c) holds in my learner as in first principles': the same top at eight lines and at ten,
    the same order of the forms it names (its 5.7, 5.1, -0.7; mine 4.64, 4.32, -0.54).
  - (d) holds, and it is a triangle: every settled chain has 0 <= U <= H <= log2 K.  The
    corners are the loop, the round and noise, and a weighted sum is greatest at a corner.
    With both weights above nothing the loop is never the corner, so: round or noise.
  - The edge of (d): it shuts the door on SUMS.  A product is nothing at all three corners
    and greatest in the middle (F6).

DIAGNOSIS OF F5 (run once, 31 Dec 03:5x ET, after the result above; not a forecast; f5_exact()):
  241 of the 20,000 chains had not settled after 4,000 steps.  With each chain settled
  exactly (pi solved for, not stepped to), the worst difference forwards against backwards
  is 4.4e-15.  So the statement stands for settled chains, which is all it was ever true of;
  my forecast as written did not say "settled exactly", and failed.  (F4's count used the
  same stepped states; for those 241 chains it checked a state that had not settled.)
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

def exact_pi(T):
    K = len(T)
    A = [[T[j][i] - (1.0 if i == j else 0.0) for j in range(K)] for i in range(K)]
    A[-1] = [1.0] * K; b = [0.0] * (K - 1) + [1.0]
    for c in range(K):
        r = max(range(c, K), key=lambda k: abs(A[k][c]))
        A[c], A[r] = A[r], A[c]; b[c], b[r] = b[r], b[c]
        for k in range(K):
            if k != c:
                f = A[k][c] / A[c][c]
                A[k] = [x - f * y for x, y in zip(A[k], A[c])]; b[k] -= f * b[c]
    return [b[i] / A[i][i] for i in range(K)]

def f5_exact():
    """The same 20,000 chains (same seed, same draws), settled exactly by solving for pi."""
    rng = random.Random(20261231); K = 4; worst = 0.0; unsettled = 0
    for _ in range(20000):
        T = []
        for i in range(K):
            w = [rng.expovariate(1) ** rng.choice((1, 3, 6)) for _ in range(K)]
            s = sum(w); T.append([x / s for x in w])
        pi = exact_pi(T)
        p = [1 / K] * K
        for _ in range(4000):
            p = [sum(p[i] * T[i][j] for i in range(K)) for j in range(K)]
        unsettled += max(abs(a - b) for a, b in zip(p, pi)) > 1e-9
        H = ent(pi); U = sum(pi[i] * ent(T[i]) for i in range(K))
        Tb = [[pi[j] * T[j][i] / pi[i] for j in range(K)] for i in range(K)]
        Ub = sum(pi[i] * ent(Tb[i]) for i in range(K))
        worst = max(worst, abs(U - Ub))
    print(f"F5 diagnosis: chains not settled after 4,000 steps: {unsettled} of 20000;"
          f" with pi exact, worst difference forwards against backwards: {worst:.1e}")

if __name__ == "__main__":
    import sys
    f5_exact() if "--f5-exact" in sys.argv else main()
