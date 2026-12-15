"""The yardstick's arithmetic (test songs, 15 Dec 2026): exact binomial, no data, no song.

A judge (another AI, given a printed score and a MIDI file of two versions) is read three ways:
  calibration: pairs with one planted fault the bench already holds to be a fault (B2-passed floors);
  invention:   identical pairs (any preference is invented);
  the question: pairs of two SOUND versions differing in one thing a derivation calls better.
Each pair is shown twice in fresh chats, order swapped (A/B), so position bias cancels and the
judge's own flip rate f is read.

1. Calibration with the reason counted. A pass needs the right side AND the bars that differ.
   If the changed bars are a share b of the song's bars, a judge naming a side and a region at
   random passes with chance about c = b/2 (the side, times landing on the changed region).
   k passes of k pairs then has chance c**k under guessing.
2. Side only (no reason): chance 1/2; the lower 95% bound on accuracy after k of k is 0.05**(1/k).
3. The question. If a law is right with probability q about which sound side is better, and the
   judge's true preference agrees with the truth with accuracy a and flips between chats with f,
   the observed agreement is 0.5 + (q - 0.5) * (2a - 1) * (1 - 2f). n is the least number of
   independent pairs (one per song per law) for a one-sided exact test at .05 with power .8.
"""
from math import comb

def ge(n, k, p): return sum(comb(n, i) * p**i * (1 - p)**(n - i) for i in range(k, n + 1))
def pass_k(n, a=0.05): return next(k for k in range(n + 2) if k > n or ge(n, k, 0.5) <= a)
def need(p, power=0.8, a=0.05, nmax=2000):
    for n in range(1, nmax):
        k = pass_k(n, a)
        if k <= n and ge(n, k, p) >= power: return n
    return None

if __name__ == "__main__":
    print("1. calibration with the reason counted: chance of k of k by guessing, c = b/2")
    for b in (1.0, 0.5, 0.25, 0.125):
        print(f"   changed share of bars b={b:5.3f} (c={b/2:.4f}): " + "  ".join(f"k={k}: {(b/2)**k:.4f}" for k in (1, 2, 3, 4, 5)))
    print("2. side only: lower 95% bound on the judge's accuracy after k of k right")
    print("   " + "  ".join(f"k={k}: {0.05**(1/k):.3f}" for k in (3, 5, 8, 10, 14, 20, 30)))
    print("3. the question: observed agreement and pairs needed (one-sided .05, power .8)")
    print("   q (law right)  a (judge right)  f (judge flips)  observed  n pairs  chats (x2 swapped)")
    for q in (0.7, 0.8, 0.9):
        for a_ in (0.8, 0.9, 1.0):
            for f in (0.0, 0.1, 0.2):
                p = 0.5 + (q - 0.5) * (2 * a_ - 1) * (1 - 2 * f)
                n = need(p)
                print(f"   {q:4.2f}           {a_:4.2f}             {f:4.2f}             {p:.3f}     {str(n):>5s}    {str(2*n) if n else '-':>5s}")
    print("4. P1 today: 11 places, pass at 9: chance a law right with q=0.8 passes, judge = the writer (a=1, f=0):",
          f"{ge(11, 9, 0.8):.3f}")
