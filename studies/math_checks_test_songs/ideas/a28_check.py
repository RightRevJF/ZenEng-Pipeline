"""Test songs, 28 Dec, night: deep reading's ask (23:17) to check A28's four prices, with a rule of my own written
first. THE RULE, committed before this file is run (no figure of A28 is used in building it):

1. A21's rule, exactly as entered: a form of m lines has chance 1/p(m) * 1/(number of forms of m lines with its
   counts). It needs m, so it is applied to a stretch whose length is known.
2. The song: n lines, the forms of names let go. At each of the n - 1 gaps the habit may change, with one chance
   s for the whole song, s held even on [0, 1]. A placing of k changes then has chance 1 / (n * C(n-1, k)).
3. Given a placing, the stretches between changes have known lengths, and each stretch's own form has A21's
   chance for its length.
4. Inside stretch j > 1, the first time a line is met in that stretch, it is any one of the lines met in earlier
   stretches and not yet in this one, or a new line, all alike (deep reading's words: "he must say whether it is
   one of the old ones or new, all alike"). In stretch 1 every first meeting is new.
5. The song's chance is the sum over all placings. Price = -log2 of it. A check: over all forms of 3 to 6 lines
   the chances must sum to 1.
FORECAST, written first: I expect the four prices to come out near A28's (9.42, 10.68, 11.81, 13.10) in ORDER
(A A A A B C D E cheapest, A B A C A D A E dearest), since the order is what the change listener hears. I do
not know whether my reading of step 4 is deep reading's, so I forecast the order and not the decimals.
Also printed: A21's own price of each form, at n = 8, for the table's "A21's kind ... 11.80"."""
from math import comb, log2
from itertools import combinations
from functools import lru_cache
from collections import Counter

def forms(n):
    out = []
    def rec(f, m):
        if len(f) == n: out.append(tuple(f)); return
        for k in range(m + 1): rec(f + [k], m + 1 if k == m else m)
    rec([0], 1); return out

@lru_cache(None)
def profile_table(m):
    F = forms(m); c = Counter(tuple(sorted(Counter(f).values())) for f in F)
    return c, len(c)

def a21(f):
    m = len(f); c, P = profile_table(m)
    return 1.0 / (P * c[tuple(sorted(Counter(f).values()))])

def canon(seg):
    d = {}; return tuple(d.setdefault(x, len(d)) for x in seg)

def song_chance(f):
    n = len(f); total = 0.0
    for k in range(n):
        for cuts in combinations(range(1, n), k):
            pl = 1.0 / (n * comb(n - 1, k))
            bounds = (0,) + cuts + (n,)
            p = pl; earlier = set()
            for j in range(len(bounds) - 1):
                seg = f[bounds[j]:bounds[j + 1]]
                p *= a21(canon(seg))
                if j > 0:
                    used = set()
                    for x in seg:
                        if x not in used:
                            options = len(earlier - used) + 1
                            p *= 1.0 / options
                            used.add(x)
                earlier |= set(seg)
            total += p
    return total

for n in range(3, 7):
    print(f"sum over all {len(forms(n))} forms of {n} lines: {sum(song_chance(f) for f in forms(n)):.12f}")
names = ["AAAABCDE", "ABCDEEEE", "ABCDEAAA", "ABACADAE", "AAAABBBB", "AABBCCDD", "ABCDABCD", "ABABABAB"]
for s in names:
    f = canon(s)
    print(f"{s}: may change {-log2(song_chance(f)):.2f}   A21 at n = 8: {-log2(a21(f)):.2f}")
