"""A line of held notes under a tune, chosen by least cost (BUILD_8_the_line_underneath.md). Formulas window, 25 Dec 2026.

MADE-UP tunes only, by a stated rule and seed; it opens no song. No table of chords or of intervals.

The tune: eight lines, A B A C A B A D, each kind a stepwise walk of seven notes on the frame of BUILD_7, each kind
ending on a place of its own drawn by chance. Under each line one held note of the frame, an octave below.
The plain listener (four changes; no moves, no likeness in part) pays for both voices:
  the tune    a line heard for the first time pays for each note the least of its place and its ratio to the held note
              under it (plus its length); a line that returns is paid by its votes, as always
  the under-line   eight one-note lines, heard by the same listener; a new note costs log2 7 (a place of the frame)
  IN ALL = Paid(tune, given the under-line) + Paid(under-line)
The under-line is one note for each kind of line (7 * 7 * 7 * 7 = 2401 under-lines); the cheapest in all is taken.
Run: python3 bass_line_count.py
"""
import random, itertools, statistics as st
from math import log2
import plain_listener_check as P
import read_lines as RL
import held_note_under as H

PLAN = "ABACABAD"; KINDS = "ABCD"
def make(rng):
    ends = {k: rng.randrange(7) for k in KINDS}; K = {k: list(zip(H.walk(rng, ends[k]), [1, 1, 1, 1, 1, 1, 2])) for k in KINDS}
    return K, ends
def listen(bb, per_note, price=None):
    """Paid by the plain listener for lines bb (tuples of (place, length)); price: figure -> its price when new"""
    ps = [p for b in bb for p, _ in b]; old = P.price_new
    P.CH = RL.changes(min(ps), max(ps), False); P.PER_NOTE = per_note; P.PART = False; P.FAMILY = False
    if price: P.price_new = lambda x: price[x]
    try:
        L1, r1 = P.run(bb); return sum(a[0] for a in r1)
    finally:
        P.price_new = old; P.CH = (("e", P.E), ("t", P.T), ("b", P.Bk), ("tb", P.TB)); P.PER_NOTE = None
def tune_lines(K): return [tuple((d, float(r)) for d, r in K[c]) for c in PLAN]
def note_prices(K, u_of):
    """each kind's price when new, its notes said by place or by ratio to the held note under that kind (None: no held note)"""
    q = len({d for k in KINDS for d, _ in K[k]}); m = len({r for k in KINDS for _, r in K[k]}); out = {}
    for k in KINDS:
        tot = 0.0
        for d, r in K[k]:
            pl = log2(q)
            if u_of and u_of[k] is not None: pl = min(pl, H.one(H.pitch(d), H.FRAME[u_of[k]] / 2)[0])
            tot += pl + log2(m)
        out[tuple((d, float(r)) for d, r in K[k])] = tot
    return out, q, m
_under = {}
def under_paid(bs):
    """Paid for the under-line: eight one-note lines; only the pattern of equal and unequal notes and their places matter"""
    if bs not in _under: _under[bs] = listen([((b + 1, 8.0),) for b in bs], log2(7))
    return _under[bs]

