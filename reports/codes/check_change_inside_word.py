"""The tune's change inside the word's change. Forecast: FORECAST_the_change_inside_the_word.md, pushed before this was run. Made-up lines only."""
import random
from itertools import combinations
R = random.Random(20270104)
def subsets(K): return [frozenset(c) for d in range(K + 1) for c in combinations(range(1, K + 1), d)]
def places(S, K): return len(S)
def joins(S, K): return len(S | {p + 1 for p in S if p < K})
def start(S, K): return K - min(S) + 1 if S else 0
def groups(gs): return lambda S, K: sum(len(g) for g in gs if g & S)
def made_up(K):
    """any reckoning that never falls: the greatest of some random weights over sets it contains"""
    G = [(frozenset(R.sample(range(1, K + 1), R.randint(1, 3))), R.random()) for _ in range(6)]
    return lambda S, K: sum(w for g, w in G if g <= S) + max([w for g, w in G if g & S] + [0])
K = 6; A = subsets(K); four = dict(places=places, joins=joins, start=start, groups=groups([frozenset({1, 2, 3}), frozenset({4}), frozenset({5, 6})]))
ways = list(four.values()) + [made_up(K) for _ in range(2000)]
bad = sum(abs(f(W | T, K) - f(W, K)) > 1e-12 for f in ways for W in A for T in A if T <= W)
print("K1: T inside W and yet charged:", bad, "of", len(ways) * sum(T <= W for W in A for T in A))
print("K2: T not inside W and not charged by places:", sum(places(W | T, K) == places(W, K) for W in A for T in A if not T <= W))
K = 8; four["groups"] = groups([frozenset({1, 2, 3}), frozenset({4}), frozenset({5, 6, 7, 8})]); n = 0; charged = dict.fromkeys(four, 0); every = 0
for w in range(1, K + 1):
    for t in range(1, K + 1):
        if t == w: continue
        n += 1; c = {k: f(frozenset({w, t}), K) > f(frozenset({w}), K) for k, f in four.items()}
        for k in c: charged[k] += c[k]
        every += all(c.values())
print("K3: one word, one note elsewhere,", n, "cases; charged by:", {k: round(100 * v / n) for k, v in charged.items()}, "by all four:", round(100 * every / n), "in 100")
print("K4: note on the word no better than the tune left alone:", sum(a + b - a * b <= a for a, b in ((R.uniform(.001, .999), R.uniform(.001, .999)) for _ in range(100000))), "of 100,000")
print("reversal: the same two returns, x changed at note 4 and y at note 7. Lost by places, word on 4:", places(frozenset({4}) | {4}, 8), places(frozenset({4}) | {7}, 8), " word on 7:", places(frozenset({7}) | {4}, 8), places(frozenset({7}) | {7}, 8))
