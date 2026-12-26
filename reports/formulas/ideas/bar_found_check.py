"""Counts for BUILD_3_the_bar_found.md: the plain listener is not told the bar and finds it.

Made-up tunes only; no song is opened. For each candidate bar length p (2, 3, 4, 5, 6, 8 notes) and each place the
first bar could begin, the plain listener of plain_listener_check.py reads the same notes carved that way, and the
carving that costs least is the bar it finds. Notes before the first whole bar are paid raw, 2 bits each.
Run: python3 bar_found_check.py     (about a minute)
"""
import random
from math import log2
from collections import Counter
import plain_listener_check as P

G = (1, 2, 4, 3); F = {"G": G, "T": P.T(G), "B": P.Bk(G), "R": P.TB(G)}
PS = (2, 3, 4, 5, 6, 8); H = [(p, phi) for p in PS for phi in range(p)]

def notes_of(s): return [x for c in s for x in F[c]]

def carve(notes, p, phi):
    """what the listener has paid after each note, if bars are p notes long and the first whole bar begins after phi notes"""
    P.FRESH = 2.0 * p
    body = notes[phi:]; bars = [tuple(body[i * p:(i + 1) * p]) for i in range(len(body) // p)]
    r1 = P.run(bars)[1] if bars else []
    P.FRESH = 8.0
    cum = [0.0]
    for n in range(1, len(notes) + 1):
        if n <= phi: cum.append(2.0 * n)
        else: cum.append(2.0 * phi + sum(a[0] for a in r1[:(n - phi) // p]) + 2.0 * ((n - phi) % p))
    return cum

def find(notes, theta=3.0):
    C = {h: carve(notes, *h) for h in H}; N = len(notes); order = sorted(H, key=lambda h: C[h][N])
    mix = -log2(sum(2.0 ** (-C[h][N]) for h in H) / len(H))
    commit = None
    for n in range(1, N + 1):
        o = sorted(H, key=lambda h: C[h][n])
        if C[o[1]][n] - C[o[0]][n] >= theta: commit = (n, o[0]); break
    return order, C, mix, commit

if __name__ == "__main__":
    print("%d carvings; mixing them can cost at most log2(%d) = %.2f bits" % (len(H), len(H), log2(len(H))))
    song = notes_of("GTGTBRGTBRBRGTGG")
    for name, notes in (("first song", song), ("second song", notes_of("GTGTBRGTGTTTBRGT")), ("loop", notes_of("G" * 16)),
                        ("first song after a 1-note pickup", [2] + song[:63]), ("first song after a 2-note pickup", [3, 4] + song[:62]),
                        ("first song after a 3-note pickup", [2, 4, 3] + song[:61])):
        o, C, mix, commit = find(notes); N = len(notes)
        best_p = {p: min(C[h][N] for h in H if h[0] == p) for p in PS}
        print("== %s" % name)
        print("   cheapest: bars of %d notes beginning after %d: %.2f bits; next: %s %.2f" % (o[0][0], o[0][1], C[o[0]][N], o[1], C[o[1]][N]))
        print("   best for each bar length: " + "  ".join("%d: %.1f" % (p, v) for p, v in best_p.items()))
        print("   not being told costs %.2f bits; commits (3 bits clear) at note %d to %s" % (mix - C[o[0]][N], commit[0], commit[1]))
    random.seed(7); res = Counter(); cost = []; gap = []
    for _ in range(150):
        notes = notes_of("G" + "".join(random.choice("GTBR") for _ in range(15)))
        o, C, mix, commit = find(notes); res[o[0]] += 1; cost.append(mix - C[o[0]][64])
        gap.append(min(C[h][64] for h in H if h not in ((4, 0), (2, 0))) - C[o[0]][64])
    print("150 tunes in any order: cheapest carving %s; not being told costs %.2f to %.2f bits; any carving off the grid is dearer by at least %.1f bits" % (
          dict(res), min(cost), max(cost), min(gap)))
