"""Does a changed return still count as a hearing of the same line? Forecast: FORECAST_a_changed_return.md, pushed before this was run.
Made-up rooms only; no song opened. The way of joining is learning progress's (each waits for his own share), built again here."""
import random
from itertools import combinations
K = 8
def joins_lost(T): return len({p for p in T} | {p + 1 for p in T if p + 1 <= K})       # join p runs into place p; join 1 comes from the start of the line
def start_lost(T): return K - (min(T) - 1)
print("H1/H2: d, least lost by joins (how many ways), by 'from the start' (how many ways); the last d:")
for d in (1, 2, 3):
    W = list(combinations(range(1, K + 1), d)); J = {T: joins_lost(T) for T in W}; S = {T: start_lost(T) for T in W}; end = tuple(range(K - d + 1, K + 1))
    mj, ms = min(J.values()), min(S.values())
    print(" ", d, mj, sum(v == mj for v in J.values()), ms, sum(v == ms for v in S.values()), "| last", J[end], S[end], "| elsewhere, joins", sorted(set(v for T, v in J.items() if T != end)), "start", sorted(set(v for T, v in S.items() if T != end)))
R = random.Random(20270103); N, sigma, a = 40, .1, .7
def room(g, T=6000):
    tot = 0
    for _ in range(T):
        th = sorted((0 if R.random() < sigma else R.random()) for _ in range(N) if R.random() < g); n = 0          # those who know it, by how much they must hear
        for t in th:
            if t <= n / N + 1e-12: n += 1
            else: break
        tot += n
    return tot / T / N
X = {n: room(1 - a ** n) for n in range(0, 9)}
print("share singing a line sung n times before, 0..8:", [round(100 * X[n]) for n in range(9)])
mean = lambda parts: round(100 * sum(w * x for w, x in parts), 1)
five3 = (5 * X[5] + 3 * X[3]) / 8
print("H3: exact", round(100 * X[8], 1), "two endings", mean([(6 / 8, X[8]), (2 / 8, five3)]), "two lines", round(100 * five3, 1))
print("    the same two notes changed at places 3 and 4, from the start:", mean([(2 / 8, X[8]), (6 / 8, five3)]), " at places 1 and 2:", round(100 * five3, 1))
def doubt(part, know_which, size, T=20000):
    """A room that knows both lines; some do not know which is due and guess. The lines are one until place 'part' and differ from there on.
    Each sings by what he believes; after each place all go over to what most of them sang (a tie: by lot). Wrong notes a singer a line."""
    wrong = 0
    for _ in range(T):
        right = [R.random() < know_which or R.random() < .5 for _ in range(size)]
        for p in range(1, K + 1):
            if p < part: continue                                 # the same note in both lines: nobody can go wrong, and nothing is learned
            r = sum(right); wrong += size - r
            win = r > size / 2 or (2 * r == size and R.random() < .5); right = [win] * size
    return round(wrong / T / size, 3)
for size in (40, 10):
    for k in (.3, .1):
        print("H4: room", size, "share who know which", k, "| wrong notes a singer a line: two endings", doubt(7, k, size), " two lines", doubt(1, k, size), " at the place of parting alone", round((1 - k) / 2, 3))
