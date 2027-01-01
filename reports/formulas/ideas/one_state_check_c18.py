"""A check of ledger C18 in a build of my own (the maintainer, 31 Dec 19:25 ET: "formulas checks
C18").  First principles' seed one: what a singer's miss does to the 505.  Made-up lines only.
Read in full: C18, RULE_when_a_line_is_missed.md and RESULT_when_a_line_is_missed.md (branch
first-principles).  NOT read: either of its scripts.

THE RULE, as its page has it: a miss is one note, not the first of its line, falling one place
nearer to the note before it, the next note sung true; a miss comes oftener in proportion to
the size of the move that is missed.  (Beside it: the rest of the line carried along.)
MY BUILD: for a line, the weighted sum over its misses of the change in each of the cost's four
numbers (dear pairs, height by place, steps, squares of steps).  A song's mark is the mark of
its A and of its B.  Twins: the 413 pairs alike in the whole cost (30 Dec).

FORECASTS (written 31 Dec 20:3x ET, before any run; C18's own figures in brackets):
  F1  the four numbers part at least 400 of the 413 pairs of twins [413].
  F2  the dear pairs alone part 80 to 120 [99].
  F3  two things alone, the sum of (each move x the next) and the size of the last move, part
      400 to 413 [406].
  F4  no miss of this kind adds a dear pair, on any of the 720 lines (proved on its page; I
      worked the proof through again by hand and it holds).
  F5  every line of the 101 that is not its own twin upside down and backwards is parted from
      that twin [96 of 96].
  F6  with the rest of the line carried along, 5 to 20 of the 413 [11].

RESULT (one run, 31 Dec 20:26 ET, at a0dfe489f, which is when the forecasts were written too;
all six held, and every figure of C18 comes out to the unit in a second hand):
  F1  the four numbers part 413 of 413, and make 505 kinds of the 505 songs.
  F2  dear pairs alone: 99.      F3  the two things: 406.
  F4  0 of the 3,600 misses on the 720 lines add a dear pair.
  F5  96 of the 96 lines that are not their own turned twin are parted from it (5 are their own).
  F6  carried along: 11.
What it says: C18 is CHECKED.  Its own reading of itself stands too: the cost reads the moves
one at a time and a miss reads them in twos; and everything hangs on the singer coming back
to the true note (11 of 413 if he does not).  It is of the line by itself, so a gate or a
weight, and it does not say which twin is the better.
"""
import itertools

N = 6
ORD = list(itertools.permutations(range(N)))
dear = lambda x: sum(1 for s in range(len(x)) for t in range(s + 1, len(x)) if x[s] < x[t])
place = lambda x: sum(t * h for t, h in enumerate(x))
steps = lambda x: sum(abs(b - a) for a, b in zip(x, x[1:]))
squares = lambda x: sum((b - a) ** 2 for a, b in zip(x, x[1:]))
COSTS = (dear, place, steps, squares)
line_key = lambda x: tuple(c(x) for c in COSTS)
join = lambda a, b: (abs(b[0] - a[-1]), (b[0] - a[-1]) ** 2)
cost_key = lambda a, b: (line_key(a), line_key(b), join(a, a), join(a, b), join(b, a))

def misses(x, carried=False):
    for i in range(1, len(x)):
        m = x[i] - x[i - 1]
        if m == 0: continue
        d = -1 if m > 0 else 1
        y = list(x)
        if carried:
            for j in range(i, len(x)): y[j] += d
        else: y[i] += d
        yield abs(m), tuple(y)

def mark(x, carried=False, which=COSTS):
    return tuple(sum(w * (c(y) - c(x)) for w, y in misses(x, carried)) for c in which)

def two_things(x):
    mv = [b - a for a, b in zip(x, x[1:])]
    return (sum(a * b for a, b in zip(mv, mv[1:])), abs(mv[-1]))

def main():
    A = [x for x in ORD if dear(x) == 1]; B = [x for x in ORD if dear(x) == 7]
    songs = [(a, b) for a in A for b in B]
    ck = {}
    for s in songs: ck.setdefault(cost_key(*s), []).append(s)
    twins = [(s, t) for v in ck.values() for s, t in itertools.combinations(v, 2)]
    def parted(f): return sum(1 for s, t in twins if (f(s[0]), f(s[1])) != (f(t[0]), f(t[1])))
    print(f"twin pairs {len(twins)}")
    print(f"F1 four numbers part {parted(mark)}; kinds of song {len({(mark(a), mark(b)) for a, b in songs})}")
    print(f"F2 dear pairs alone part {parted(lambda x: mark(x, which=(dear,)))}")
    print(f"F3 the two things part {parted(two_things)}")
    added = sum(1 for x in ORD for w, y in misses(x) if dear(y) > dear(x))
    print(f"F4 misses that add a dear pair, on all 720 lines: {added} of {sum(1 for x in ORD for _ in misses(x))}")
    turn = lambda x: tuple(N - 1 - h for h in reversed(x))
    own = [b for b in B if turn(b) == b]; rest = [b for b in B if turn(b) != b]
    print(f"F5 lines of the 101 not their own turned twin: {len(rest)} (their own: {len(own)}); parted from it: {sum(1 for b in rest if mark(b) != mark(turn(b)))}")
    print(f"F6 carried along: four numbers part {parted(lambda x: mark(x, carried=True))}")

if __name__ == "__main__":
    main()
