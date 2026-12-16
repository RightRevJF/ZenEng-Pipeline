"""IDENTITY 8.11: the song's own graph, read three ways (formulas window, 16 Dec 2026). Made-up records only.

A song's stretches of ELL notes are points; each next note is an arrow; the song is a walk on that graph.
  OWN / BOUND ... the join of 8.2 (identity_own_bound.own_and_bound): own arrows that two unlike lines pass along.
  STEER ......... the bits the singer must supply beyond the last ELL notes: at each sung note, -log2 of the share of
                  times that this note followed this context in the song. A point with one way out costs nothing;
                  a FORK (a point with two ways out) costs a choice every time it is passed. A MERGE costs nothing.
                  It is the walk's information given the graph, counted from the song alone.
ELL is not free: it is the length at which stretches stop being found in the world (8.5), here the world's mean match
length rounded up, plus one. Line ends are read as a token, so "what comes after this line" is a fork like any other.
STEER is split into forks that fall at a line's end (where there is a breath) and forks INSIDE a line (at speed).
"""
import math, random
from collections import Counter
from identity_own_bound import own_and_bound, tokens, _line, moves, exposure, form_of

END = ("end", 0)


def steer(lines, ell):
    seq = []
    for ln in lines:
        seq += list(tokens(ln)) + [END]
    n = len(seq)
    ctx, pair = Counter(), Counter()
    for t in range(n):
        c = tuple(seq[max(0, t - ell):t])
        ctx[c] += 1
        pair[(c, seq[t])] += 1
    inside = at_end = 0.0
    forks_in = forks_end = 0
    for t in range(n):
        c = tuple(seq[max(0, t - ell):t])
        b = -math.log2(pair[(c, seq[t])] / ctx[c])
        if b > 1e-12:
            if c and c[-1] == END:
                at_end += b; forks_end += 1
            else:
                inside += b; forks_in += 1
    return {"STEER": inside + at_end, "INSIDE": inside, "AT_END": at_end, "passes_inside": forks_in, "passes_at_end": forks_end}


def ell_of(lines, world):
    return int(math.ceil(own_and_bound(lines, world)["WORLD"])) + 1


def _moves(line):
    return [(line[i][2] - line[i - 1][2], line[i][1]) for i in range(1, len(line))]


def _build(first, mv):
    out, t, p = [(0.0, first[1], first[2])], first[1], first[2]
    for k, d in mv:
        p += k
        out.append((t, d, p))
        t += d
    return out


def main():
    rng = random.Random(20261216)
    world = [[_line(rng, 13) for _ in range(8)] for _ in range(30)]
    L = 13
    A, B, C, D = [_line(rng, L) for _ in range(4)]
    mA, mB, mC, mD = [_moves(x) for x in (A, B, C, D)]
    h = (L - 1) // 2

    def cad(x, mv, k=2):                                   # the same line with another ending (its last k moves new)
        new = _moves(_line(rng, k + 1))
        return _build(x[0], mv[:-k] + new)
    A2, B2, C2 = cad(A, mA), cad(B, mB), cad(C, mC)
    ab, bc, ca = _build(A[0], mA[:h] + mB[h:]), _build(B[0], mB[:h] + mC[h:]), _build(C[0], mC[:h] + mA[h:])
    ac, ba, cb = _build(A[0], mA[:h] + mC[h:]), _build(B[0], mB[:h] + mA[h:]), _build(C[0], mC[:h] + mB[h:])
    songs = [
        ("LOOP: one line twelve times", [A] * 12),
        ("UNRELATED PAIRS: A A B B C C, twice", [A, A, B, B, C, C] * 2),
        ("THROUGH-WRITTEN: twelve unrelated lines", [_line(rng, L) for _ in range(12)]),
        ("PERIODS: A A' B B' C C' (same line, other ending), twice", [A, A2, B, B2, C, C2] * 2),
        ("PERIODS, said once each way: A A' B B' C C' then six new lines", [A, A2, B, B2, C, C2] + [_line(rng, L) for _ in range(6)]),
        ("CHAIN: every half in two unlike lines, six lines twice", [ab, bc, ca, ac, ba, cb] * 2),
        ("CHAIN, no return: twelve lines of halves", [ab, bc, ca, ac, ba, cb, _build(A[0], mA[:h] + mD[h:]), _build(D[0], mD[:h] + mA[h:]),
                                                      _build(B[0], mB[:h] + mD[h:]), _build(D[0], mD[:h] + mB[h:]), _build(C[0], mC[:h] + mD[h:]), _build(D[0], mD[:h] + mC[h:])]),
    ]
    ell = ell_of(songs[3][1], world)
    print(f"The song's own graph (made-up records; ELL = {ell}, from the world's match length)\n")
    print(f"{'song':66s} {'I, bits':>8s} {'STEER':>7s} {'inside':>7s} {'at ends':>8s} {'forks passed inside':>20s}")
    for nm, x in songs:
        r, s = own_and_bound(x, world), steer(x, ell)
        print(f"{nm:66s} {r['I']:8.1f} {s['STEER']:7.1f} {s['INSIDE']:7.1f} {s['AT_END']:8.1f} {s['passes_inside']:20d}")

    print("\nTwo lines, A and B, sung A B A B A B; B shares a part of A. STEER inside the lines, by how much is shared and where:")
    print(f"{'shared share':>13s} {'B begins as A (a fork)':>24s} {'B ends as A (a merge)':>24s} {'I, begins':>10s} {'I, ends':>9s}")
    for k in range(0, L):                                  # k = shared moves of L - 1
        fresh = _moves(_line(random.Random(77), L))
        Bf = _build(A[0], mA[:k] + fresh[k:]) if k else _build(B[0], fresh)
        Bm = _build(B[0], fresh[:L - 1 - k] + mA[L - 1 - k:]) if k else _build(B[0], fresh)
        xf, xm = [A, Bf] * 3, [A, Bm] * 3
        print(f"{k / (L - 1):13.2f} {steer(xf, ell)['INSIDE']:24.1f} {steer(xm, ell)['INSIDE']:24.1f} {own_and_bound(xf, world)['I']:10.1f} {own_and_bound(xm, world)['I']:9.1f}")

    print("\nThe join pushed with no constraint (as in 8.4): what happens to STEER")
    for sd in range(4):
        r2 = random.Random(500 + sd)
        z = [_line(r2, 13) for _ in range(8)]
        z = z[:4] + z[:2] + z[4:]
        s0 = steer(z, ell)
        v = own_and_bound(z, world)["I"]
        i0 = v
        for _ in range(120):
            cands = [moves(z, r2) for _ in range(12)]
            vals = [own_and_bound(c, world)["I"] for c in cands]
            j = max(range(12), key=lambda i: vals[i])
            if vals[j] > v:
                z, v = cands[j], vals[j]
        s1 = steer(z, ell)
        print(f"  song {sd}: I {i0:6.1f} -> {v:6.1f};  STEER inside the lines {s0['INSIDE']:5.1f} -> {s1['INSIDE']:5.1f} bits;  forks passed inside {s0['passes_inside']} -> {s1['passes_inside']}")


if __name__ == "__main__":
    main()