if __name__ == "__main__":
    rng = random.Random(11); K, ends = make(rng); bb = tune_lines(K)
    pr0, q, m = note_prices(K, None); base = listen(bb, log2(q) + log2(m), pr0)
    print("-- one made-up tune (seed 11): kinds end on places %s; %d pitches; a place costs %.2f bits" % (ends, q, log2(q)))
    for k in KINDS: print("   %s: places %s" % (k, " ".join(str(d) for d, _ in K[k])))
    print("   the tune alone: %.2f bits" % base)
    sv = {k: [pr0[tuple((d, float(r)) for d, r in K[k])] - note_prices(K, {kk: (u if kk == k else None) for kk in KINDS})[0][tuple((d, float(r)) for d, r in K[k])] for u in range(7)] for k in KINDS}
    for k in KINDS: print("   saved on %s when new, by the held note under it (places 0 to 6): %s" % (k, " ".join("%.2f" % x for x in sv[k])))
    u = {k: max(range(7), key=lambda c: sv[k][c]) for k in KINDS}; bs = tuple(u[c] for c in PLAN)
    pr1, _, _ = note_prices(K, u); with_u = listen(bb, log2(q) + log2(m), pr1)
    print("   check that the saving adds: the tune under %s costs %.2f; alone less the four savings %.2f" % (u, with_u, base - sum(sv[k][u[k]] for k in KINDS)))
    print("   that under-line itself costs %.2f; one note held throughout costs %.2f" % (under_paid(bs), under_paid((0,) * 8)))
    allc = sorted((base - sum(sv[k][c[i]] for i, k in enumerate(KINDS)) + under_paid(tuple(dict(zip(KINDS, c))[x] for x in PLAN)), c) for c in itertools.product(range(7), repeat=4))
    one1 = min(x for x in allc if len(set(x[1])) == 1)
    print("   in all: no held note %.2f; a note chosen for each line alone %.2f; the cheapest single note (place %d) %.2f; the cheapest under-line %s %.2f" % (
          base, with_u + under_paid(bs), one1[1][0], one1[0], dict(zip(KINDS, allc[0][1])), allc[0][0]))
    b0 = allc[0][1]; print("   the cheapest under-line: saves %s on A, B, C, D; itself costs %.2f" % (" ".join("%.2f" % sv[k][b0[i]] for i, k in enumerate(KINDS)), under_paid(tuple(dict(zip(KINDS, b0))[x] for x in PLAN))))

    print("\n-- 120 made-up tunes: the cheapest under-line in all, against the cheapest single held note, against none")
    rows = []
    for s in range(120):
        r = random.Random(5000 + s); K, ends = make(r); bb = tune_lines(K); pr0, q, m = note_prices(K, None); base = listen(bb, log2(q) + log2(m), pr0)
        key = {k: tuple((d, float(rr)) for d, rr in K[k]) for k in KINDS}
        sv = {k: [pr0[key[k]] - note_prices(K, {kk: (u if kk == k else None) for kk in KINDS})[0][key[k]] for u in range(7)] for k in KINDS}
        best = None; best1 = None
        for combo in itertools.product(range(7), repeat=4):
            u = dict(zip(KINDS, combo)); bs = tuple(u[c] for c in PLAN); saved = sum(sv[k][u[k]] for k in KINDS); up = under_paid(bs); tot = base - saved + up
            if best is None or tot < best[0] - 1e-9: best = (tot, combo, saved, up)
            if len(set(combo)) == 1 and (best1 is None or tot < best1[0] - 1e-9): best1 = (tot, combo, saved, up)
        greedy = tuple(max(range(7), key=lambda c: sv[k][c]) for k in KINDS); gu = dict(zip(KINDS, greedy)); gtot = base - sum(sv[k][gu[k]] for k in KINDS) + under_paid(tuple(gu[c] for c in PLAN))
        msp = {k: max(sorted({d % 7 for d, _ in K[k]}), key=lambda c: sum(1 for d, _ in K[k] if d % 7 == c)) for k in KINDS}
        rows.append(dict(base=base, best=best, best1=best1, gtot=gtot, greedy=greedy, ends=ends, msp=msp, nd=len(set(best[1])), ndg=len(set(greedy))))
    md = st.median
    print("   the tune alone: median %.1f bits" % md([x["base"] for x in rows]))
    print("   one held note throughout, the cheapest: in all %.1f (it saves %.1f on the tune and costs %.1f itself)" % (md([x["best1"][0] for x in rows]), md([x["best1"][2] for x in rows]), md([x["best1"][3] for x in rows])))
    print("   the cheapest under-line: in all %.1f (it saves %.1f on the tune and costs %.1f itself)" % (md([x["best"][0] for x in rows]), md([x["best"][2] for x in rows]), md([x["best"][3] for x in rows])))
    print("   the under-line that saves most on each line taken alone: in all %.1f" % md([x["gtot"] for x in rows]))
    print("   in all, the cheapest under-line beats no held note in %d of 120, and beats one held note in %d of 120 (ties %d)" % (
          sum(1 for x in rows if x["best"][0] < x["base"] - 1e-9), sum(1 for x in rows if x["best"][0] < x["best1"][0] - 1e-9), sum(1 for x in rows if abs(x["best"][0] - x["best1"][0]) <= 1e-9)))
    for n in range(1, 5): print("   the cheapest under-line uses %d different note%s in %d tunes" % (n, "" if n == 1 else "s", sum(1 for x in rows if x["nd"] == n)))
    hit_e = sum(1 for x in rows for i, k in enumerate(KINDS) if x["best"][1][i] == x["ends"][k]); hit_b = sum(1 for x in rows for i, k in enumerate(KINDS) if H.fifth_below(x["ends"][k]) == x["best"][1][i])
    hit_m = sum(1 for x in rows for i, k in enumerate(KINDS) if x["best"][1][i] == x["msp"][k]); hit_A = sum(1 for x in rows for i, k in enumerate(KINDS) if x["best"][1][i] == x["best"][1][0])
    print("   of 480 lines' held notes in the cheapest under-lines: the line's own end place %d; one link back from it %d; the line's most-sounded place %d; the same note as under A %d" % (hit_e, hit_b, hit_m, hit_A))
    two = [x for x in rows if x["nd"] == 2]
    print("   where the cheapest under-line moves, in the %d tunes where it uses two notes: under B only %d; under C only %d; under D only %d; under two kinds %d" % (len(two),
          sum(1 for x in two if [x["best"][1][i] != x["best"][1][0] for i in range(4)] == [False, True, False, False]), sum(1 for x in two if [x["best"][1][i] != x["best"][1][0] for i in range(4)] == [False, False, True, False]),
          sum(1 for x in two if [x["best"][1][i] != x["best"][1][0] for i in range(4)] == [False, False, False, True]), sum(1 for x in two if sum(x["best"][1][i] != x["best"][1][0] for i in range(4)) >= 2)))
    alt = sum(1 for x in rows if x["best"][1][1] == x["best"][1][2] == x["best"][1][3] != x["best"][1][0])
    print("   the cheapest under-line is one note held in %d tunes; two notes turn about (one under every A, the other under B, C and D) in %d; anything else in %d" % (sum(1 for x in rows if x["nd"] == 1), alt, 120 - alt - sum(1 for x in rows if x["nd"] == 1)))
    print("   the under-line two notes turn about costs %.2f itself, against %.2f for one note held" % (under_paid((0, 4) * 4), under_paid((0,) * 8)))
    print("   the cost of the under-line by how many notes it uses (pattern A B A C A B A D): " + "; ".join("%s %.2f" % (nm, under_paid(tuple(dict(zip(KINDS, c))[k] for k in PLAN))) for nm, c in (("one note", (0, 0, 0, 0)), ("B differs", (0, 4, 0, 0)), ("C differs", (0, 0, 4, 0)), ("D differs", (0, 0, 0, 4)), ("B and C differ alike", (0, 4, 4, 0)), ("C and D differ alike", (0, 0, 4, 4)), ("B, C differ apart", (0, 4, 1, 0)), ("all four differ", (0, 4, 1, 5)))))
