"""Test songs, 28 Dec, evening. CLAIM, written before running:
A21's fair rule (every count of lines equally likely, and within a count every form equally likely) gives
EXACTLY the same price to any two forms with the same counts. So for that listener every reordering of the
lines is a twin, and its price is blind to order: A A B B, A B A B and A B B A cost the same, and so do
A B C A, A B C B and A A B C. By A18 (iii) a name-blind listener with full room can hear where the new
lines come, so A21's rule lets go of more than L1 asks. This checks it on every form of 4 to 8 lines."""
from math import log2
from collections import Counter

def forms(n):
    out = []
    def rec(f, m):
        if len(f) == n: out.append(tuple(f)); return
        for k in range(m + 1): rec(f + [k], max(m, k + 1) if k == m else m)
    rec([0], 1); return out

for n in range(4, 9):
    F = forms(n)
    prof = lambda f: tuple(sorted(Counter(f).values()))
    byp = Counter(prof(f) for f in F)
    P = len(byp)
    price = {f: log2(P) + log2(byp[prof(f)]) for f in F}
    news = lambda f: tuple(i for i in range(n) if f[i] not in f[:i])
    same_counts_diff_news = sum(1 for f in F for g in F if f < g and prof(f) == prof(g) and news(f) != news(g) and abs(price[f] - price[g]) < 1e-12)
    print(f"{n} lines: {len(F)} forms, {P} counts; pairs with the same counts but news in different places, priced the same: {same_counts_diff_news}")
ex = {"ABCA": (0,1,2,0), "ABCB": (0,1,2,1), "AABC": (0,0,1,2), "AABB": (0,0,1,1), "ABAB": (0,1,0,1), "ABBA": (0,1,1,0)}
F4 = forms(4); byp = Counter(tuple(sorted(Counter(f).values())) for f in F4); P = len(byp)
for k, f in ex.items(): print(k, round(log2(P) + log2(byp[tuple(sorted(Counter(f).values()))]), 3))
