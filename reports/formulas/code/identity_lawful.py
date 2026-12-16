"""IDENTITY 8.11, the lawful count: what a walk costs to steer once its regularity is learnt (formulas window, 16 Dec 2026).
Made-up records only. The form is the sequence of line types, each named by its first appearance. It is coded as it goes:
the next line is "a new one" or one already heard, with chances learnt from what has followed the present line so far
(add-half). A regular form is learnt and then costs little; the fork count of identity_graph.steer is the upper count."""
import math, random
from identity_own_bound import tokens, _line
from identity_graph import steer, _moves, _build


def lawful(lines):
    toks = [tokens(ln) for ln in lines if len(ln)]
    first = {}
    seq = []
    for u in toks:
        if u not in first:
            first[u] = len(first)
        seq.append(first[u])
    cost, seen, follow = 0.0, 0, {}
    prev = -1
    for s in seq:
        row = follow.setdefault(prev, {})
        opts = seen + 1                                   # any line heard so far, or a new one
        sym = s if s < seen else "new"
        p = (row.get(sym, 0) + 0.5) / (sum(row.values()) + 0.5 * opts)
        cost += -math.log2(p)
        row[sym] = row.get(sym, 0) + 1
        if s >= seen:
            seen += 1
        prev = s
    return cost


if __name__ == "__main__":
    rng = random.Random(20261216)
    L, h = 13, 6
    A, B, C, D = [_line(rng, L) for _ in range(4)]
    mA, mB, mC, mD = [_moves(x) for x in (A, B, C, D)]

    def cad(x, mv):
        return _build(x[0], mv[:-2] + _moves(_line(rng, 3)))
    A2, B2, C2 = cad(A, mA), cad(B, mB), cad(C, mC)
    six = [_build(A[0], mA[:h] + mB[h:]), _build(B[0], mB[:h] + mC[h:]), _build(C[0], mC[:h] + mA[h:]),
           _build(A[0], mA[:h] + mC[h:]), _build(B[0], mB[:h] + mA[h:]), _build(C[0], mC[:h] + mB[h:])]
    jumble = [A, B, A2, C, A, C2, B2, A2, B, C, B2, A]
    cases = [("one line twelve times", [A] * 12), ("twelve unrelated lines", [_line(rng, L) for _ in range(12)]),
             ("A A B B C C, twice", [A, A, B, B, C, C] * 2), ("A A' B B' C C', twice", [A, A2, B, B2, C, C2] * 2),
             ("verse and refrain: A B R R, three times", [A, B, C, C] * 3), ("chain of six, twice", six * 2),
             ("the same six lines and twins in no regular order", jumble)]
    print(f"{'made-up form, twelve lines':52s} {'fork count (upper)':>19s} {'lawful count':>13s}")
    for nm, x in cases:
        s = steer(x, 4)
        print(f"{nm:52s} {s['STEER']:19.1f} {lawful(x):13.1f}")
