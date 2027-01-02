"""Check of deep reading's HELD_turn_off_just_where_the_words_do. Forecast: FORECAST_every_place_they_part.md, pushed before this was run.
Made-up lines only. He holds `have`; at place j he has in mind its last k signs with the one he is on, and the last k-1 of what he has made of `want`."""
from itertools import product, combinations_with_replacement, combinations
N = 4; S = list(product((0, 1), repeat=N))
def lost(have, want, k):
    for s in range(len(have)):
        for j in range(N):
            a = max(0, j - k + 1)
            left = [l for l in range(len(have)) if have[l][a:j + 1] == have[s][a:j + 1] and want[l][a:j] == want[s][a:j]]
            if len({want[l][j] for l in left}) > 1: return True
    return False
D = lambda x, y: {i for i in range(N) if x[i] != y[i]}
first = lambda d: min(d) if d else N
for m in (2, 3):
    pool = S if m == 2 else S[::2] + S[1::4]
    n = e1 = e2 = e4 = theirs = both = 0
    for W in combinations_with_replacement(pool, m):
        for T in product(S if m == 2 else pool, repeat=m):
            n += 1; P = [(D(W[a], W[b]), D(T[a], T[b])) for a, b in combinations(range(m), 2)]
            tl, wl = lost(T, W, 1), lost(W, T, 1)
            e1 += (not tl and not wl) != all(w == t for w, t in P)
            e2 += (not tl) != all(w <= t for w, t in P); e2 += (not wl) != all(t <= w for w, t in P)
            th = all(first(w) == first(t) for w, t in P); theirs += th; both += th and all(w == t for w, t in P)
            for k in range(1, N + 1):
                safe = lambda h, q: all(any(i in h for i in range(max(0, j - k + 1), j + 1)) or any(i in q for i in range(max(0, j - k + 1), j)) for j in q)
                e4 += lost(T, W, k) == all(safe(t, w) for w, t in P); e4 += lost(W, T, k) == all(safe(w, t) for w, t in P)
    print(m, "lines:", n, "cases | V1 exceptions", e1, "| V2 exceptions", e2, "| V4 exceptions", e4, "| pass theirs", theirs, "of which pass every place", both, "fail", round(100 * (theirs - both) / theirs), "in 100")
print("by hand, two lines, sets of places that differ: pass theirs 86, equal 16, fail", round(100 * 70 / 86))
