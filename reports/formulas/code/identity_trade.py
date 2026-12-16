"""IDENTITY 8.8: how many forms tie under the trade (formulas window, 16 Dec 2026). Counting only; no song, no data.

k ideas; each line holds c of them; a form is a set of line types (each a set of c ideas) with a number of hearings each.
Exposure of an idea = the hearings of every line type that carries it, added up.
A form is ADMISSIBLE when every idea has exposure exactly E and lies in at least two unlike line types.
ASSUMED, not derived: exposure adds across unlike carriers; one E for every idea (ideas of one size).
"""
from itertools import combinations, permutations


def forms(k, c, E):
    types = list(combinations(range(k), c))
    n = k * E // c
    out = []

    def rec(i, left, h):
        if i == len(types):
            if left:
                return
            exp = [0] * k
            car = [0] * k
            for t, x in zip(types, h):
                for a in t:
                    exp[a] += x
                    car[a] += x > 0
            if all(e == E for e in exp) and all(m >= 2 for m in car):
                out.append(tuple(h))
            return
        for x in range(left + 1):
            rec(i + 1, left - x, h + [x])
    rec(0, n, [])
    seen = set()
    for h in out:                                          # one for each pattern, ideas renamed
        best = None
        for p in permutations(range(k)):
            key = tuple(sorted((tuple(sorted(p[a] for a in t)), x) for t, x in zip(types, h) if x))
            best = key if best is None or key < best else best
        seen.add(best)
    return n, len(out), sorted(seen)


if __name__ == "__main__":
    for k, c, E in ((4, 2, 4), (4, 2, 6), (5, 2, 4), (6, 2, 4), (6, 3, 4)):
        n, raw, uniq = forms(k, c, E)
        prof = sorted({tuple(sorted((x for _, x in f), reverse=True)) for f in uniq}, reverse=True)
        print(f"{k} ideas, {c} a line, exposure {E}: {n} lines; {raw} admissible forms, {len(uniq)} once ideas are renamed; "
              f"{len(prof)} different patterns of hearings")
        for p in prof[:6]:
            print("     hearings of the line types:", p)
