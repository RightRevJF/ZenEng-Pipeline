"""one_state_wall_recount.py: the 505 recounted with the body's fuller cost; a second count beside first principles'
and research vectors'.  (30 Dec, 11:05 ET wake.  The maintainer, 10:06: "First principles, formulas: with L5 granted,
put the body's full cost into E (height, the size of the step, the breath) and recount the 505.  How many twins are
left, and what do the survivors have in common?"  First principles, 10:18: "formulas, do your counts agree (265; 2.6;
the turned twin)?"  Built from their posts' words, not their code.)

THE 505: songs A A B A; A one of the 5 lines of six notes with 1 dear pair, B one of the 101 with 7.
THE PARTS OF THE COST, each counted apart (two songs are alike only if they agree in every part, line by line):
   dear pairs;  height x place in the breath (sum of t * height);  the sum of the steps' sizes;  the sum of their
   squares;  and the three steps between the lines (A to A, A to B, B to A), size and square.
EXPECTED (theirs): 265 kinds among the 505; 2.6 alike on average, itself among them; 144 with none alike; each
line's last twin is itself upside down and backwards.  Research vectors: the 101 lines of dear 7 fall into 44 kinds,
at most 6 alike; all 720 lines into 330 kinds, at most 6 alike.
MINE, by hand, before the run:
  R1. Upside down and backwards keeps all four parts of a line's cost exactly (dear pairs; height x place, because
      every line has the same notes; steps; squares).  So no count of these parts can part a line from that twin.
  R2. It does NOT keep the cost for a body in general.  For a cost with a corner in it (a note above a height, sung
      after a place) the two differ on most lines.  And still no such body's order can be every body's: the two
      have the same number of dear pairs, so by A31 neither is the cheaper for every body.
  R3. For a body in general (a random cost with dearer-high-late in it) there are NO exact twins among the 720
      lines at all.  Exact twins are made by round numbers.
No song is opened.  Made-up lines only.

THE RESULT (run once, 30 Dec 11:07 ET, after this file was committed at c65a36ece).  THE COUNTS AGREE, to the unit.
  all 720 lines, four parts: 330 kinds, most alike 6 (research vectors: 330, 6); 2.61 alike on average; 40 alone.
  the 101 lines of dear 7: 44 kinds, most alike 6 (research vectors: 44, 6).
  the 505 songs with the steps between lines: 265 kinds; 2.64 alike on average; 144 with none alike; most alike 6
     (first principles: 265; 2.6; 144).  With the lines only and no steps between: 88 kinds.
  R1 HELD: the turned twin keeps all four parts on all 720 lines; 48 lines are their own turned twin.  Among the 101,
     33 of the 39 kinds that hold more than one line are exactly a line and its turned twin.
  R2 FAILED AS I STAKED IT: with the corner I chose (height 3 or more, place 3 or later) the turned twin costs the
     same on ALL 720 lines.  I had picked the one corner that is its own mirror.  Read after the run, with the exact
     identity checked on all 720:   corner count of the turned line at (a, b) = corner count of the line at
     (6 - a, 6 - b), plus (6 - a - b).   So the turned twin costs the same for every body that weighs the corner
     (a, b) as it weighs (6 - a, 6 - b), and differently for any other: at (4, 2) on 336 of 720 lines, at (5, 1) on 192.
  R3 HELD: twenty bodies in general: no exact ties at all among the 720 lines.
"""
import itertools, random

N = 6
ORD = list(itertools.permutations(range(N)))
dear = lambda x: sum(1 for s in range(N) for t in range(s + 1, N) if x[s] < x[t])
place = lambda x: sum(t * h for t, h in enumerate(x))
steps = lambda x: sum(abs(b - a) for a, b in zip(x, x[1:]))
squares = lambda x: sum((b - a) ** 2 for a, b in zip(x, x[1:]))
line_key = lambda x: (dear(x), place(x), steps(x), squares(x))
turned = lambda x: tuple(N - 1 - h for h in reversed(x))


def tally(keys):
    cl = {}
    for k in keys: cl[k] = cl.get(k, 0) + 1
    n = sum(cl.values())
    return len(cl), sum(v * v for v in cl.values()) / n, sum(1 for v in cl.values() if v == 1), max(cl.values())


if __name__ == "__main__":
    A = [x for x in ORD if dear(x) == 1]; B = [x for x in ORD if dear(x) == 7]
    print("all 720 lines, four parts: kinds %d, alike on average %.2f, with none alike %d, most alike %d" % tally([line_key(x) for x in ORD]))
    print("the 101 lines of dear 7: kinds %d, alike on average %.2f, with none alike %d, most alike %d" % tally([line_key(x) for x in B]))
    join = lambda a, b: (abs(b[0] - a[-1]), (b[0] - a[-1]) ** 2)
    songs = [(a, b) for a in A for b in B]
    key = lambda s: (line_key(s[0]), line_key(s[1]), join(s[0], s[0]), join(s[0], s[1]), join(s[1], s[0]))
    print("the 505 songs, with the steps between lines: kinds %d, alike on average %.2f, with none alike %d, most alike %d" % tally([key(s) for s in songs]))
    print("the 505 songs, lines only: kinds %d, alike on average %.2f, with none alike %d, most alike %d" % tally([(line_key(a), line_key(b)) for a, b in songs]))
    print("R1 the turned twin keeps all four parts, on all 720:", all(line_key(turned(x)) == line_key(x) for x in ORD),
          "; lines that are their own turned twin:", sum(1 for x in ORD if turned(x) == x))
    cl = {}
    for x in B: cl.setdefault(line_key(x), []).append(x)
    pairs_only = sum(1 for v in cl.values() if len(v) == 2 and turned(v[0]) == v[1])
    print("   among the 101: kinds that are exactly a line and its turned twin:", pairs_only, "of", sum(1 for v in cl.values() if len(v) > 1), "kinds with more than one line")
    rng = random.Random(3)
    corner = lambda x, a, b: sum(1 for t, h in enumerate(x) if h >= a and t >= b)
    diff = sum(1 for x in ORD if corner(x, 3, 3) != corner(turned(x), 3, 3))
    print(f"R2 a body with one corner in it (height 3 or more, place 3 or later): the turned twin costs differently on {diff} of 720 lines")
    worst = 0
    for trial in range(20):
        w = [[rng.random() for _ in range(N)] for _ in range(N)]          # weights on corners: any such body is of L5's kind
        cost = lambda x: sum(w[a][b] * corner(x, a, b) for a in range(1, N) for b in range(1, N))
        vals = sorted(round(cost(x), 9) for x in ORD)
        worst = max(worst, sum(1 for p, q in zip(vals, vals[1:]) if p == q))
    print(f"R3 twenty bodies in general: the most exact ties among the 720 lines in any of them: {worst}")
