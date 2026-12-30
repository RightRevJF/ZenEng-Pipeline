"""Test songs, 29 Dec, evening: the maintainer's ask (18:09, point 4): one candidate fact about people, and how many
of A40's 505 twins it parts. CANDIDATE: NEARNESS (A22's missing fact, named there by deep reading): notes near in
pitch hold together and are easier to sing, so a song is the dearer the larger its steps. It is a fact about people,
not a custom (A22's reasons: it is how a voice moves and how a stream of sound holds together).
THE 505, rebuilt from A40's words: a line is the six heights 0..5 in some order; "dear" is the number of pairs in
which the later note is the higher (concordant pairs, on one breath); A has dear 1 (5 lines), B has dear 7 (101
lines); the song is A A B A. A judge made from h, S and a gives all 505 the same mark.
CLAIMS, written before running: (1) the counts 5 and 101 come out; (2) nearness, read as the sum of the sizes of all
23 steps of the song (joins between lines included), parts the 505 into at least 20 classes; (3) it tells apart more
than 90 in 100 of the pairs of twins. Also printed: the largest step alone (a cruder nearness)."""
from itertools import permutations, combinations
from collections import Counter
def dear(p): return sum(1 for i, j in combinations(range(6), 2) if p[j] > p[i])
L = list(permutations(range(6)))
A = [p for p in L if dear(p) == 1]; B = [p for p in L if dear(p) == 7]
print(f"(1) A lines with dear 1: {len(A)}; B lines with dear 7: {len(B)}; songs A A B A: {len(A) * len(B)}")
songs = [a + a + b + a for a in A for b in B]
def total_step(s): return sum(abs(s[i + 1] - s[i]) for i in range(len(s) - 1))
def max_step(s): return max(abs(s[i + 1] - s[i]) for i in range(len(s) - 1))
for name, f in [("sum of step sizes", total_step), ("largest step", max_step)]:
    c = Counter(f(s) for s in songs); n = len(songs)
    same = sum(k * (k - 1) // 2 for k in c.values()); pairs = n * (n - 1) // 2
    print(f"{name}: {len(c)} classes; pairs of twins told apart: {pairs - same} of {pairs} = {100 * (pairs - same) / pairs:.1f} in 100; range {min(c)} to {max(c)}")
