"""IDENTITY 8.9: does the join, pushed UNDER a figure-scale give-back, keep more than one form? (formulas window, 16 Dec)
Made-up records only; printed, not judged; nothing here is evidence about music. Expectation written in IDENTITY.md
before this was run."""
import random, sys
from identity_own_bound import own_and_bound, exposure, form_of, moves, _line, tokens

FORMS = ("AABBAABBCCBB", "ABABCDCDEFCD", "AAAABBBBCCDD", "ABCABCABCDDD", "AABAABCDCDEE", "ABABABABCDEF")


def seed_song(rng, form):
    lib = {ch: _line(rng, 11) for ch in sorted(set(form))}
    return [lib[ch] for ch in form]


def push(x, world, rng, g, steps, cands):
    v = own_and_bound(x, world)["I"]
    for _ in range(steps):
        best, bv = None, v
        for _ in range(cands):
            y = moves(x, rng)
            if g is not None and exposure(y, world)["G"] < g:
                continue
            vy = own_and_bound(y, world)["I"]
            if vy > bv:
                best, bv = y, vy
        if best is None:
            break
        x, v = best, bv
    return x


def main(steps=150, cands=10):
    rng = random.Random(20261216)
    world = [[_line(rng, 11) for _ in range(8)] for _ in range(30)]
    for label, rel in (("no constraint", None), ("G no lower than 0.9 of the seed's own", 0.9), ("G no lower than the seed's own", 1.0)):
        print(f"\n{label}")
        ends = []
        for k, form in enumerate(FORMS):
            r = random.Random(900 + k)
            x = seed_song(r, form)
            g0 = exposure(x, world)["G"]
            y = push(x, world, r, None if rel is None else rel * g0, steps, cands)
            ends.append(form_of(y))
            print(f"  seed form {form_of(x)}  I {own_and_bound(x, world)['I']:6.1f}  G {g0:.2f}   ->   end form {form_of(y)}  I {own_and_bound(y, world)['I']:6.1f}  G {exposure(y, world)['G']:.2f}")
        print(f"  different end forms: {len(set(ends))} of {len(ends)}")


if __name__ == "__main__":
    main(*(int(a) for a in sys.argv[1:]))
