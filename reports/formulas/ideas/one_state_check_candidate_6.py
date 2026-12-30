"""one_state_check_candidate_6.py: the independent check of first principles' CANDIDATE 6, sections 1 to 3 and 10 (c).
(30 Dec, 05:32 ET wake.  Ordered by the maintainer, 05:13: "Formulas, since research vectors is silent: the
independent check of those sections is yours."  Built from the page's words alone (branch first-principles, 0adcc08);
the page has no script on its branch and does not state the settings behind its worked figures, so I solve for them.)

WHAT IS CHECKED, and what I expect BEFORE the run (by hand; written and committed first):
 S1. Section 1's identity is Bayes's rule: nothing to count.
 S2. 2 (a): "one price for all, 9.56 bits" for the 101 twins.  By hand that is theta*7 + log2 Z at theta = 0.3 (I get
     9.56 there and 9.84 at 0.5), so the page's singer has theta = 0.3.  "Six prices, 8.72 to 10.52": a span of 1.80
     over five steps of the last note, so lambda = 0.36 a step IF the sign is the last note's height.  EXPECT: with
     theta = 0.3, lambda = 0.36 the six prices run 8.72 to 10.52.
 S3. 2 (b): the average of says over lines drawn by habit is minus the divergence of P(x) from P(x | s).  EXPECT 0.14
     bits with the same two settings.  (If so, three of the page's figures come from one setting I was not told.)
 S4. 2 (e): with the hearer's sign turned round, meant 0.10 and heard -0.39.  EXPECT both, same settings.  And the
     identity heard = meant - divergence holds ONLY IF maker and hearer share the habit P(x); with habits that
     differ there is one more term.  I expect the page's sentence to need that condition said.
 S5. Section 3: a square of four feelings maps onto itself 8 ways by likeness alone; 2 ways if one axis is fixed.
     Mixed signs: 3 bits for grief against 1 for glad gives glad 0.20; half a bit against 3 gives 0.85.
 S6. 10 (c): Z = [1][2]...[n-1] (1 + z + ... + z^(n-1)), z = 2^(lambda - theta), exact on all 720 orders (it rests
     on the identity that the last note's share of the effort is its height).  The 101 twins fall by last note into
     15, 20, 22, 20, 15, 9 (the counts of orders of five notes with 7, 6, 5, 4, 3, 2 dear pairs).  Of log2 101 =
     6.66 bits, the split shows 2.5 and leaves 4.1.
 S7. The mend: (S - says)*a^j "is exact on the average".  On 2 4 3 1 0 5 with 0.3 missed the page has 2.61 (mended)
     and 2.02 (old).  EXPECT 0.3 * 8.72 = 2.62 and 0.3 * 9.56 - 0.84 = 2.03.
     MY OWN FORECAST, the one thing here that is not the page's: that figure is each missed place's SHARE of the
     bits.  It is not what A37 calls B, "what he lacks": the log of the lines it might as well have been, given what
     he caught.  On a line of six DIFFERENT notes the caught notes tell much of the missed ones (one note missed is
     no loss at all).  I expect what he lacks, so counted, to be UNDER 1 BIT where the share is 2.61.
No song is opened.  Made-up lines only.

THE RESULT (run once, 30 Dec 05:35 ET, after this file was committed at 7e973d490).
  S1 holds (Bayes).   S5 HELD: 8 ways, 2 with an axis held; 0.20 and 0.85.
  S6 HELD: Z exact to 5.5e-16 on four settings; twins by last note 15, 20, 22, 20, 15, 9; of 6.66 bits the split
     shows 2.53 and leaves 4.13.
  S2: "9.56 for all" HELD at theta = 0.3.  My guess at the sign FAILED in level: with lambda = 0.36 bits a step the
     six prices are 8.57 to 10.37, not 8.72 to 10.52 (the span is right, the place is not).
  S3: -0.127 where the page has -0.14.   S4: meant 0.130, heard -0.369 where the page has 0.10 and -0.39.  Near, not
     rebuilt.  With the sign turned round, heard = meant - divergence exactly (-0.369).
     WITH ANOTHER HABIT IN THE HEARER (theta 0.6, the same sign): heard 0.332 where 0.130 was meant.  He takes in
     MORE than was put there, and "meant less the divergence" would give -0.081.  The one more term is 0.413.
  S7: share still to get, mended 2.57 and old 1.88 with my sign.  What he LACKS, counted as A37 counts it: 0.97 bits.
     MY FORECAST HELD (under 1 bit where the share is 2.6).
  A SECOND PASS, after the run, said plainly to be after it: with a sign that is even in CHANCE and not in bits,
  P(s | x) = 0.2 + 0.1 * (the last note's height), the page's 2 (a) comes out: six prices 8.72 to 10.53, and the mend
  on 2 4 3 1 0 5 gives 2.62 and 2.03 (the page: 2.61, 2.02).  So that, or something very near it, is the page's
  sign in section 2, and it is not the sign of section 10 (c).  With it: average says -0.131, meant 0.126, heard
  -0.326, and what he lacks 1.00 bit.
"""
import itertools, math

