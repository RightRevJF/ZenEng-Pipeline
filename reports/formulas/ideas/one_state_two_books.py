"""A check, in a build of my own, of learning progress's page 2, sections 3 and 3b (asked 31 Dec
10:06, 10:48 and 11:49 ET; the maintainer, 12:18).  Made-up runs of three kinds of line.

THE PAGE: a hearer with two books (book 0: nothing follows from anything; book 1: each line
calls the next), half his belief on each.  lesson(line) = how far it moves his trust in the
rule + how far it moves the numbers in the book.  Section 3: over a long song the lesson
grows not at all for the loop and the round, as (1/2)(K - 1) log2 n for noise, and as
(1/2)K(K - 1) log2 n between; so there is a middle, and it does not slide into the noise
corner.  Section 3b: lost for good = about (1/2)(K - 1)^2 log2 t*, t* the line at which he
comes to trust the rule.

BY HAND, before the run:
  - The rate (1/2) log2 n for each number is the known one, and the numbers are right:
    K - 1 for book 0, K(K - 1) for book 1.
  - 3b is right by its leading terms: before t* he hears with book 0; what book 1 would have
    taught him at line t is K(K - 1)/(2t) and book 0 teaches (K - 1)/(2t); the difference is
    (K - 1)^2/(2t), and summed to t* it is (1/2)(K - 1)^2 ln t*, in bits (1/2)(K - 1)^2 log2 t*.
  - The round: a number that sits at the very edge (a chance of one) teaches him a share
    that falls as 1/t^2 and not as 1/t, so the sum has an end.  "Not at all" is right.

MY BUILD: K = 3 kinds.  The song: each line is followed by the next of the round with chance
f, else by either of the other two alike (f = 1/3 is noise, f = 1 the round).  Both books
start from the even-handed belief (1/2 on every count).  The first line is given.
  lesson = D(trust after || trust before) + trust * D(book 1 after || before)
           + (1 - trust) * D(book 0 after || before),          in bits.

FORECASTS (written 31 Dec 13:2x ET, before any run; the page's own trial figures in brackets):
  F1  4,096 lines, noise: 13 to 21 bits [17].
  F2  4,096 lines, f = 0.6: 26 to 36 [31], and at least 8 above noise.
  F3  4,096 lines, the round: under 6 [about 3.5].
  F4  the best f of 0.4, 0.45, 0.5, 0.6, 0.7, 0.8, 0.9 is one of 0.5, 0.6, 0.7 at 4,096 lines
      AND at 65,536: it does not move toward noise.
  F5  from 4,096 to 65,536 lines the lesson grows by 10 to 14 bits at f = 0.6 (derived: 12)
      and by 3 to 5.5 for noise (derived: 4).
  F6  at 65,536 lines f = 0.4, hard by noise, has taught him 6 to 18 bits LESS than f = 0.6.

RESULT (31 Dec 13:03 ET, at 3b6e87f00; the first run, at 1d07ccdf0, stopped on an arithmetic
fault before printing anything, see bern(); all six forecasts held; three runs for each f):
     f      at 4,096   at 65,536   grew   comes to trust the rule at line
   noise      18.9       22.9       4.0    never
   0.40       22.7       34.7      12.0    2386, 872, 19
   0.45       31.5       43.5      12.0    347, 20, 219
   0.50       30.6       42.6      12.0    93, 9, 224
   0.60       31.6       43.5      12.0    14, 16, 9
   0.70       31.0       43.0      12.1    6, 16, 19
   0.80       29.6       41.6      11.9    9, 13, 8
   0.90       27.1       39.0      11.9    6, 8, 8
   round       3.5        3.5       0.0    6
  F1 held (18.9; the page 17).  F2 held (31.6; the page 31; 12.7 above noise).  F3 held (3.5,
  the page's figure).  F4 held (0.6 at both lengths).  F5 held to the tenth (12.0 and 4.0:
  the derived 12 and 4).  F6 held (8.9 bits less).
What it says:
  - Section 3 stands in another hand's build: the numbers of numbers are right, the rates are
    the derived ones exactly, the round has an end, and the best place does not move toward
    noise as the song grows sixteenfold.
  - Section 3b stands: between f = 0.4 and noise everything turns on WHEN he finds the rule,
    and that is a matter of luck there (line 19 in one run, line 2,386 in another).
  - One caution the page should carry: the top is a broad flat, 0.45 to 0.7 within a bit of
    each other on three runs.  "A middle" is shown; WHERE in the middle is not.
"""
import math, random

