"""Judging research, 2 Jan 2027, 02:17 pass: first principles' CANDIDATE_20_the_words_give_leave.md (as narrowed at 23:21 and
00:22, the law of three words: ask, deny, say nothing) read as a hostile reader. Made-up places and plans only; no song opened.

  told falsely  F(S) = S & D        left unsaid  U(S) = A - S        cost = c |F| + u |U|   (c, u >= 0)
  turned about: A and D change places; N (the words say nothing) stays.

FORECASTS, committed and pushed before the first run:
  C1  the reversal test, all labelings of five places (3^5) and all pairs of tunes (S any subset):
      (a) when c = u, every strict verdict turns over for EVERY pair of tunes;
      (b) when c != u, some strict verdicts do not turn over, and every such pair differs in how often it does the thing where
          the words speak (|S & (A|D)|); among pairs that do it equally often, none fails (the page's condition, exactly).
  C2  by told falsely alone (u = 0), the tune that does the thing nowhere is never told falsely, so it is among the best for
      every labeling; "everywhere" is among the best just when D is empty. So "neither the repeat nor noise wins" needs u > 0,
      in each row separately.
  C3  with c > 0 and u > 0 the best tunes are exactly those with A <= S <= A | N: 2^|N| of them. Section 2 point 4's "S = R and
      no other" holds under the law of three words only where the words speak at every place.
  C4  families (point 5): random lists of asked and denied pairs on 6 and 7 lines, every plan (set partition): a plan keeping
      every asked pair together and every denied pair apart exists just when no denied pair lies inside a family; and the
      numbers of tunes such plans use are exactly every whole number from the chromatic number of the families' denied graph
      up to the number of families.
Usage: python3 checks_candidate_20.py
"""
import itertools, random

P = 5
subsets = [frozenset(s) for k in range(P + 1) for s in itertools.combinations(range(P), k)]


def cost(S, A, D, c, u): return c * len(S & D) + u * len(A - S)


print("=== C1 the reversal test")
for c, u in ((1, 1), (1, 0.5), (1, 0), (0.3, 1)):
    fail = fail_eq = pairs = 0; fail_ex = None
    for lab in itertools.product("ADN", repeat=P):
        A = frozenset(i for i, x in enumerate(lab) if x == "A"); D = frozenset(i for i, x in enumerate(lab) if x == "D")
        for S1, S2 in itertools.combinations(subsets, 2):
            d = cost(S1, A, D, c, u) - cost(S2, A, D, c, u); d2 = cost(S1, D, A, c, u) - cost(S2, D, A, c, u)
            if abs(d) < 1e-12: continue
            pairs += 1
            if not d * d2 < 0:
                fail += 1; eq = len(S1 & (A | D)) == len(S2 & (A | D)); fail_eq += eq
                if fail_ex is None: fail_ex = ("".join(lab), sorted(S1), sorted(S2), round(d, 2), round(d2, 2))
    print(f"c={c} u={u}: strict verdicts {pairs}; not turned over {fail}; of those, doing it equally often where the words speak {fail_eq}; e.g. {fail_ex}")

print("\n=== C2 told falsely alone (u = 0)")
null_best = every_best = every_best_iff = 0; L = 0
for lab in itertools.product("ADN", repeat=P):
    L += 1; A = frozenset(i for i, x in enumerate(lab) if x == "A"); D = frozenset(i for i, x in enumerate(lab) if x == "D")
    lo = min(cost(S, A, D, 1, 0) for S in subsets)
    null_best += cost(frozenset(), A, D, 1, 0) == lo; eb = cost(frozenset(range(P)), A, D, 1, 0) == lo; every_best += eb; every_best_iff += eb == (not D)
print(f"labelings {L}: 'nowhere' among the best in {null_best}; 'everywhere' among the best in {every_best}; 'everywhere best <=> nothing denied' holds in {every_best_iff}")

print("\n=== C3 the best tunes, c > 0 and u > 0")
ok = 0; L = 0; unique = 0
for lab in itertools.product("ADN", repeat=P):
    L += 1; A = frozenset(i for i, x in enumerate(lab) if x == "A"); D = frozenset(i for i, x in enumerate(lab) if x == "D"); N = frozenset(range(P)) - A - D
    lo = min(cost(S, A, D, 1, 0.5) for S in subsets); best = {S for S in subsets if cost(S, A, D, 1, 0.5) == lo}
    ok += best == {S for S in subsets if A <= S <= A | N}; unique += len(best) == 1
print(f"labelings {L}: best = {{A <= S <= A|N}} in {ok}; a single best tune in {unique} (= labelings with N empty: {2 ** P})")

print("\n=== C4 families, floor and ceiling")
def partitions(n):
    def rec(p, k):
        if len(p) == n: yield p; return
        for x in range(k + 1): yield from rec(p + (x,), max(k, x + 1))
    yield from rec((0,), 1)
def chromatic(nodes, edges):
    for k in range(1, len(nodes) + 1):
        for col in itertools.product(range(k), repeat=len(nodes)):
            c = dict(zip(nodes, col))
            if all(c[a] != c[b] for a, b in edges): return k
    return len(nodes)
r = random.Random(20); bad = cases = empty = 0
for n in (6, 7):
    plans = list(partitions(n))
    for _ in range(300):
        pairs = list(itertools.combinations(range(n), 2)); r.shuffle(pairs)
        ask = pairs[:r.randint(0, 4)]; deny = pairs[4:4 + r.randint(0, 6)]
        par = list(range(n))
        def f(x):
            while par[x] != x: x = par[x]
            return x
        for a, b in ask: par[f(a)] = f(b)
        fam = [f(i) for i in range(n)]; fams = sorted(set(fam))
        inside = any(fam[a] == fam[b] for a, b in deny)
        ok_plans = [p for p in plans if all(p[a] == p[b] for a, b in ask) and all(p[a] != p[b] for a, b in deny)]
        sizes = sorted({len(set(p)) for p in ok_plans}); cases += 1
        if inside: bad += bool(ok_plans); empty += 1; continue
        fedges = {tuple(sorted((fam[a], fam[b]))) for a, b in deny}; chi = chromatic(fams, fedges)
        bad += sizes != list(range(chi, len(fams) + 1))
print(f"cases {cases} (a denied pair inside a family in {empty}); exceptions to point 5: {bad}")
