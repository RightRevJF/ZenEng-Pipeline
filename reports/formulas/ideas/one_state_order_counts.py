"""A check of deep reading's note under ledger A6 (31 Dec 05:12 ET): when does a learner have an
arrow in the SUM of what he pays?  Made-up runs of "kept" (1) and "broken" (0) only.

The note: a hearer who is still learning but weighs every hearing alike (KT) has no arrow in
the sum.  Let him move a share g toward what he hears each time; then the order matters
exactly when the weights are not all alike, which is whenever g does not fall just as one
over the hearings.  For one to whom the FIRST count most, a break early costs more than the
same break late, and leaves the usage less sure.  ("It touches every count we have made with
KT, so I would rather it were broken now than later.")

THE HEARER:  p_0 = 1/2;  after hearing x_t (1 or 0) he holds
        p_t = (1 - g_t) p_(t-1) + g_t x_t,      g_t = 1/(t + 1)^a.
  He pays -log2 p_(t-1) for a 1 and -log2(1 - p_(t-1)) for a 0.
  a = 1 is KT exactly: p_t = (kept + 1/2)/(t + 1).  a > 1: g falls faster, so the first count
  most.  a < 1: the last count most.

ALGEBRA, written before the run (the run checks it):
  What he holds is p_n = w_0/2 + sum w_t x_t with w_t = g_t (1 - g_(t+1)) ... (1 - g_n).
  Two neighbours x, y heard in the other order change it by (x - y)(w_t - w_(t+1)), and
  w_t = w_(t+1) exactly when 1/g_(t+1) = 1/g_t + 1, that is g_t = 1/(t + c).  So "exactly
  when the weights are not all alike" is right, and "one over the hearings" allows a constant.

FORECASTS (written 31 Dec 05:5x ET, before any run):
  F1  a = 1: eight keepings and one break cost 6.52 bits wherever the break stands (research
      vectors' figure), to 1e-9; two changes among eight returns cost 8.37 bits at every one
      of the 28 placings (C15's figure).
  F2  the chance of 1 1 0 equals the chance of 0 1 1 at a = 1 and at no other a tried.
  F3a for a = 1.25, 1.5, 2 and k = 4, 8, 16 keepings: the break FIRST costs more in all than
      the break LAST, and leaves him less sure (a lower p at the end).  For a = 0.5, 0.75: the
      break LAST costs more and leaves him less sure.
  F3b and the cost moves one way at every step as the break is moved later (always down for
      a > 1, always up for a < 1).
  F4  two changes among eight returns: at a = 1.5 the placing (7, 8) costs less than (1, 2);
      at a = 0.75 it costs more.
  F5  the algebra above: swapping two unlike neighbours changes what he holds by
      (w_t - w_(t+1)) to 1e-12, for every a and every place tried.

RESULT (one run, 31 Dec 05:37 ET, at 6198ae252; F1, F2, F3a, F4, F5 held; F3b FAILED as written
and is not re-formed):
  F1 held: 6.5182 wherever the break stands; 8.3706 at all 28 placings.
  F2 held: 0 at a = 1; -0.83, -0.30 at a = 0.5, 0.75; +0.18, +0.27, +0.32 at a = 1.25, 1.5, 2.
  F3a held in all 15 cases.  First count most (a > 1): the break first costs more and leaves
      him less sure (a = 1.5, k = 8: 8.27 against 6.16 bits; p ends 0.658 against 0.805).
      Last count most (a < 1): the break last costs more (a = 0.75, k = 8: 7.56 against 5.64;
      p ends 0.807 against 0.940).
  F3b FAILED as written: "one way at every step" came out so in 6 cases of 15 only.
      Looked at afterwards (a diagnosis, not a forecast): in all 15 the cost moves one way at
      every step BUT THE LAST, and the last step is a tie (3e-13 at most; I first wrote
      2e-15 here from memory of another figure, and that was wrong).  It is a tie by
      two lines: from any p and for any g, a keeping and then a break have chance
      p (1 - g)(1 - p), and so have a break and then a keeping.  THE LAST TWO HEARINGS CAN
      ALWAYS CHANGE PLACES AT NO COST, whatever his weights.  I had not seen it.
  F4 held: a = 0.75: 7.60 early, 8.94 late.  a = 1: 8.37 and 8.37.  a = 1.5: 9.48 early, 7.66 late.
  F5 held: 2e-16.
What it says:
  - Deep reading's note holds.  "Exactly when the weights are not all alike" is proved above,
    with one small widening: g = 1/(t + c) for any constant c keeps the weights alike.
  - The sign is a rule in this family: first count most, early breaks are the dear ones;
    last count most, late breaks are; all alike, neither.  C15's whole-song twins part by it
    (9.48 against 7.66 bits at a = 1.5).
  - One thing the note did not have: the last two hearings are always twins.  An arrow in the
    sum needs at least three hearings.
"""
import itertools, math

def run(xs, a):
    p = 0.5; cost = 0.0; costs = []
    for t, x in enumerate(xs, 1):
        c = -math.log2(p if x else 1 - p); cost += c; costs.append(c)
        g = 1 / (t + 1) ** a
        p = (1 - g) * p + g * x
    return cost, p, costs

def weights(n, a):
    g = [1 / (t + 1) ** a for t in range(1, n + 1)]
    return [g[t] * math.prod(1 - g[s] for s in range(t + 1, n)) for t in range(n)]

def main():
    k = 8
    tot = [run([1] * j + [0] + [1] * (k - j), 1)[0] for j in range(k + 1)]
    two = [run([0 if t in pl else 1 for t in range(8)], 1)[0] for pl in itertools.combinations(range(8), 2)]
    print(f"F1 a = 1: break anywhere {min(tot):.4f} to {max(tot):.4f}; two changes {min(two):.4f} to {max(two):.4f}")
    for a in (0.5, 0.75, 1, 1.25, 1.5, 2):
        d = sum(-c for c in run([1, 1, 0], a)[2]) - sum(-c for c in run([0, 1, 1], a)[2])
        print(f"F2 a = {a}: log2 P(110) - log2 P(011) = {d:+.4f}")
    for a in (0.5, 0.75, 1.25, 1.5, 2):
        for k in (4, 8, 16):
            r = [run([1] * j + [0] + [1] * (k - j), a) for j in range(k + 1)]
            c = [x[0] for x in r]
            steps = [c[j + 1] - c[j] for j in range(k)]
            mono = "down at every step" if all(s < 0 for s in steps) else ("up at every step" if all(s > 0 for s in steps) else "NOT one way")
            print(f"F3 a = {a}, k = {k}: first {c[0]:.2f} (ends p = {r[0][1]:.3f}); last {c[-1]:.2f} (ends p = {r[-1][1]:.3f}); {mono}")
    for a in (0.75, 1, 1.5):
        early = run([0, 0, 1, 1, 1, 1, 1, 1], a)[0]; late = run([1, 1, 1, 1, 1, 1, 0, 0], a)[0]
        print(f"F4 a = {a}: changes at (1, 2) {early:.2f}; at (7, 8) {late:.2f}")
    worst = 0.0
    for a in (0.5, 1, 1.5, 2):
        n = 9; w = weights(n, a)
        for t in range(n - 1):
            xs = [1] * n; xs[t] = 0
            ys = [1] * n; ys[t + 1] = 0
            worst = max(worst, abs((run(ys, a)[1] - run(xs, a)[1]) - (w[t] - w[t + 1])))
    print(f"F5 worst difference from the algebra: {worst:.1e}")

if __name__ == "__main__":
    main()