def digamma(x):
    r = 0.0
    while x < 6: r -= 1 / x; x += 1
    f = 1 / (x * x)
    return r + math.log(x) - 0.5 / x - f * (1 / 12 - f * (1 / 120 - f / 252))

LN2 = math.log(2)
def dkl_add(alpha_j, A):
    """D(Dirichlet with one more count at j || Dirichlet before), in bits."""
    return (math.log(A) - math.log(alpha_j) + digamma(alpha_j + 1) - digamma(A + 1)) / LN2

def lsig(z):
    """ln of 1/(1 + e^-z), without overflow."""
    return -math.log1p(math.exp(-z)) if z > -30 else z - math.log1p(math.exp(z))

def bern(l2, l1):
    """D(trust after || trust before) in bits, from the two log odds.  (The first run of this
    file stopped here before printing any figure: trust had reached exactly 0 in the
    machine's arithmetic and I divided by it.  Mended 31 Dec 13:0x ET; the forecasts above
    were not touched and nothing had been seen.)"""
    q2 = math.exp(lsig(l2))
    return (q2 * (lsig(l2) - lsig(l1)) + (1 - q2) * (lsig(-l2) - lsig(-l1))) / LN2

def run(f, n, rng, K=3):
    b0 = [0.5] * K; B0 = K / 2
    b1 = [[0.5] * K for _ in range(K)]; B1 = [K / 2] * K
    lq = 0.0                                  # log odds of book 1
    x = 0; tot = 0.0; tstar = None
    marks = {}
    for t in range(1, n):
        if f >= 1: y = (x + 1) % K
        else:
            u = rng.random()
            y = (x + 1) % K if u < f else ((x + 2) % K if u < f + (1 - f) / 2 else x)
        p0 = b0[y] / B0; p1 = b1[x][y] / B1[x]
        l1 = lq; lq += math.log(p1 / p0); q2 = math.exp(lsig(lq))
        tot += bern(lq, l1) + q2 * dkl_add(b1[x][y], B1[x]) + (1 - q2) * dkl_add(b0[y], B0)
        b0[y] += 1; B0 += 1; b1[x][y] += 1; B1[x] += 1
        if tstar is None and q2 > 0.95: tstar = t
        x = y
        if t + 1 in (4096, 65536): marks[t + 1] = tot
    return marks, tstar

def main():
    rng = random.Random(20261231)
    fs = [1 / 3, 0.4, 0.45, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0]
    res = {}
    for f in fs:
        runs = [run(f, 65536, rng) for _ in range(3)]
        a = sum(r[0][4096] for r in runs) / 3; b = sum(r[0][65536] for r in runs) / 3
        ts = [r[1] for r in runs]
        res[f] = (a, b)
        print(f"f = {f:.2f}: lesson at 4,096 lines {a:5.1f}; at 65,536 {b:5.1f}; grew {b - a:5.1f}; comes to trust the rule (19 to 1) at line {ts}")
    mid = [f for f in fs if 0.34 < f < 1]
    print("best f at 4,096:", max(mid, key=lambda f: res[f][0]), "; at 65,536:", max(mid, key=lambda f: res[f][1]))
    print(f"f = 0.4 against f = 0.6 at 65,536: {res[0.6][1] - res[0.4][1]:.1f} bits less")

if __name__ == "__main__":
    main()
