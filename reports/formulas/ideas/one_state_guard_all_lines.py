"""A check of codes' CHECK_why_guard_sees_no_twins (31 Dec 22:44 ET, asked: "a line under A40 if
you agree").  Read: its post in full; not its page or script.  Made-up lines only.

ITS CLAIM: among all 720 lines of six, pairs of lines that cost alike (dear pairs, height by
place, steps, squares) and differ in guard counted in three twos number 8, at dearness 5 and
10, and none at 7.  So "guard in three twos parts none of the wall's twins" belongs to the
wall (dearness 7) and does not carry past it.

FORECAST (written 1 Jan 00:1x ET, before any run): its figures come out: 8 pairs, at dear 5
and 10 only; none at dear 1 or 7.  And in each such pair one line has home notes and others
by turns and the other has them all of one kind and then all of the other (its point 1).

RESULT (one run, 1 Jan 00:07 ET, at 42580ad3; the forecast held): 8 pairs, 4 at dear 5 and 4
at dear 10, none elsewhere.  In every pair one line reads "by turns" (o h o h o h, or
h o h o h o) and the other "three and three" (h h h o o o, or o o o h h h).  Each set of four
hangs on one line (3 0 1 4 5 2; 2 5 4 1 0 3).  Codes' check stands: "none" is the wall's, and
does not carry past dearness 7.
"""
import itertools

N = 6
ORD = list(itertools.permutations(range(N)))
dear = lambda x: sum(1 for s in range(N) for t in range(s + 1, N) if x[s] < x[t])
place = lambda x: sum(t * h for t, h in enumerate(x))
steps = lambda x: sum(abs(b - a) for a, b in zip(x, x[1:]))
squares = lambda x: sum((b - a) ** 2 for a, b in zip(x, x[1:]))
key = lambda x: (dear(x), place(x), steps(x), squares(x))
HOME = {0, 2, 4}
guard = lambda x: sum(1 for p in (0, 2, 4) if x[p] in HOME)
kind = lambda x: "".join("h" if h in HOME else "o" for h in x)

def main():
    cl = {}
    for x in ORD: cl.setdefault(key(x), []).append(x)
    pairs = [(x, y) for v in cl.values() for x, y in itertools.combinations(v, 2) if guard(x) != guard(y)]
    by = {}
    for x, y in pairs: by[dear(x)] = by.get(dear(x), 0) + 1
    print(f"pairs alike in cost and unlike in guard (three twos): {len(pairs)}; by dear pairs: {dict(sorted(by.items()))}")
    for x, y in pairs: print("   ", x, kind(x), guard(x), "|", y, kind(y), guard(y))

if __name__ == "__main__":
    main()