N = 6
ORD = list(itertools.permutations(range(N)))


def dear(x):
    return sum(1 for s in range(len(x)) for t in range(s + 1, len(x)) if x[s] < x[t])


def book(theta, lam):
    w = {x: 2.0 ** (-(theta * dear(x) - lam * x[-1])) for x in ORD}
    Z = sum(w.values())
    return {x: v / Z for x, v in w.items()}, Z


def kl(P, Q):
    return sum(P[x] * math.log2(P[x] / Q[x]) for x in P)


if __name__ == "__main__":
    theta, lam = 0.3, 0.36
    P0, Z0 = book(theta, 0.0); Ps, Zs = book(theta, lam); Pr, _ = book(theta, -lam)
    B = [x for x in ORD if dear(x) == 7]
    print(f"S2 one price before: {-math.log2(P0[B[0]]):.2f} (all the same: {len({round(P0[x], 12) for x in B}) == 1});"
          f" told: {sorted({round(-math.log2(Ps[x]), 2) for x in B})}")
    print(f"S3 average of says over lines by habit: {sum(P0[x] * math.log2(Ps[x] / P0[x]) for x in ORD):.3f} bits (minus the divergence {kl(P0, Ps):.3f})")
    meant = kl(Ps, P0); heard = sum(Ps[x] * math.log2(Pr[x] / P0[x]) for x in ORD)
    print(f"S4 meant {meant:.3f}; heard with the sign turned round {heard:.3f}; meant - divergence {meant - kl(Ps, Pr):.3f}")
    Ph0, _ = book(0.6, 0.0); Phs, _ = book(0.6, lam)          # a hearer with another habit, same sign
    heard2 = sum(Ps[x] * math.log2(Phs[x] / Ph0[x]) for x in ORD)
    print(f"   hearer with another habit (theta 0.6): heard {heard2:.3f}; meant - divergence {meant - kl(Ps, Phs):.3f}; the one more term {sum(Ps[x] * math.log2(P0[x] / Ph0[x]) for x in ORD):.3f}")
    corners = [(0, 0), (0, 1), (1, 1), (1, 0)]
    near = lambda a, b: sum(abs(p - q) for p, q in zip(a, b))
    maps = [m for m in itertools.permutations(range(4)) if all(near(corners[i], corners[j]) == near(corners[m[i]], corners[m[j]]) for i in range(4) for j in range(4))]
    fixed = [m for m in maps if all(corners[m[i]][1] == corners[i][1] for i in range(4))]
    print(f"S5 the square onto itself: {len(maps)} ways; with one axis held: {len(fixed)};  mixed signs: {1 / (1 + 2 ** 2):.2f}, {1 / (1 + 2 ** -2.5):.2f}")
    worst = 0.0
    for th, la in ((0.3, 0.36), (1.0, 0.5), (0.5, 0.5), (0.7, 1.4)):
        q, z = 2.0 ** (-th), 2.0 ** (la - th)
        zf = sum(z ** i for i in range(N))
        for k in range(1, N): zf *= sum(q ** i for i in range(k))
        worst = max(worst, abs(book(th, la)[1] - zf) / zf)
    cls = [sum(1 for x in B if x[-1] == p) for p in range(N)]
    Hc = -sum(c / len(B) * math.log2(c / len(B)) for c in cls)
    print(f"S6 Z's closed form, greatest miss {worst:.1e}; twins by last note {cls}; of {math.log2(len(B)):.2f} bits the split shows {Hc:.2f} and leaves {math.log2(len(B)) - Hc:.2f}")
    x = (2, 4, 3, 1, 0, 5); a = 0.3
    bs, b0 = -math.log2(Ps[x]), -math.log2(P0[x])
    print(f"S7 line {x}: dear {dear(x)}; share still to get: mended {a * bs:.2f}, old {a * b0 - (b0 - bs):.2f}")
    lack = 0.0
    for M in itertools.product((0, 1), repeat=N):
        pm = math.prod(a if m else 1 - a for m in M)
        fit = sum(Ps[y] for y in ORD if all(y[t] == x[t] for t in range(N) if not M[t]))
        lack += pm * (-math.log2(Ps[x] / fit))
    print(f"   what he lacks (the log of the lines it might as well have been, given what he caught), on the average: {lack:.2f} bits")
    # the same for a line whose places are free of one another (six places, each one of six notes, by chance alone)
    print(f"   for six places free of one another the two would be one: {a * 6 * math.log2(6):.2f} = {a * 6 * math.log2(6):.2f}")
