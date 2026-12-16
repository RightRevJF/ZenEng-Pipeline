"""A dry run of rules/WHOLE_FLOOR_READING.md on made-up benches (formulas window, 16 Dec 2026). No record opened.
It shows the readings can be computed as written and that reading D can come out either way: it passes on a bench of
made-up songs whose lines share matter and does not on a bench of made-up songs whose lines are unrelated."""
import random
from identity_own_bound import own_and_bound, whole_floor, belonging, in_stream, tokens, _line, _organism


def near_copy(song, rng):
    y = [[(o, d, m + 2) for (o, d, m) in ln] for ln in song]
    types = list(dict.fromkeys(tokens(ln) for ln in song))
    for u in rng.sample(types, min(2, len(types))):
        t = rng.randrange(1, len(u))
        for i, ln in enumerate(song):
            if tokens(ln) == u:
                o, d, m = y[i][t]
                y[i][t] = (o, d, m + 1)
    return y


def transplant(song, others, rng):
    """returns (the transplant, the line types taken out, the foreign line types put in)"""
    types = list(dict.fromkeys(tokens(ln) for ln in song))
    out = [list(ln) for ln in song]
    pool = [ln for s in others for ln in s]
    gone, came = [], []
    for u in rng.sample(types, len(types) // 2):
        src = min(rng.sample(pool, min(40, len(pool))), key=lambda ln: abs(len(ln) - len(u)))
        gone.append(u)
        for i, ln in enumerate(song):
            if tokens(ln) == u:
                shift = ln[0][2] - src[0][2]
                out[i] = [(ln[0][0] + (o - src[0][0]), d, m + shift) for (o, d, m) in src]
                new = tokens(out[i])
        came.append(new)
    return out, gone, came


def k6(song, rng):
    return [[(o, d, 60 + rng.randrange(-7, 8)) for (o, d, _) in ln] for ln in song]


def bench(kind, n, rng):
    if kind == "whole":
        return [_organism(rng) for _ in range(n)]
    out = []
    for _ in range(n):
        ls = [_line(rng, 13) for _ in range(6)]
        out.append([ls[i] for i in (0, 1, 2, 3, 0, 1, 2, 3, 4, 5, 2, 3)])
    return out


if __name__ == "__main__":
    for kind in ("whole", "unrelated lines with returns"):
        rng = random.Random(31)
        B = bench("whole" if kind == "whole" else "x", 24, rng)
        n = len(B)
        a = c = d = fl = b_n = b_fail = b_low = 0
        ds = {"both": 0, "pitch": 0, "rhythm": 0}
        for i, x in enumerate(B):
            others = [s for j, s in enumerate(B) if j != i]
            f0 = whole_floor(x, others, seed=i)
            a += own_and_bound([[(o + 4, dd, m + 2) for (o, dd, m) in ln] for ln in x], others)["I"] == f0["I"]
            fl += f0["PASS"]
            if f0["PASS"]:                                # B is read only on songs that pass the floor
                fk = whole_floor(k6(x, rng), others, seed=i)
                b_n += 1
                b_fail += not fk["PASS"]
                b_low += fk["EXCESS"] < f0["EXCESS"]
            c += whole_floor(near_copy(x, rng), others + [x], seed=i)["PASS"]
            r = random.Random(1000 + i)                    # D: donors are held OUT of the world for both readings
            idx = list(range(len(others)))
            r.shuffle(idx)
            donors = [others[j] for j in idx[:len(idx) // 2]]
            world = [others[j] for j in idx[len(idx) // 2:]]
            y, gone, came = transplant(x, donors, r)
            for st in ("both", "pitch", "rhythm"):
                bx, by = in_stream(st, belonging, x, world), in_stream(st, belonging, y, world)
                ds[st] += sum(bx[u] for u in gone) / len(gone) > sum(by.get(u, 0.0) for u in came) / len(came)
            d = ds["both"]
        print(f"made-up bench of {n} songs, {kind}:\n   A exact {a}/{n};  songs passing the floor {fl}/{n};  "
              f"B (of those) random-pitch copy fails the floor {b_fail}/{b_n}, reads lower in EXCESS {b_low}/{b_n};  "
              f"C near copies passing {c}/{n};  D above its transplant, both {ds['both']}/{n}, pitch {ds['pitch']}/{n}, rhythm {ds['rhythm']}/{n} (needs {int(0.5 * n + 1.06 * n ** 0.5) + 1} at 0.017)")
