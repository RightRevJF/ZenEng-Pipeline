"""IDENTITY 8.13: the floor read on one stream at a time (formulas window, 16 Dec 2026). Made-up records only.
A song whose unlike lines share RHYTHM only (three rhythms, each under two different pitch lines) is whole in its rhythm
and looks like unrelated lines to the reading of both together, because that reading needs exact stretches of both."""
import random
from identity_own_bound import whole_floor, in_stream, _line, _organism


def with_rhythm(src, pitches):
    out, t = [], 0.0
    for (_, d, _), (_, _, m) in zip(src, pitches):
        out.append((t, d, m))
        t += d
    return out


if __name__ == "__main__":
    res = {}
    for k in range(20):
        rng = random.Random(600 + k)
        world = [[_line(rng, 13) for _ in range(8)] for _ in range(30)]
        R = [_line(rng, 13) for _ in range(3)]
        rhy = []
        for r in R:
            rhy += [with_rhythm(r, _line(rng, 13)), with_rhythm(r, _line(rng, 13))]
        P = [_line(rng, 13) for _ in range(3)]
        pit = []
        for p in P:
            pit += [with_rhythm(_line(rng, 13), p), with_rhythm(_line(rng, 13), p)]
        cases = {"lines share rhythm only": rhy * 2, "lines share pitches only": pit * 2, "organism (shares both)": _organism(rng),
                 "unrelated lines, each twice": [x for x in [_line(rng, 13) for _ in range(6)] for _ in (0, 1)]}
        for nm, x in cases.items():
            for st in ("both", "pitch", "rhythm"):
                f = in_stream(st, whole_floor, x, world, seed=k)
                a = res.setdefault((nm, st), [0, 0.0])
                a[0] += f["PASS"]; a[1] += f["EXCESS"]
    print(f"{'made-up song (20 fresh worlds)':32s} " + " ".join(f"{st + ': pass, mean EXCESS':>28s}" for st in ("both", "pitch", "rhythm")))
    for nm in ("lines share rhythm only", "lines share pitches only", "organism (shares both)", "unrelated lines, each twice"):
        print(f"{nm:32s} " + " ".join(f"{res[(nm, st)][0]:>14d}/20 {res[(nm, st)][1] / 20:10.1f}" for st in ("both", "pitch", "rhythm")))
