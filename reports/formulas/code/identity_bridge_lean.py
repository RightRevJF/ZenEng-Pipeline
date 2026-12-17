"""IDENTITY 8.14: why might songs with a bridge pass the floor less? (formulas window, 16 Dec 2026; made-up records only)
Two guesses are told apart: (1) more kinds of section, each whole in itself, make the floor harder; (2) a bridge whose
lines are unrelated to anything adds loose matter, and the floor reads the song as less whole for it."""
import random
from identity_own_bound import whole_floor, _line, _moves_of, _from


def group(rng, n=6):
    """four lines made of two ideas, turned and joined: a section whole in itself"""
    s = [_line(rng, n + 1) for _ in range(2)]
    mv = [_moves_of(x) for x in s]
    f = [x[0] for x in s]
    return [_from(f[0], mv[0] + [(2, 1.0)] + mv[1]), _from(f[1], mv[1] + [(-1, 1.0)] + mv[0]),
            _from(f[0], mv[0] + [(1, 0.5)] + mv[0]), _from(f[1], mv[1] + [(-2, 1.0)] + mv[1])]


if __name__ == "__main__":
    cases = ("one kind of section, five times", "two kinds, each whole", "three kinds, each whole",
             "one kind, and a bridge of two unrelated lines", "one kind, and a bridge of four unrelated lines",
             "one kind, and a bridge made of its own ideas")
    res = {c: [0, 0.0] for c in cases}
    N = 40
    for k in range(N):
        rng = random.Random(8000 + k)
        world = [[_line(rng, 13) for _ in range(8)] for _ in range(30)]
        A, B, C = group(rng), group(rng), group(rng)
        own_bridge = [A[1], A[0]]
        own_bridge = [_from(A[0][0], _moves_of(A[3])[:6] + [(3, 1.0)] + _moves_of(A[2])[:6]), _from(A[1][0], _moves_of(A[2])[7:] + [(-3, 1.0)] + _moves_of(A[3])[7:])]
        songs = (A * 5, A + B + A + B + B, A + B + A + C + B, A + A + [_line(rng, 13), _line(rng, 13)] + A + A,
                 A + A + [_line(rng, 13) for _ in range(4)] + A + A, A + A + own_bridge + A + A)
        for c, x in zip(cases, songs):
            f = whole_floor(x, world, seed=k)
            res[c][0] += f["PASS"]; res[c][1] += f["EXCESS"]
    print(f"{'made-up song':52s} {'passes the floor':>17s} {'mean EXCESS':>12s}")
    for c in cases:
        print(f"{c:52s} {res[c][0]:>10d}/{N:<6d} {res[c][1] / N:12.1f}")
