"""IDENTITY 8.12: the join read as a floor (formulas window, 16 Dec 2026). Made-up records only; nothing is evidence about music."""
import random
from identity_own_bound import whole_floor, _line, _organism, moves, form_of
from identity_graph import _moves, _build


def main(draws=20):
    kinds = ("organism", "periods (a line and its twin with another ending)", "chain of halves", "four unrelated lines each twice",
             "eight unrelated lines", "one line eight times", "organism, its near copy already in the world", "organism after 30 random moves",
             "organism after 150 random moves")
    res = {k: [0, 0.0, 0.0] for k in kinds}
    forms = set()
    for d in range(draws):
        rng = random.Random(4000 + d)
        world = [[_line(rng, 13) for _ in range(8)] for _ in range(30)]
        L = 13
        org = _organism(rng)
        A, B, C = [_line(rng, L) for _ in range(3)]
        mA, mB, mC = _moves(A), _moves(B), _moves(C)

        def cad(x, mv):
            return _build(x[0], mv[:-2] + _moves(_line(rng, 3)))
        per = [A, cad(A, mA), B, cad(B, mB), C, cad(C, mC)] * 2
        h = 6
        chain = [_build(A[0], mA[:h] + mB[h:]), _build(B[0], mB[:h] + mC[h:]), _build(C[0], mC[:h] + mA[h:]),
                 _build(A[0], mA[:h] + mC[h:]), _build(B[0], mB[:h] + mA[h:]), _build(C[0], mC[:h] + mB[h:])] * 2
        pairs = [x for x in (A, B, C, _line(rng, L)) for _ in (0, 1)]
        med = [_line(rng, L) for _ in range(8)]
        near = [list(ln) for ln in org]
        for i in (0, 3):
            o, dd, m = near[i][4]
            near[i][4] = (o, dd, m + 1)
        near = [[(o, dd, m + 2) for (o, dd, m) in ln] for ln in near]
        w30 = org
        for _ in range(30):
            w30 = moves(w30, rng)
        w150 = w30
        for _ in range(120):
            w150 = moves(w150, rng)
        forms.add(form_of(w150))
        cases = (org, per, chain, pairs, med, [A] * 8, None, w30, w150)
        for k, x in zip(kinds, cases):
            r = whole_floor(org, world + [near], seed=d) if x is None else whole_floor(x, world, seed=d)
            res[k][0] += r["PASS"]; res[k][1] += r["I"]; res[k][2] += r["TOP_SHUFFLED"]
    print(f"The join as a floor: passes when I is above every one of 20 inside-shuffled copies ({draws} fresh made-up worlds)\n")
    print(f"{'made-up song':52s} {'pass':>8s} {'mean I':>8s} {'mean top shuffled':>18s}")
    for k in kinds:
        p, i, t = res[k]
        print(f"{k:52s} {p:3d}/{draws:<4d} {i / draws:8.1f} {t / draws:18.1f}")
    print(f"\nforms reached by 150 random moves from one form: {len(forms)} different in {draws} draws")


if __name__ == "__main__":
    main()
