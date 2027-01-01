"""Second turn: where may the tune change when two lines differ in one word? Made-up hearers only; no song opened.
Forecasts: FORECAST_second_turn.md, pushed before this was run. Exact sums over who notices what; random a, b with a fixed seed."""
import random
from itertools import product
from fractions import Fraction as F

def found(word, notes, a, b, lean=F(1, 2), alert=0):
    """word: place of the changed word. notes: places of changed notes. He notices each change or not; takes one noticed place as the point.
    lean: the chance he takes the note's place when he has one word-place and one note-place to choose from (two places only).
    alert: a noticed note anywhere lifts his chance with the word from a to a + alert*(1 - a)."""
    tot = 0
    for ns in product((0, 1), repeat=len(notes)):
        pn = 1
        for x in ns: pn *= b if x else 1 - b
        a_ = a + alert * (1 - a) if any(ns) else a
        for w in (0, 1):
            p = pn * (a_ if w else 1 - a_)
            seen = {word} if w else set()
            seen |= {n for n, x in zip(notes, ns) if x}
            if word not in seen: continue
            if len(seen) == 1: tot += p
            elif len(seen) == 2 and lean != F(1, 2): tot += p * (1 - lean)
            else: tot += p / len(seen) if not isinstance(p, F) else p * F(1, len(seen))
    return tot

h = F(1, 2)
print("F1, exact, a and b in tenths:", all(
    found(0, [0], a, b) == a + b - a * b and found(0, [], a, b) == a and found(0, [3], a, b) == a * (1 - b / 2)
    for a in [F(i, 10) for i in range(1, 11)] for b in [F(i, 10) for i in range(1, 11)]))
R = random.Random(20270101); bad = 0; ratios = []
for _ in range(10000):
    a, b = R.uniform(.01, 1), R.uniform(.01, 1)
    on, same, off = found(0, [0], a, b), found(0, [], a, b), found(0, [3], a, b)
    bad += not (on >= same - 1e-12 and same >= off - 1e-12); ratios.append(on / off)
print("F2, order broken in", bad, "of 10,000")
print("F3, a = b:", {str(a): str(found(0, [0], a, a) / found(0, [3], a, a)) for a in (F(1, 10), h, F(9, 10), F(1))}, " unequal: from %.3f to %.1f" % (min(ratios), max(ratios)))
print("    below 2 when the word is the easier to notice:", found(0, [0], .9, .3) / found(0, [3], .9, .3), " above 2 when the note is:", found(0, [0], .3, .9) / found(0, [3], .3, .9))
print("F4, a = b = 1/2, a new tune of eight places:", float(found(0, list(range(8)), h, h)), " same tune:", .5)
print("    idle notes elsewhere 0..7:", [round(float(found(0, list(range(1, k + 1)), h, h)), 3) for k in range(8)])
print("    the same for a keen hearer (0.9):", [round(found(0, list(range(1, k + 1)), .9, .9), 3) for k in range(8)])
win = [(a, b, c) for a in [i / 50 for i in range(1, 51)] for b in [i / 50 for i in range(1, 51)] for c in (.25, .5, .75, 1)
       if found(0, [3], a, b, alert=c) > found(0, [], a, b) + 1e-12]
print("F5, sat up by a note: elsewhere beats the same tune in", len(win), "of", 50 * 50 * 4, "; largest a among them", max(w[0] for w in win))
on_ok = all(found(0, [0], a, b, alert=c) >= found(0, [3], a, b, alert=c) - 1e-12 for a in [i / 50 for i in range(1, 51)] for b in [i / 50 for i in range(1, 51)] for c in (.25, .5, .75, 1))
print("    and on the word is never below elsewhere, sat up or not:", on_ok)
print("F6, a = b = 0.7, share of times he takes the note's place 1/2, 1/4, 1/10, 0:", [round(found(0, [3], .7, .7, lean=l), 3) for l in (.5, .25, .1, 0)], " same tune 0.7, on the word", round(found(0, [0], .7, .7), 2))
