"""guard counted on the wall's twins (the maintainer, 31 Dec 22:20 ET: "formulas counts it on the
413"; deep reading, 21:29: "the count in 1, on your 413").  Made-up lines only.  No song opened.
Read in full: deep reading's READING_twins_have_been_put_to_people.md (branch deep-reading).

    guard(x) = how many of the line's strong places hold a home note
               (home notes: 1, 3 and 5 of the key; here the heights 0, 2 and 4).
Strong places, both readings on its page: the line counted in TWO THREES (places 1 and 4) or
in THREE TWOS (places 1, 3 and 5).  A song's mark: (guard of A, guard of B).
Twins: the 413 pairs alike in the whole cost (30 Dec).
Its own caution stands over this file: abstracts only, mostly one laboratory; and the measure
is the engine's old DOWNBEAT_FIT, a net and no ranker.

FORECASTS (written 31 Dec 22:2x ET, before any run; deep reading's figures in brackets):
  F1  on the 101 lines B its figures come out: pairs parted 58 in 100 (two threes) and 62 in
      100 (three twos), within one either way.
  F2  the line upside down and backwards: never parted in three twos (by hand: turning sends
      strong places to weak and home notes to the others, and there are three of each), and
      parted for 32 lines in two threes [32 of 101].
  F3  on the 413 pairs of twins: two threes part 30 to 55 in 100; three twos part 20 to 50 in
      100, and fewer than two threes (many twins are turned twins, which three twos cannot part).
  F4  no song of the 505 has every strong place on a home note in both its lines, in either
      reading, more than 40 times.
"""
import itertools

N = 6
ORD = list(itertools.permutations(range(N)))
dear = lambda x: sum(1 for s in range(N) for t in range(s + 1, N) if x[s] < x[t])
place = lambda x: sum(t * h for t, h in enumerate(x))
steps = lambda x: sum(abs(b - a) for a, b in zip(x, x[1:]))
squares = lambda x: sum((b - a) ** 2 for a, b in zip(x, x[1:]))
line_key = lambda x: (dear(x), place(x), steps(x), squares(x))
join = lambda a, b: (abs(b[0] - a[-1]), (b[0] - a[-1]) ** 2)
cost_key = lambda a, b: (line_key(a), line_key(b), join(a, a), join(a, b), join(b, a))
HOME = {0, 2, 4}
STRONG = {"two threes": (0, 3), "three twos": (0, 2, 4)}
guard = lambda x, r: sum(1 for p in STRONG[r] if x[p] in HOME)
turn = lambda x: tuple(N - 1 - h for h in reversed(x))

def main():
    A = [x for x in ORD if dear(x) == 1]; B = [x for x in ORD if dear(x) == 7]
    songs = [(a, b) for a in A for b in B]
    ck = {}
    for s in songs: ck.setdefault(cost_key(*s), []).append(s)
    twins = [(s, t) for v in ck.values() for s, t in itertools.combinations(v, 2)]
    turned = sum(1 for s, t in twins if s[0] == t[0] and turn(s[1]) == t[1])
    print(f"twin pairs {len(twins)}; of them the same A with B turned: {turned}")
    for r in STRONG:
        pb = list(itertools.combinations(B, 2)); d = sum(1 for x, y in pb if guard(x, r) != guard(y, r))
        tw = sum(1 for b in B if guard(b, r) != guard(turn(b), r))
        pt = sum(1 for s, t in twins if (guard(s[0], r), guard(s[1], r)) != (guard(t[0], r), guard(t[1], r)))
        full = sum(1 for a, b in songs if guard(a, r) == len(STRONG[r]) and guard(b, r) == len(STRONG[r]))
        dist = {}
        for b in B: dist[guard(b, r)] = dist.get(guard(b, r), 0) + 1
        print(f"{r}: pairs of the 101 parted {100 * d / len(pb):.0f} in 100; lines parted from their turned twin {tw};"
              f" twin pairs parted {pt} of {len(twins)} ({100 * pt / len(twins):.0f} in 100); songs with every strong place at home {full};"
              f" guard of the five A {[guard(a, r) for a in A]}; of the 101 B {dict(sorted(dist.items()))}")

if __name__ == "__main__":
    main()
