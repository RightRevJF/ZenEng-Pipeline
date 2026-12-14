"""Judging research, 14 Dec 2026 (section C split by true key at the 10:17 pass's own recheck): check of I1's mended lock (the third as the evidence of mode),
test songs a3b2ee95. Made-up notes only; no song, no P1 record is read.
Run: python3 i1_lock_check.py <path to i1_frame.py at a3b2ee95 or later>"""
import importlib.util, itertools, random, sys

spec = importlib.util.spec_from_file_location("i1", sys.argv[1])
i1 = importlib.util.module_from_spec(spec); spec.loader.exec_module(i1)
KEYS, PROF, pear = i1.KEYS, i1.PROFILES, i1.pearson
NAMES = "C C# D Eb E F F# G Ab A Bb B".split()
kn = lambda k: NAMES[k[0]] + (" major" if k[1] == "major" else " minor")

def rs(h): return {k: pear(h, PROF[k]) for k in KEYS}
def hist(notes):
    h = [0.0] * 12
    for m, d in notes: h[m % 12] += d
    return h

print("A. the mend's own figures")
for pc in range(12):
    h = [0.0] * 12; h[pc] = 1
    r = rs(h); assert abs(r[(pc, "major")] - r[(pc, "minor")] - 0.00028) < 0.00002
print("  one pitch: major over its parallel minor by 0.00028 for all 12 pitch classes: holds")
best_maj, best_min = -9, -9
for w in [x / 100 for x in range(1, 100)]:
    h = [0.0] * 12; h[0] = w; h[7] = 1 - w
    r = rs(h)
    best_maj = max(best_maj, r[(0, "major")] - max(v for k, v in r.items() if k != (0, "major")))
    best_min = max(best_min, r[(0, "minor")] - max(v for k, v in r.items() if k != (0, "minor")))
print(f"  tonic and fifth, any weighting: major's best margin {best_maj:+.3f}, minor's best {best_min:+.3f}")

print("B. regions with no third of the declared tonic whose notes name another key outright")
cases = {
    "C C C C then F A x6 (the 02:17 case), declared C major": [(60, 1)] * 4 + [(65, 1), (69, 1)] * 6,
    "D F# A C# B D F# A, declared C major": [(m, 1) for m in (62, 66, 69, 73, 71, 74, 66, 69)],
    "G B D F G B D G, declared C major": [(m, 1) for m in (67, 71, 74, 77, 67, 71, 74, 79)],
    "F A C F A C Bb A, declared C major": [(m, 1) for m in (65, 69, 72, 77, 69, 72, 70, 69)],
}
for name, notes in cases.items():
    rd = i1.region_reading(notes, 0, "major")
    r = rs(hist(notes)); top = max(r, key=r.get)
    print(f"  {name}: UNDECIDED={rd['UNDECIDED']}, L={rd['L']}; at its end the notes' leading key is "
          f"{kn(top)} (r {r[top]:.3f}) against C major {r[(0,'major')]:.3f}, C minor {r[(0,'minor')]:.3f}")

print("C. how often 'no third' hides a region that names a key other than the declared one or its parallel")
rng = random.Random(14)
excused, third_less, total = 0, 0, 0
by_true = {"really C major": [0, 0], "really C minor": [0, 0], "really another key": [0, 0]}
for _ in range(2000):
    t, mode = rng.choice(KEYS)                      # the key the tune is really in (C major and C minor included)
    steps = [0, 2, 4, 5, 7, 9, 11] if mode == "major" else [0, 2, 3, 5, 7, 8, 10]
    pcs = [(t + s) % 12 for s in steps]
    notes = [(60 + rng.choice(pcs), rng.choice((1, 2))) for _ in range(8)]
    total += 1
    rd = i1.region_reading(notes, 0, "major")        # declared C major throughout
    if not rd["UNDECIDED"]: continue
    third_less += 1
    r = rs(hist(notes)); top = max(r, key=r.get)
    elsewhere = top not in ((0, "major"), (0, "minor"))
    excused += elsewhere
    g = ("really C major" if (t, mode) == (0, "major") else "really C minor" if (t, mode) == (0, "minor")
         else "really another key")
    by_true[g][0] += 1; by_true[g][1] += elsewhere
print(f"  {total} made-up 8-note regions in random keys, each declared C major: {third_less} sound no E or Eb "
      f"and are UNDECIDED; in {excused} of them a key other than C major or C minor leads at the end")
print("  by the key each region was really drawn from (third-less / another key leads): "
      + "; ".join(f"{g} {a} / {b}" for g, (a, b) in by_true.items()))

print("D. invariance of the mended lock")
base = [(60, 1), (67, 1), (64, 2), (65, 1), (62, 1), (60, 2)]
L0 = i1.region_reading(base, 0, "major")
for k in range(12):
    sh = [(m + k, d) for m, d in base]
    rd = i1.region_reading(sh, k, "major")
    assert rd["THIRD"] == L0["THIRD"] and rd["L"] == L0["L"]
    rd2 = i1.region_reading([(m, d * 3) for m, d in sh], k, "major")
    assert rd2["L"] == L0["L"]
print("  THIRD and L unchanged by shifting tune and key together (12 shifts) and by scaling durations: holds")

print("E. step 7's record under the mend:", i1.exchange_check())

print("F. the other side: regions drawn from C major itself that happen to sound no E")
rng = random.Random(15)
n_tl, other = 0, 0
for _ in range(2000):
    notes = [(60 + rng.choice([0, 2, 5, 7, 9, 11]), rng.choice((1, 2))) for _ in range(8)]
    r = rs(hist(notes)); top = max(r, key=r.get)
    n_tl += 1; other += top not in ((0, "major"), (0, "minor"))
print(f"  {n_tl} made-up 8-note regions from C major's scale without E: a key other than C major or C minor "
      f"leads at the end in {other}")

print("G. minor's best margin on tonic and fifth, by weighting of the tonic")
for w in (0.1, 0.3, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.99):
    h = [0.0] * 12; h[0] = w; h[7] = 1 - w; r = rs(h)
    print(f"  tonic share {w:.2f}: minor {r[(0,'minor')] - max(v for k, v in r.items() if k != (0,'minor')):+.4f}, "
          f"major {r[(0,'major')] - max(v for k, v in r.items() if k != (0,'major')):+.4f}")
