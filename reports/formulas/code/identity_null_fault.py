"""IDENTITY 8.17: why did random-pitch copies pass the floor on real records? (formulas window, 17 Dec 2026; made-up only)
A guess, tested here: the floor sets a song against copies with its PITCHES shuffled inside each line. Shuffling pitches
turns steps into leaps. So any stepwise tune on returning rhythms beats its own scrambles, whatever its pitches are:
the floor is partly reading "small moves on rhythms that return", not shared matter.
Three copies of each made-up song are read: (1) pitches drawn at random with leaps (my own dry run's damage);
(2) a random WALK of small steps on the song's own rhythm (nearer to what the bench's k6 seems to be);
and the song itself. Then the same with a second null that keeps every move and only reorders the notes of a line."""
import random
from identity_own_bound import own_and_bound, whole_floor, tokens, _line, _organism


def leaps(song, rng):
    memo = {}
    out = []
    for ln in song:
        k = tokens(ln)
        if k not in memo:
            memo[k] = [60 + rng.randrange(-7, 8) for _ in ln]
        out.append([(o, d, p) for (o, d, _), p in zip(ln, memo[k])])
    return out


def walk(song, rng):
    memo = {}
    out = []
    for ln in song:
        k = tokens(ln)
        if k not in memo:
            p, ps = 60 + rng.randrange(-3, 4), []
            for _ in ln:
                ps.append(p)
                p += rng.choice((-2, -1, -1, 0, 1, 1, 2))
            memo[k] = ps
        out.append([(o, d, p) for (o, d, _), p in zip(ln, memo[k])])
    return out


def floor_moves(lines, world, n=20, seed=0):
    """the same floor with another scrambled self: each line's notes after the first are put in a new order, moves and
    lengths going together, so every move the song has is kept and only the stretches are broken"""
    rng = random.Random(seed)
    I0 = own_and_bound(lines, world)["I"]
    top = tot = 0.0
    for _ in range(n):
        memo, y = {}, []
        for ln in lines:
            k = tokens(ln)
            if k not in memo:
                idx = list(range(1, len(ln)))
                rng.shuffle(idx)
                memo[k] = idx
            mv = [(ln[j][2] - ln[j - 1][2], ln[j][1]) for j in memo[k]]
            t, p, new = ln[0][0] + ln[0][1], ln[0][2], [ln[0]]
            for dm, d in mv:
                p += dm
                new.append((t, d, p))
                t += d
            y.append(new)
        v = own_and_bound(y, world)["I"]
        top = max(top, v)
        tot += v
    return {"PASS": I0 > top, "EXCESS": I0 - tot / n}


if __name__ == "__main__":
    N = 30
    res = {}
    for k in range(N):
        rng = random.Random(9000 + k)
        world = [[_line(rng, 13) for _ in range(8)] for _ in range(30)]
        x = _organism(rng)
        for nm, y in (("the song", x), ("its pitches random, with leaps", leaps(x, rng)), ("a random walk of small steps on its rhythm", walk(x, rng))):
            a, b = whole_floor(y, world, seed=k), floor_moves(y, world, seed=k)
            r = res.setdefault(nm, [0, 0.0, 0, 0.0])
            r[0] += a["PASS"]; r[1] += a["EXCESS"]; r[2] += b["PASS"]; r[3] += b["EXCESS"]
    print(f"{'made-up (30 songs)':44s} {'pitch-shuffle null: pass, EXCESS':>34s} {'move-order null: pass, EXCESS':>32s}")
    for nm, r in res.items():
        print(f"{nm:44s} {r[0]:>20d}/{N} {r[1] / N:9.1f} {r[2]:>18d}/{N} {r[3] / N:9.1f}")
