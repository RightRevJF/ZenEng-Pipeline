"""Two questions put to me about the 505, answered from the list (31 Dec; made-up lines only).

(1) Arrow of time, page 6 (14:54 ET; the maintainer, 15:12): "of the 413 pairs of twins that
    the whole cost prices alike, how many does the count of pieces part?"
    THE COUNT, as page 6 has it: the load of a line is the fewest pieces it can be cut into,
    each piece one note or a stretch (notes side by side, in order) that he has heard in an
    earlier line.  A song's load is the sum over its lines.  For A A B A that is
    6 + 1 + pieces(B, cut from stretches of A) + 1.
    "L2 in pieces, pending the writer's word."
(2) Deep reading (16:24): "in C17 a half of B is tied to a half of A in 111 of the 505.  In how
    many is it B's FIRST half?"

FORECASTS (written 31 Dec 16:5x ET, before any run):
  F1  the page's own figures come out: the 505 weigh 10, 11, 12, 13, 14 pieces in 2, 16, 57,
      192 and 238 songs.
  F2  twins are harder to part than songs taken at random (the page: six pairs in ten).  Turned
      upside down and backwards, a step down stays a step down, and A is nearly all steps
      down.  So the count of pieces parts 25 to 50 in 100 of the 413 pairs of twins.
  F3  no arrow in any of the 505 by this count: the heaviest line is A from either end, and
      the sum is the same both ways.  (The page says so; the run confirms.)
  F4  for deep reading: B's first half is tied to a half of A in 40 to 70 of the 111.

RESULT (one run, 31 Dec 16:42 ET, at 73f50a66c, which is when the forecasts were written too:
"16:5x" above was a guess at the clock; F1, F3, F4 held; F2 FAILED and is not re-formed):
  F1 held: 2, 16, 57, 192 and 238 songs at 10 to 14 pieces.  The page's figures, by a second hand.
  F2 FAILED: the count of pieces parts 228 of the 413 pairs of twins, 55 in 100 and not the
      25 to 50 I forecast.  Twins are harder to part than songs at random (62 in 100), as I
      reasoned, but less so than I thought.  Cost and pieces together: 373 kinds where the
      cost alone has 265, and 275 songs then stand alone.
  F3 held: no arrow in any of the 505.
  F4 held: B's first half is tied to a half of A in 56 songs, its second half in 56, both in 1.
What it says:
  - "How much B is made of its A" is a thing the cost does not see: it parts more than half
    of the cost's twins.  It has no arrow on these songs and says nothing of better.
  - The tie between halves has no favoured end: first half and second half, 56 each.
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

def load(line, heard):
    """Fewest pieces: single notes, or stretches found in any line heard before."""
    known = set()
    for h in heard:
        for i in range(len(h)):
            for j in range(i + 2, len(h) + 1): known.add(h[i:j])
    best = [0] + [99] * len(line)
    for e in range(1, len(line) + 1):
        for s in range(e):
            if e - s == 1 or line[s:e] in known: best[e] = min(best[e], best[s] + 1)
    return best[-1]

def song_loads(lines):
    return [load(l, lines[:i]) for i, l in enumerate(lines)]

def shape(c):
    iv = tuple(b - a for a, b in zip(c, c[1:]))
    return min(iv, tuple(-x for x in iv), tuple(-x for x in reversed(iv)), tuple(reversed(iv)))

def main():
    A = [x for x in ORD if dear(x) == 1]; B = [x for x in ORD if dear(x) == 7]
    songs = [(a, b) for a in A for b in B]
    tot = {}; arrow = 0
    for a, b in songs:
        f = song_loads((a, a, b, a)); r = song_loads((a, b, a, a))
        tot[(a, b)] = sum(f); arrow += (max(f) != max(r)) or (sum(f) != sum(r))
    dist = {}
    for v in tot.values(): dist[v] = dist.get(v, 0) + 1
    print("F1 loads:", dict(sorted(dist.items())))
    ck = {}
    for s in songs: ck.setdefault(cost_key(*s), []).append(s)
    twins = [(s, t) for v in ck.values() for s, t in itertools.combinations(v, 2)]
    parted = sum(1 for s, t in twins if tot[s] != tot[t])
    allp = sum(1 for s, t in itertools.combinations(songs, 2) if tot[s] != tot[t]); na = len(songs) * (len(songs) - 1) // 2
    print(f"F2 twin pairs parted by the count of pieces: {parted} of {len(twins)} ({100 * parted / len(twins):.0f} in 100);"
          f" of all pairs {100 * allp / na:.0f} in 100")
    both = {}
    for s in songs: both[(cost_key(*s), tot[s])] = both.get((cost_key(*s), tot[s]), 0) + 1
    print(f"   cost and pieces together: {len(both)} kinds (the cost alone {len(ck)}); songs then alone {sum(1 for v in both.values() if v == 1)}")
    print(f"F3 songs with an arrow (heaviest line or sum differs backwards): {arrow}")
    first = second = bothh = 0
    for a, b in songs:
        sa = {shape(a[:3]), shape(a[3:])}
        t1 = shape(b[:3]) in sa; t2 = shape(b[3:]) in sa
        first += t1; second += t2; bothh += t1 and t2
    print(f"F4 B's first half tied to a half of A: {first}; its second half: {second}; both: {bothh}; either: {first + second - bothh}")

if __name__ == "__main__":
    main()
