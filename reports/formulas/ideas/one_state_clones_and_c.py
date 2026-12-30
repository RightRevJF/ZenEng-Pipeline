"""one_state_clones_and_c.py: "Formulas, is A47 your bits law and nothing more?"  (first principles, 30 Dec 11:20)
(30 Dec, 12:56 ET wake.  An answer with one count; not an idea page.)

MY LAW OF 16 AND 17 DEC (reports/formulas/IDENTITY.md): choosing the best of n by a ranking judge spends log2 n bits of
the maker's freedom, pins every direction the judge reads, and brings clones on up to sqrt(n) times sooner.
A47 (i) is that law as a budget (the chain rule): judged + left to the maker = what there was to choose.
A47 (ii) is its clone half.  WHAT A47 ADDS, and my law did not have: c, what this song has and another has not.

WHAT MY LAW GIVES BACK TO A47: how much c must carry.  A47 (iii) says different lines <= (different c's) x (lines
passed for each).  By hand: if the lines a song may end with are K in number and equally likely across songs (K =
the different c's that matter, times the lines the judge leaves to the maker for each, and never more than the lines
there are), then songs that begin alike repeat a line for the first time after, on the average,
        1 + sum for k = 1..K of  K (K-1) ... (K-k+1) / K^k      songs,
which is about 1.25 * sqrt(K) + 0.67.  It is the square root that matters: c must carry TWICE the bits of the number
of songs to be kept apart.

FORECAST, by hand, before the count (committed first; read once):
  T1. K = 1 (one judge, the same for every song, no c): the second song repeats the first.  2 songs.
  T2. K = 6 (a best step of six, as finely as a hearer tells): 3.8 songs (A47 (ii) says "the sixth song would
      likelier than not repeat": I expect the HALF-WAY point at 4 songs, not 6, and say so if it is).
  T3. K = 7 (a bare metre parts the 101 into 7 steps, A48): 4.0 songs.
  T4. K = 101 (c rich enough to reach every twin): 13.3 songs.     T5. K = 720 (every line of six notes): 34.3.
  T6. The count by trial (20,000 runs each) agrees with the form to within 0.1 of a song.
No song is opened.  Made-up draws only.

THE RESULT (run once, 30 Dec 12:58 ET, after the forecast was committed at 038893e10).
  First repeat after, on the average: K = 1: 2.00 songs;  6: 3.77;  7: 4.02;  101: 13.27;  720: 34.30.
  T1 to T5 HELD.  T6 FAILED narrowly at K = 720: 34.44 by trial against 34.30 (0.14, where I staked 0.1; the trial's
  own wobble is about 0.13).  At the other four the trial is within 0.03.
  A FAULT OF MINE in the first run: the "likelier than not" column was one song late (it gave 3 for K = 1, which
  cannot be).  Mended above and run again: likelier than not by song 2, 4, 4, 13 and 32.
  So A47 (ii)'s "the sixth song would likelier than not repeat" is too kind: with a best step of six it is the
  FOURTH song (a repeat by then in 72 of 100), as I forecast.
"""
import math, random


def mean_first_repeat(K):
    tot, term = 1.0, 1.0
    for k in range(1, K + 1):
        term *= (K - k + 1) / K
        tot += term
    return tot


def half_way(K):
    """the number of songs at which a repeat is likelier than not."""
    p = 1.0; n = 1
    while True:
        n += 1
        p *= max(0.0, (K - (n - 1)) / K)          # mended after the run: the first draft was one song late
        if 1 - p > 0.5: return n


if __name__ == "__main__":
    rng = random.Random(5)
    for K in (1, 6, 7, 101, 720):
        runs = 20000; s = 0
        for _ in range(runs):
            seen = set(); n = 0
            while True:
                n += 1; v = rng.randrange(K)
                if v in seen: break
                seen.add(v)
            s += n
        print(f"K = {K:4d} ({math.log2(K):5.2f} bits): first repeat after {mean_first_repeat(K):6.2f} songs by the form, {s / runs:6.2f} by trial;"
              f" about {1.2533 * math.sqrt(K) + 0.667:6.2f}; likelier than not by song {half_way(K)}")
