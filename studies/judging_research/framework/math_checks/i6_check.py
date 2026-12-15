"""Judging research's step check of I6 as narrowed (15 Dec 2026, 02:17 pass). Made-up songs only.

Runs test songs' committed i6_align.py read-only from a worktree of origin/main (dc96f0be).
No song, no P1 record and no rated record is read.  Run: python3 i6_check.py
"""
import random
import sys

sys.path.insert(0, "/home/claude/mainro/studies/invariance")
import i6_align as m  # noqa: E402

REG = [(0, 0, "major")]
DIA = [0, 2, 4, 5, 7, 9, 11]
TIE = 0.005  # the page's tie line


def line(rng, n=8, start=None, end=None):
    p = [60 + (rng.choice(DIA) if start is None else start)]
    for _ in range(n - 1):
        i = DIA.index((p[-1] - 60) % 12)
        p.append(60 + DIA[max(0, min(6, i + rng.choice([-2, -1, 1, 2]))) ])
    if end is not None:
        p[-1] = 60 + end
    return p


def song(seed, form=(0, 1, 0, 2, 0, 1, 0, 3) * 2):
    rng = random.Random(seed)
    L = {f: line(rng) for f in sorted(set(form))}
    return [list(L[f]) for f in form]


def A(lines):
    return m.align(m._song(lines), REG)["ALIGN"]


def dia_step(p, k):
    i = DIA.index((p - 60) % 12)
    j = i + k
    return None if j < 0 or j > 6 else 60 + DIA[j]


print("0. selftest:")
m.selftest()

# ---- 1. one-note changes at one occurrence: does ALIGN move, and does it move only near a line seam?
print("\n1. one-note changes (one diatonic step up or down, at one occurrence), 100 made-up 16-line songs")
cls = {"first note of a line": [], "last note of a line": [], "inside a line": []}
for s in range(100):
    base = song(s)
    a0 = A(base)
    for li, ln in enumerate(base):
        for k, p in enumerate(ln):
            for st in (-1, 1):
                q = dia_step(p, st)
                if q is None:
                    continue
                new = [list(x) for x in base]
                new[li][k] = q
                d = A(new) - a0
                c = "first note of a line" if k == 0 else "last note of a line" if k == len(ln) - 1 else "inside a line"
                cls[c].append(d)
for c, ds in cls.items():
    moved = sum(abs(d) >= TIE for d in ds) / len(ds)
    print(f"  {c:22s} n={len(ds):5d}  moved >= {TIE}: {moved:.2f}  mean |d| {sum(abs(d) for d in ds)/len(ds):.4f}"
          f"  max |d| {max(abs(d) for d in ds):.3f}")

# ---- 2. does a change at a seam move ALIGN the way the seam's own surprisal moves?
print("\n2. first-note changes: sign of the seam's own surprisal change against the sign of ALIGN's change")
agree = disagree = 0
for s in range(100):
    base = song(s)
    a0 = A(base)
    s0 = m.surprisals(m._song(base), REG)
    for li in range(1, len(base)):
        for st in (-1, 1):
            q = dia_step(base[li][0], st)
            if q is None:
                continue
            new = [list(x) for x in base]
            new[li][0] = q
            j = sum(len(x) for x in base[:li])
            s1 = m.surprisals(m._song(new), REG)
            ds, da = s1[j] - s0[j], A(new) - a0
            if abs(da) < TIE or abs(ds) < 1e-9:
                continue
            if (ds > 0) == (da > 0):
                agree += 1
            else:
                disagree += 1
print(f"  seam made more surprising and ALIGN rose (or both fell): {agree}; opposite: {disagree}"
      f"  ({agree/(agree+disagree):.2f} agree)")

# ---- 3. an extra syllable sung on a repeated pitch inside a line (a word choice, nothing at a seam)
print("\n3. one note split in two at the same pitch, inside a line (one occurrence)")
ds = []
for s in range(100):
    base = song(s)
    a0 = A(base)
    for li in range(len(base)):
        for k in range(1, 7):
            new = [list(x) for x in base]
            new[li].insert(k, new[li][k])
            ds.append(A(new) - a0)
print(f"  n={len(ds)}  moved >= {TIE}: {sum(abs(d)>=TIE for d in ds)/len(ds):.2f}"
      f"  ALIGN fell: {sum(d<=-TIE for d in ds)/len(ds):.2f}  rose: {sum(d>=TIE for d in ds)/len(ds):.2f}"
      f"  mean d {sum(ds)/len(ds):+.4f}")

# ---- 4. a fixed seam formula against free line starts (the same interiors)
print("\n4. every line ends on the tonic; next line starts on the 5th (a fixed formula) or on a free degree")
fx, fr = [], []
for s in range(200):
    rng = random.Random(1000 + s)
    interiors = {f: line(rng, 6) for f in range(4)}
    form = (0, 1, 0, 2, 0, 1, 0, 3) * 2
    starts = {f: rng.choice([d for d in DIA if d != 7]) for f in range(4)}
    fixed = [[60 + 7] + interiors[f] + [60] for f in form]
    free = [[60 + starts[f]] + interiors[f] + [60] for f in form]
    fx.append(A(fixed)); fr.append(A(free))
print(f"  fixed formula mean ALIGN {sum(fx)/len(fx):.3f}; free starts {sum(fr)/len(fr):.3f};"
      f" fixed below free in {sum(a<b for a,b in zip(fx,fr))/len(fx):.2f} of 200")

# ---- 5. what the quantity cannot see: rests and lengths at a seam
print("\n5. a breath or a held last note at the seam: ALIGN takes midi and line only, so any such pair reads d = 0 (a tie)")
a = [{"midi": n["midi"], "line": n["line"], "dur": 1} for n in m._song(song(0))]
b = [dict(n, dur=(4 if i % 8 == 7 else 1)) for i, n in enumerate(a)]
print(f"  same notes, every line's last note held 4x: d = {m.align(b, REG)['ALIGN'] - m.align(a, REG)['ALIGN']:+.3f}")

# ---- 6. the changed line repeated: P1's place set in a line the song repeats (all occurrences)
print("\n6. one-note change applied to every occurrence of the line (a choice in the line's design)")
cls2 = {"seam note": [], "inside": []}
for s in range(100):
    base = song(s)
    form = (0, 1, 0, 2, 0, 1, 0, 3) * 2
    a0 = A(base)
    for f in range(4):
        li0 = form.index(f)
        for k in range(8):
            for st in (-1, 1):
                q = dia_step(base[li0][k], st)
                if q is None:
                    continue
                new = [list(x) for x in base]
                for li, g in enumerate(form):
                    if g == f:
                        new[li][k] = q
                cls2["seam note" if k in (0, 7) else "inside"].append(A(new) - a0)
for c, ds in cls2.items():
    print(f"  {c:10s} n={len(ds):5d}  moved >= {TIE}: {sum(abs(d)>=TIE for d in ds)/len(ds):.2f}"
          f"  mean |d| {sum(abs(d) for d in ds)/len(ds):.4f}")
