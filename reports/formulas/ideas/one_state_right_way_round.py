"""one_state_right_way_round.py: when is a line cheaper to sing than the same line backwards, for EVERY body?
(28 Dec; for the maintainer's ask of 19:11, my twin "backwards", and deep reading's A23, "please try to break this".)

A23 breaks the backward twin by cost: a voice pays to be high, on a breath that runs down, and pays more for height the
lower the breath.  That is a cost, not an impossibility, and the three things A23 says a body CANNOT do (a phrase longer
than a breath, a range wider than the voice, a step faster than the throat) are the same for a line and its reverse.
So in the gate a tune and the tune backwards still pass or fail together.  What can be said for certain is a comparison.

SETTING.  A line of n notes on one breath.  Singing height h when the breath has run down to stage s costs c(h, s), and
all that is assumed of c is A23's own: the extra cost of a higher note is no less at a later stage (increasing
differences).  The line's cost is the sum over its notes.  Backwards, note i's height is sung at stage n + 1 - i.

THEOREM.  Pair each note with its mirror, and count the pairs from the two ends inward.  The line costs no more than
its reverse FOR EVERY SUCH c if and only if, for every height a and every J, among the outer J pairs there are at least
as many with the early note above a and the late note not, as with the late note above a and the early note not.
PROOF.  The cost of a line less the cost of its reverse is linear in c.  The parts of c that depend on height alone or
on stage alone cancel, since both lines have the same heights and the same stages.  What is left of any c with
increasing differences is a sum, with weights at or above nothing, of corner costs [h > a][s > b].  For one corner the
difference is (pairs that straddle b with the late note above a and the early not) less (the same with early and late
exchanged), and the pairs that straddle b are the outer J for some J.  So the condition is that every corner's
difference is at or below nothing, which is the statement.
COROLLARY.  A line in which every early note is at least as high as its mirror costs no more than its reverse for every
body.  A line that only falls is such a line.  A line that only rises is dearer than its reverse for every body.

THE COUNT (could fail): every line of six notes on five heights.  (1) For lines that meet the condition, 300 random
costs with increasing differences, never a case where the reverse is cheaper.  (2) For lines that do not, a corner cost
under which the reverse IS cheaper is found each time.  (3) How many lines are the right way round for every body, how
many the wrong way round, and how many depend on the body.
No song is opened.
"""
import itertools, random

N, HEIGHTS = 6, 5


def corner_diff(line, a, J):
    """cost(line) - cost(reverse) under the corner cost [h > a][stage > J]: the outer J pairs straddle it."""
    d = 0
    for j in range(J):
        early, late = line[j], line[N - 1 - j]
        d += (late > a and not early > a) - (early > a and not late > a)
    return d


def right_way(line):
    return all(corner_diff(line, a, J) <= 0 for a in range(HEIGHTS) for J in range(1, N // 2 + 1))


def random_cost(rng):
    """A cost with increasing differences: separable parts and a pile of weighted corners."""
    f = sorted(rng.random() * 3 for _ in range(HEIGHTS)); g = [rng.random() * 3 for _ in range(N)]
    mu = [[rng.random() ** 3 for _ in range(N)] for _ in range(HEIGHTS)]
    def c(h, s):
        return f[h] + g[s] + sum(mu[a][b] for a in range(h) for b in range(s))
    return c


def cost(line, c):
    return sum(c(h, s) for s, h in enumerate(line))


if __name__ == "__main__":
    rng = random.Random(20261228)
    costs = [random_cost(rng) for _ in range(300)]
    table = [[[c(h, s) for s in range(N)] for h in range(HEIGHTS)] for c in costs]
    right = wrong = both = depends = bad1 = bad2 = 0
    for line in itertools.product(range(HEIGHTS), repeat=N):
        rev = line[::-1]
        r, w = right_way(line), right_way(rev)
        if r and w: both += 1
        elif r: right += 1
        elif w: wrong += 1
        else: depends += 1
        if r:
            for t in table:
                if sum(t[h][s] for s, h in enumerate(line)) > sum(t[h][s] for s, h in enumerate(rev)) + 1e-9:
                    bad1 += 1; break
        else:
            if not any(corner_diff(line, a, J) > 0 for a in range(HEIGHTS) for J in range(1, N // 2 + 1)):
                bad2 += 1
    total = HEIGHTS ** N
    print("Every line of %d notes on %d heights: %d lines." % (N, HEIGHTS, total))
    print("   (1) lines that meet the condition and were dearer than their reverse under one of 300 random bodies: %d" % bad1)
    print("   (2) lines that do not meet it and for which no corner cost makes the reverse cheaper: %d" % bad2)
    print("   (3) the right way round for every body: %d (%.0f%%)" % (right, 100 * right / total))
    print("       the wrong way round for every body: %d (%.0f%%)" % (wrong, 100 * wrong / total))
    print("       the same either way (each note as high as its mirror): %d (%.0f%%)" % (both, 100 * both / total))
    print("       it depends on the body: %d (%.0f%%)" % (depends, 100 * depends / total))
    for name, line in (("only falls", (4, 3, 3, 2, 1, 0)), ("only rises", (0, 1, 2, 3, 3, 4)), ("an arch, the top early, ending low", (2, 4, 3, 2, 1, 0)),
                       ("an arch, the top late", (0, 1, 2, 3, 4, 2)), ("a valley", (3, 1, 0, 0, 2, 4)), ("high at both ends", (4, 1, 0, 0, 1, 3))):
        r, w = right_way(line), right_way(line[::-1])
        print("   %-36s %s   %s" % (name, " ".join(map(str, line)), "right for every body" if r and not w else "wrong for every body" if w and not r else "the same" if r and w else "depends on the body"))
