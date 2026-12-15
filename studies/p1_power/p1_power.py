"""What a P1 reading can show (test songs, 14 Dec 2026): exact binomial arithmetic, no data.

A law read on P1 names, for each qualifying pair, the side it calls better. Under the null (the law
says nothing about the writer's choices) each call is right with probability 1/2, independently.
For n qualifying pairs:
  PASS_K(n)  the least k with P(X >= k | 1/2) <= 0.05: k or more right is a pass
  KILL_K(n)  the most k with P(X <= k | 1/2) <= 0.05: k or fewer right is a kill
  between the two: no reading (neither pass nor kill)
  P_MAJ(n)   the chance a null law scores 'more than half' (the rule the derivations wrote)
  POWER(n,q) the chance a law right on each pair with probability q reaches PASS_K
"""
from math import comb


def tail_ge(n, k, p=0.5):
    return sum(comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))


def tail_le(n, k, p=0.5):
    return sum(comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(0, k + 1))


def table(nmax=24, alpha=0.05):
    rows = []
    for n in range(1, nmax + 1):
        pk = next((k for k in range(n + 1) if tail_ge(n, k) <= alpha), None)
        kk = max((k for k in range(n + 1) if tail_le(n, k) <= alpha), default=None)
        maj = tail_ge(n, n // 2 + 1)
        rows.append((n, pk, kk, maj, *(tail_ge(n, pk, q) if pk is not None else 0.0 for q in (0.6, 0.7, 0.8))))
    return rows


if __name__ == "__main__":
    print("n  pass_k  kill_k  P(null scores more than half)  power at q 0.6 / 0.7 / 0.8")
    for n, pk, kk, maj, a, b, c in table():
        print(f"{n:2d}  {str(pk) if pk is not None else '-':>6}  {str(kk) if kk is not None else '-':>6}  {maj:28.3f}  {a:.2f} / {b:.2f} / {c:.2f}")
