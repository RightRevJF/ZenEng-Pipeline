"""Judging research's step check of test songs' I7 as mended (main at dc96f0be). Made-up lines only:
no song, no P1 record, no rated record is read. Imports i7_clock.py read-only from a worktree of
origin/main (path below, or the first argument)."""
import random
import statistics
import sys

SRC = sys.argv[1] if len(sys.argv) > 1 else "/home/claude/mainro/studies/invariance"
sys.path.insert(0, SRC)
import i7_clock as i7  # noqa: E402

i7.selftest()
L = lambda ons, li=0: [{"onset": o, "line": li} for o in ons]
LV = {"4/4": [1.0, 2.0], "3/4": [1.0], "6/8": [1.5]}


def ce(ons, metre="4/4", lines=None):
    notes = L(ons) if lines is None else [n for i, l in enumerate(lines) for n in L(l, i)]
    r = i7.song_ce_levels(notes, LV[metre])
    return round(r["CE"], 3), r["level"]


print("\nA. escaping the felt beat: 4/4, levels quarter and half")
straight = [0, 1, 2, 3, 4, 5, 6, 7]
offq = [0, 0.75, 1.25, 2, 2.75, 3.25, 4, 4.75, 5.25, 6, 6.75, 7.25]
print("  straight quarters", ce(straight))
print("  onsets on 1 and 3 only, everything else off the quarter grid", ce(offq),
      "| at the quarter level alone", round(i7.song_ce(L(offq), 1.0)["CE"], 3))
tres = [0, 1.5, 3, 4, 5.5, 7]
print("  tresillo (I7-c)", ce(tres))

print("\nB. the run unit is the line's smallest gap: one added eighth note")
for name, o in (("straight quarters", straight), ("one eighth added (3.5)", [0, 1, 2, 3, 3.5, 4, 5, 6, 7]),
                ("one eighth added (6.5)", [0, 1, 2, 3, 4, 5, 6, 6.5, 7]),
                ("one dotted rhythm (2, 2.5 -> 2, 2.75)", [0, 1, 2, 2.75, 3, 4, 5, 6, 7])):
    print(f"  {name:40s}", ce(o))
print("  two anticipations (I7-b)", ce([0, 1, 1.5, 3, 4, 5, 5.5, 7]),
      "| the same with one eighth added at 6.5", ce([0, 1, 1.5, 3, 4, 5, 5.5, 6.5, 7]))

print("\nC. where the line breaks, the rhythm unchanged (even quarters, 16 notes)")
q16 = list(range(16))
print("  one line of 16", ce(None, lines=[q16]))
print("  two lines of 8", ce(None, lines=[q16[:8], q16[8:]]))
print("  four lines of 4", ce(None, lines=[q16[i:i + 4] for i in range(0, 16, 4)]))

print("\nD. what CE reads: random made-up 4/4 lines, 2 bars on an eighth grid (seed 7, 2000 lines)")
rng = random.Random(7)
rows = []
for _ in range(2000):
    p = rng.uniform(0.25, 0.8)
    ons = [0.0] + [k / 2 for k in range(1, 16) if rng.random() < p]
    if len(ons) < 3:
        continue
    c, _lv = ce(ons)
    last = ons[-1]
    beats = [b for b in range(0, 8) if b <= last]
    empty = sum(1 for b in beats if b not in ons) / len(beats)
    offbeat = sum(1 for o in ons if o % 1) / len(ons)
    rows.append((c, empty, offbeat, len(ons)))


def r(x, y):
    mx, my = statistics.mean(x), statistics.mean(y)
    sx = sum((a - mx) ** 2 for a in x) ** .5
    sy = sum((b - my) ** 2 for b in y) ** .5
    return sum((a - mx) * (b - my) for a, b in zip(x, y)) / (sx * sy)


C = [x[0] for x in rows]
print(f"  n = {len(rows)}; r(CE, share of quarter beats with no onset) = {r(C, [x[1] for x in rows]):.3f}")
print(f"  r(CE, share of onsets off the beat) = {r(C, [x[2] for x in rows]):.3f}; r(CE, notes) = {r(C, [x[3] for x in rows]):.3f}")

print("\nE. held notes (an onset model)")
for name, o in (("straight quarters", straight), ("a note held three beats (2..5)", [0, 1, 2, 5, 6, 7]),
                ("the same held note split by one syllable at 3", [0, 1, 2, 3, 5, 6, 7]),
                ("a ballad line: half, half, whole, held", [0, 2, 4, 8]),
                ("the same with the whole note restruck at 6", [0, 2, 4, 6, 8])):
    print(f"  {name:48s}", ce(o))

print("\nF. one idea in three metres (levels: 4/4 quarter and half; 3/4 quarter; 6/8 dotted quarter)")
print("  one note a bar:  4/4", ce([0, 4, 8, 12]), " 3/4", ce([0, 3, 6, 9], "3/4"), " 6/8", ce([0, 3, 6, 9], "6/8"))
print("  long-short:      4/4 half+half", ce([0, 2, 4, 6, 8, 10]), " 3/4 half+quarter", ce([0, 2, 3, 5, 6, 8, 9], "3/4"),
      " 6/8 quarter+eighth", ce([0, 1, 1.5, 2.5, 3, 4, 4.5, 5.5, 6], "6/8"))
print("  even beats:      4/4 quarters", ce(straight), " 3/4 quarters", ce(list(range(9)), "3/4"),
      " 6/8 dotted quarters", ce([1.5 * k for k in range(6)], "6/8"))
print("  6/8 running eighths (12)", ce([k / 2 for k in range(12)], "6/8"),
      "| with one quarter among them", ce([0, .5, 1, 1.5, 2, 2.5, 3, 4, 4.5, 5, 5.5], "6/8"))

print("\nG. the direction: a family of lines, k anticipations (4/4)")
base = [0, 1, 2, 3, 4, 5, 6, 7]
for k in range(5):
    o = sorted(set([b - 0.5 if b in (2, 4, 6, 3)[:k] and b else b for b in base]))
    print(f"  k = {k}: onsets {o} CE {ce(o)}")

print("\nH. a probe of mend 1 (not I7's code): the run unit fixed at the eighth for every line, quarter level only")
_orig = i7.accents


def accents_fixed(onsets, u=0.5):
    n = len(onsets)
    ioi = [onsets[i + 1] - onsets[i] for i in range(n - 1)] + [float("inf")]
    acc = [False] * n
    i = 0
    while i < n:
        j = i
        while j < n - 1 and abs(ioi[j] - u) < 1e-6:
            j += 1
        size = j - i + 1
        if size == 1:
            acc[i] = True
        elif size == 2:
            acc[j] = True
        else:
            acc[i] = acc[j] = True
        i = j + 1
    return acc


i7.accents = accents_fixed
q = lambda o: round(i7.song_ce(L(o), 1.0)["CE"], 3)
for name, o in (("straight quarters", straight), ("one eighth added (3.5)", [0, 1, 2, 3, 3.5, 4, 5, 6, 7]),
                ("one anticipation", [0, 1, 1.5, 3, 4, 5, 6, 7]), ("two anticipations (I7-b)", [0, 1, 1.5, 3, 4, 5, 5.5, 7]),
                ("tresillo (I7-c)", tres), ("off the quarter grid but on 1 and 3", offq),
                ("a note held three beats", [0, 1, 2, 5, 6, 7])):
    print(f"  {name:40s} {q(o)}")
i7.accents = _orig
