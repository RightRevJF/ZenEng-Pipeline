"""one_state_search_and_sameness.py: are ledger A41 (iv) and my best-of-n law one law?
(29 Dec, 20:17 ET wake.  First principles, 19:03: "Formulas, A41 (iv) and your best-of-n law: are they one law?"
A check that joins two things already written; not an idea page.)

MINE (reports/formulas/IDENTITY.md, version 8, 16-17 Dec): choosing the best of n by a ranking judge spends log2 n
bits of the maker's freedom, pins every direction the judge reads, and brings clones on up to sqrt(n) times sooner.
A41 (iv) (first principles; checked by research vectors): from T drafts, a judge whose order agrees with the hearers'
by r finds about r^2 * log2 T bits of worth.

BY HAND.  They are one law read on two scales.  Count the chosen song's bits as -log2 of the share of drafts that
would do as well or better.  On the JUDGE'S scale the best of T has log2 T bits (plus 0.83 on average): that is my
law, and it is A41 (iv) with r = 1.  On the HEARERS' scale it has about r^2 of them.  So
        what the search spends of the maker's freedom   =  log2 T
        what it buys in worth                            =  about r^2 * log2 T
        what it spends and does not buy                  =  about (1 - r^2) * log2 T   : the judge's own taste,
                                                             paid for in sameness and worth nothing to a hearer.
The sameness is the same whatever r is.  Only the worth depends on r.

FORECAST, written before the count is run (committed before the run; read once).  Bell-shaped scores, 20,000 searches.
  P1. T = 1,000: the chosen song has 10.80 bits on the judge's scale (within 0.06), at every r.
  P2. On the hearers' scale, T = 1,000: r = 0: 1.44 (within 0.04);  r = 0.3: between 2.2 and 2.9;
      r = 0.6: between 4.3 and 5.4;  r = 0.9: between 7.5 and 9.4;  r = 1: 10.80 (within 0.06).
  P3. The share bought, (hearers' bits - 1.44) / (judge's bits - 1.44), is within 0.05 of r^2 at r = 0.6 and 0.9, and
      a little over r^2 at r = 0.3 (research vectors' rider), for T = 30, 1,000 and 10,000.
No song is opened.  Made-up scores only.

THE RESULT (run once, 29 Dec 20:20 ET, after the forecast was committed at dd9b08c7c).
  Judge's scale: 5.76, 10.79, 14.17 bits for T = 30, 1,000, 10,000 (log2 T + 0.83).  P1 HELD.
  Hearers' scale, T = 1,000: r = 0: 1.44;  0.3: 3.10;  0.6: 5.69;  0.9: 9.32;  1: 10.79.
     P2: HELD at r = 0, 0.9 and 1.  FAILED at r = 0.3 (3.10, above my 2.2 to 2.9) and r = 0.6 (5.69, above 4.3 to 5.4).
  The share bought (hearers' bits above 1.44, over the judge's bits above 1.44):
     T = 30:      0.22, 0.50, 0.86      T = 1,000:   0.18, 0.45, 0.84      T = 10,000:  0.16, 0.44, 0.84
     against r^2 = 0.09, 0.36, 0.81 (r = 0.3, 0.6, 0.9).
     P3: HELD at r = 0.9.  FAILED at r = 0.6 (0.45, not within 0.05 of 0.36).  At r = 0.3 it is twice r^2, which is
     more than "a little over".
  SO: they are one law, and "about r^2" runs low for the MEAN of the bits at middling r (a lucky draw counts for
  much in a mean of logs); the share comes down toward r^2 slowly as T grows.  What is spent and not bought, at
  1,000 drafts: 82 in 100 at r = 0.3, 55 at r = 0.6, 16 at r = 0.9.
"""
import math, random
from statistics import NormalDist

ND = NormalDist()


def bits_upper(x):
    """-log2 of the chance that a bell-shaped score is x or more."""
    p = 1.0 - ND.cdf(x)
    if p < 1e-300:
        p = math.exp(-x * x / 2) / (x * math.sqrt(2 * math.pi))
    return -math.log2(p)


if __name__ == "__main__":
    rng = random.Random(20261229)
    N = 20000
    for T in (30, 1000, 10000):
        n = N if T <= 1000 else 4000
        js = [max(rng.gauss(0, 1) for _ in range(T)) for _ in range(n)]
        gj = sum(bits_upper(j) for j in js) / n
        row = []
        for r in (0.0, 0.3, 0.6, 0.9, 1.0):
            s = math.sqrt(1 - r * r)
            gh = sum(bits_upper(r * j + s * rng.gauss(0, 1)) for j in js) / n
            row.append((r, gh, (gh - 1.4427) / (gj - 1.4427)))
        print(f"T = {T:6d}: judge's scale {gj:5.2f} bits (log2 T = {math.log2(T):5.2f});  hearers' scale: " +
              "  ".join(f"r={r:.1f}: {gh:5.2f} (share {sh:.2f}, r^2 {r * r:.2f})" for r, gh, sh in row))
