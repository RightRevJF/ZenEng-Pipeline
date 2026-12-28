"""one_state_moved_round.py: why is a moved line heard almost as new?  (28 Dec; part B2 of the second reading: a line moved
two degrees cost 19.3 bits more than the same line as it was, against my forecast of 1.0 to 3.3.)

A diagnosis on my own reference, made after that result and with none of judging research's records opened.  The page's
second alphabet is steps: the differences between one place and the next, the places standing on a ladder 0 .. K - 1.
On seven pitch classes a line moved up two degrees can run off the top and come round at the bottom.  Its places are then
the same line moved, as classes, but its differences are not the same differences.

Counted: made-up lines of seven notes on seven classes, at one level, the cuts given.  The second unit is the first moved up
two degrees, round the top if need be.  What it costs beyond the same line as it was, by whether it went round.
No song is opened.  Nothing here is a forecast.
"""
import math, random
import one_state_changes2 as C2

C2.K = 7


def cost_second(first, second):
    return -math.log2(C2.chance_units([first, second]) / C2.chance_units([first]))


if __name__ == "__main__":
    rng = random.Random(20261228)
    stay, round_ = [], []
    for _ in range(4000):
        line = tuple(rng.randrange(7) for _ in range(7))
        if len(set(line)) < 3:
            continue
        moved = tuple((x + 2) % 7 for x in line)
        over = cost_second(line, moved) - cost_second(line, line)
        (round_ if max(line) >= 5 else stay).append(over)
    mid = lambda v: sorted(v)[len(v) // 2]
    print("A line of seven notes on seven classes, then the same line moved up two degrees.  Bits over the same line as it was:")
    print("   it stays on the ladder       %5d lines   middle %5.2f   (from %.2f to %.2f)" % (len(stay), mid(stay), min(stay), max(stay)))
    print("   it goes round the top        %5d lines   middle %5.2f   (from %.2f to %.2f)" % (len(round_), mid(round_), min(round_), max(round_)))
    print("   share of lines that go round: %.0f%%" % (100 * len(round_) / (len(round_) + len(stay))))
    new = 7 * (math.log2(7) + 1) + 1
    print("   a stranger of seven notes costs about %.1f bits; the same line as it was about %.1f" % (new, cost_second((0, 2, 4, 3, 1, 2, 0), (0, 2, 4, 3, 1, 2, 0))))
