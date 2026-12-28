"""one_state_expect_news.py: does "how often to expect something new" have to be told?  (28 Dec; for the question the
maintainer put at 16:20: what do the four stated facts about listeners already decide?)

Every statement of ours in bits is made under some law for what a listener expects before it hears.  The four facts
(what is taken as the same; how much can be carried; what the song is for; where in the song one is) do not name one.
The part of that law our listener uses at every unit is the chance that the next unit is NEW.  The page tells it:
1 over N + 1 after N units.  This asks what it costs to be told nothing and learn the chance from the song itself.

KNOWN (Krichevsky and Trofimov 1981, as I recall it and without re-reading): for a yes-or-no that comes at some constant
rate nobody tells you, the rule "yeses so far and a half, over all so far and one" costs at most half of log2 n bits and
one more than the best constant rate chosen with the whole string known.  And no rule can do better than about half of
log2 n for every rate.

COUNTED here, exactly: for songs of n lines, the first always new, every pattern of new-and-met for n up to 16 and the
extreme patterns beyond: the cost in bits beyond the best constant rate in hindsight, for
   told     the page's rule: new at 1 over N + 1
   half     a constant one half, told
   learned  news so far and a half, over lines so far and one
WRITTEN BEFORE THE COUNT: "learned" is never worse than half of log2 n and one bit, whatever the song.  "told" is worse
than that on any song that is more than half new, and on a song of eight lines that is all new it costs over 12 bits.
No song is opened.  Only which lines are new and which are met; which old line returns is priced alike by all three.

THE COUNT, added after it (the forecast above is left as written).  "learned" is never worse than half of log2 n and
one: 2.26 bits at eight lines, 3.82 at sixty-four, the same for a loop and for a song that is all new.  HELD.
"told" on eight lines all new: 15.30 bits.  HELD.  But "told is worse on any song more than half new" FAILED: with five
lines of eight new, the news coming first, told is 0.69 over and learned 1.78.  It is worse from six of eight upward.
"""
import math, itertools


def best_fixed(pattern):
    n, k = len(pattern), sum(pattern)
    if k in (0, n):
        return 0.0
    th = k / n
    return -(k * math.log2(th) + (n - k) * math.log2(1 - th))


def told(pattern):
    c = 0.0
    for t, new in enumerate(pattern, 1):          # t = units heard before this one (the first line is not in the pattern)
        c += -math.log2(1 / (t + 1) if new else t / (t + 1))
    return c


def half(pattern):
    return float(len(pattern))


def learned(pattern):
    c, news = 0.0, 0
    for t, new in enumerate(pattern):
        p = (news + 0.5) / (t + 1)
        c += -math.log2(p if new else 1 - p)
        news += new
    return c


if __name__ == "__main__":
    print("Bits beyond the best constant rate chosen in hindsight.  n lines, the first new; the rest new (1) or met (0).\n")
    print("   %4s  %10s  | %25s | %25s | %25s" % ("n", "½log2n+1", "told: worst / all new / loop", "half: worst / all new / loop", "learned: worst / all new / loop"))
    for n in (8, 12, 16, 32, 64):
        m = n - 1
        if n <= 16:
            pats = list(itertools.product((0, 1), repeat=m))
        else:
            pats = [tuple([1] * k + [0] * (m - k)) for k in range(m + 1)] + [tuple([0] * (m - k) + [1] * k) for k in range(m + 1)]
        row = []
        for rule in (told, half, learned):
            worst = max(rule(p) - best_fixed(p) for p in pats)
            row.append("%7.2f / %7.2f / %5.2f" % (worst, rule((1,) * m) - 0.0, rule((0,) * m) - 0.0))
        print("   %4d  %10.2f  | %25s | %25s | %25s" % (n, 0.5 * math.log2(m) + 1, row[0], row[1], row[2]))
    print("\nEight lines, by how many of the last seven are new (the news placed first), bits beyond the best constant rate:")
    for k in range(8):
        p = tuple([1] * k + [0] * (7 - k))
        print("   %d new: told %6.2f   half %6.2f   learned %5.2f" % (k + 1, told(p) - best_fixed(p), half(p) - best_fixed(p), learned(p) - best_fixed(p)))
