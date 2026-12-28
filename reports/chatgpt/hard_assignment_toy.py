"""Minimal counterexample to hard source assignment in one_state_changes2.py.

No songs or external data. Reuses its transformation grammar and K=5.
Store A and B once; hear U, which has exactly equal transformed likelihood
from A and B; then ask for the predictive probability of A.

The current MAP update commits to whichever source is first in the store.
Exact Bayesian filtering retains both source-assignment branches and the
small new-unit branch.
"""
import math

K = 5
WAYS = (("same", 0.5), ("backwards", 0.125),
        ("turned_over", 0.125), ("both", 0.125))
P_ONE = 0.125

def steps(u):
    return tuple(b - a for a, b in zip(u, u[1:]))

def starts(st):
    pos = lo = hi = 0
    for d in st:
        pos += d
        lo, hi = min(lo, pos), max(hi, pos)
    return sum(1 for x in range(K) if 0 <= x + lo and x + hi < K)

def form(s, way):
    if way == "same":
        return s
    if way == "backwards":
        return s[::-1]
    t = tuple(2 * s[0] - x for x in s)
    return t if way == "turned_over" else t[::-1]

def given(u, s):
    if len(u) != len(s):
        return 0.0
    if len(s) < 2:
        return 1.0 if u == s else 0.0
    p = 0.0
    for way, pw in WAYS:
        f = form(s, way)
        if all(0 <= x < K for x in f) and u == f:
            p += 0.5 * pw
        n = starts(steps(f))
        if n and steps(u) == steps(f):
            p += 0.5 * pw / n
    if len(s) >= 3 and sum(a != b for a, b in zip(u, s)) == 1:
        p += P_ONE / (len(s) * (K - 1))
    return p

def p_new(u, n):
    return (1.0 / (n + 1)) * K ** -len(u) * 0.5 ** len(u)

def predict(u, store):
    n = sum(store.values())
    return p_new(u, n) + sum(c / (n + 1) * given(u, s)
                             for s, c in store.items())

def map_update(u, store):
    n = sum(store.values())
    new = p_new(u, n)
    best, best_p = None, 0.0
    total = new
    for s, c in store.items():
        ps = c / (n + 1) * given(u, s)
        total += ps
        if ps > best_p:
            best, best_p = s, ps
    out = dict(store)
    if best is not None and best_p > new:
        out[best] += 1
    else:
        out[u] = out.get(u, 0) + 1
    return total, out

def exact_update(u, store):
    n = sum(store.values())
    branches = []
    new = p_new(u, n)
    if new:
        out = dict(store)
        out[u] = out.get(u, 0) + 1
        branches.append((new, out, "new"))
    for s, c in store.items():
        mass = c / (n + 1) * given(u, s)
        if mass:
            out = dict(store)
            out[s] += 1
            branches.append((mass, out, "source " + str(s)))
    total = sum(m for m, _, _ in branches)
    return total, [(m / total, out, label) for m, out, label in branches]

def main():
    A, B, U = (0, 1, 2), (1, 2, 3), (2, 3, 4)
    V = A
    store_ab = {A: 1, B: 1}
    store_ba = {B: 1, A: 1}

    assert abs(given(U, A) - given(U, B)) < 1e-12
    p_u, map_ab = map_update(U, store_ab)
    _, map_ba = map_update(U, store_ba)
    p_map_ab = predict(V, map_ab)
    p_map_ba = predict(V, map_ba)

    p_u_exact, branches = exact_update(U, store_ab)
    p_exact = sum(w * predict(V, state) for w, state, _ in branches)

    print("P(U | A,B) = %.12f" % p_u)
    print("P(U | A) contribution = %.12f" % (given(U, A) / 3))
    print("P(U | B) contribution = %.12f" % (given(U, B) / 3))
    print("P(U | new) contribution = %.12f" % p_new(U, 2))
    print("posterior branches:")
    for w, state, label in branches:
        print("  %-20s weight %.9f; state %s" % (label, w, state))
    print("P(V=A | MAP, store order A then B) = %.9f" % p_map_ab)
    print("P(V=A | MAP, store order B then A) = %.9f" % p_map_ba)
    print("P(V=A | exact posterior mixture) = %.9f" % p_exact)
    assert abs(p_u_exact - p_u) < 1e-12
    assert abs(p_map_ab - 0.203375) < 1e-12
    assert abs(p_map_ba - 0.140875) < 1e-12
    assert abs(p_exact - 0.17205035828025478) < 1e-12

if __name__ == "__main__":
    main()
