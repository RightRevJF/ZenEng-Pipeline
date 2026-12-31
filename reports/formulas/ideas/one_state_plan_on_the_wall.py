"""The plan put to the 505 (the maintainer, 31 Dec 17:25 and 18:36 ET: "put the plan to the 505:
does any look-alike song have it?").  Made-up lines only.  No song opened.

THE PLAN (arrow of time 16:58, smaller after its checks, the maintainer 18:15): "each line
twice running, then the lines back later".  It places lines and does not ask what they are.

THE RULE, stated before the run:
  1. AT THE SIZE OF A LINE.  The 505 are all A A B A.
  2. AT THE SIZE OF HALF A LINE, cells alike if tied as in C17 (one is the other again, moved,
     upside down or backwards).  A song is then a row of eight family names
     a1 a2 a1 a2 b1 b2 a1 a2.
     A family is PAIRED if its second hearing comes straight after its first.
     It COMES BACK if, after that, it is heard again with another family between.
     The song HAS THE PLAN if every family is paired and at least one comes back.
  3. The mark of a song: (families, paired, come back, heard once only).
  4. Twins: the 413 pairs alike in the whole cost (30 Dec).

FORECASTS (written 31 Dec 18:4x ET, before any run):
  F1  by hand, at the size of a line: A is sung twice running and comes back; B is sung once.
      That is so in all 505 alike, so the plan parts none of them.  (The maintainer expected
      that none has A A; all have.)
  F2  at the size of a half: the plan needs a1 tied to a2, and of the five A only 5 4 2 3 1 0
      has that.  So fewer than 15 songs have the plan, every one with that A.
  F3  the mark takes at most 10 values and parts 60 to 200 of the 413 pairs of twins, fewer
      than codes' gain did (206).
  F4  in the other four A (404 songs) no family of A is paired: the row opens X Y X Y, which
      is the plan's own second choice ("if a return at once tires him a little").

RESULT (one run, 31 Dec 18:33 ET, at b1df7d49a, which is when the forecasts were written too;
F1, F2, F4 held; F3 FAILED in its second half and is not re-formed):
  F1 held, by hand: at the size of a line all 505 are alike (A twice running and back; B once).
  F2 held: 12 songs have the plan at the size of a half, every one with A = 5 4 2 3 1 0.
      Their rows read X X X X Y Y X X.
  F3: seven marks (held).  They part 254 of the 413 pairs of twins, not 60 to 200, and MORE
      than codes' gain (206), not fewer (FAILED).
  F4 held: all 404 songs on the other four A open X Y X Y.  B's two halves are one family in
      65 of the 505.
  The marks (families, paired, come back, heard once): (4,0,2,2) 256 songs; (3,0,2,1) 96;
  (3,1,1,2) 74; (3,1,2,0) 52; (2,1,1,1) 14; (2,2,1,0) 12; (1,1,0,0) 1.
  As run, "comes back" was counted for a family whether or not it was paired first.
What it says:
  - At the size of a line the plan is blind to the wall, as every measure of letters is.
  - At the size of a half it is met by 12 songs of 505, and whether a song can meet it at all
    is settled by its A (one A of five).  Four fifths of the wall open on the plan's own
    second choice, X Y X Y.
  - It places cells without asking what they are, so what parts the twins here is only which
    halves happen to be kin.  It does not say which twin is the better.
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

def shape(c):
    iv = tuple(b - a for a, b in zip(c, c[1:]))
    return min(iv, tuple(-x for x in iv), tuple(-x for x in reversed(iv)), tuple(reversed(iv)))

def mark(a, b):
    row = [shape(c) for l in (a, a, b, a) for c in (l[:3], l[3:])]
    fams = list(dict.fromkeys(row)); paired = back = once = 0
    for f in fams:
        pos = [i for i, x in enumerate(row) if x == f]
        if len(pos) == 1: once += 1; continue
        if pos[1] == pos[0] + 1: paired += 1
        if any(q - p > 1 for p, q in zip(pos[1:], pos[2:])) or (pos[1] != pos[0] + 1 and len(pos) > 1 and False): back += 1
    return (len(fams), paired, back, once), row

def main():
    A = [x for x in ORD if dear(x) == 1]; B = [x for x in ORD if dear(x) == 7]
    songs = [(a, b) for a in A for b in B]
    res = {s: mark(*s)[0] for s in songs}
    vals = {}
    for v in res.values(): vals[v] = vals.get(v, 0) + 1
    print("marks (families, paired, come back, heard once):", dict(sorted(vals.items())))
    plan = [s for s, (k, p, bk, o) in res.items() if p == k and bk >= 1]
    print(f"F2 songs with the plan: {len(plan)}; their A: {sorted(set(a for a, b in plan))}")
    for s in plan[:8]: print("    ", s, res[s])
    ck = {}
    for s in songs: ck.setdefault(cost_key(*s), []).append(s)
    twins = [(s, t) for v in ck.values() for s, t in itertools.combinations(v, 2)]
    print(f"F3 values {len(vals)}; twin pairs parted {sum(1 for s, t in twins if res[s] != res[t])} of {len(twins)}")
    other = [s for s in songs if s[0] != (5, 4, 2, 3, 1, 0)]
    print(f"F4 the other four A: {len(other)} songs; with a1 a2 a1 a2 as X Y X Y: {sum(1 for a, b in other if shape(a[:3]) != shape(a[3:]))};"
          f" with B's two halves one family (paired): {sum(1 for a, b in songs if shape(b[:3]) == shape(b[3:]))} of all 505")

if __name__ == "__main__":
    main()
