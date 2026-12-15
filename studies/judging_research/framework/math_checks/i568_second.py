"""Judging research's second check of I5, I6 and I8 as mended (test songs 15 Dec 02:44, and 09:03 for I5 and I6).
Made-up lines and songs only; test songs' committed code read-only from a worktree of origin/main (3ad09708).
No song, no P1 record and no rated record is read.  Run: python3 i568_second.py"""
import itertools
import random
import sys

sys.path.insert(0, "/home/claude/mainro/studies/invariance")
import i5_share as I5   # noqa: E402
import i6_align as I6   # noqa: E402
import i8_rhyme as I8   # noqa: E402

REG = [(0, 0, "major")]
print("selftests:"); I5.selftest(); I6.selftest(); I8.selftest()

# ================================================================ I5
print("\nI5. 1. within the filter (the same multiset of tonal costs per line, words held), do CO, CO - E and nearness agree?")
words = "the reporter who the senator attacked admitted the error".split()
S = I5.syntactic_costs(words)
print("   S:", list(zip(words, S)))
rng = random.Random(1)
pcs = [0, 2, 4, 5, 7, 9, 11, 6, 1, 3, 8, 10]
agree = n = sq_dis = 0
for _ in range(2000):
    base = [60 + rng.choice(pcs) for _ in words]
    a, b = base[:], base[:]
    rng.shuffle(a); rng.shuffle(b)
    ra = I5.avoid(I5._line(words, a, 0), REG, [[0]])["per_line"][0]
    rb = I5.avoid(I5._line(words, b, 0), REG, [[0]])["per_line"][0]
    assert ra["T_multiset"] == rb["T_multiset"]
    if abs(ra["CO"] - rb["CO"]) < 1e-9:
        continue
    n += 1
    near = lambda r: (r["CO"] - r["CO_MIN"]) / (r["E"] - r["CO_MIN"]) if r["E"] > r["CO_MIN"] else 0.0
    agree += ((ra["CO"] < rb["CO"]) == (ra["CO"] - ra["E"] < rb["CO"] - rb["E"]) == (near(ra) < near(rb)))
    sq_dis += ((ra["CO"] < rb["CO"]) != (ra["CO_SQ"] < rb["CO_SQ"]))
print(f"   {n} untied pairs: CO, CO - E and nearness order alike in {agree}; CO_SQ orders {sq_dis} the other way ({sq_dis/n:.2f})")

print("\nI5. 2. the 18:17 and 02:17 faults (colour added on a cost-free word) meet the filter")
stable = [60, 64, 67, 60, 64, 67, 60, 64, 60]
for k, w in ((7, "the (3rd)"), (3, "the (2nd)"), (2, "who")):
    p = stable[:k] + [66] + stable[k + 1:]
    r0 = I5.avoid(I5._line(words, stable, 0), REG, [[0]])["per_line"][0]
    r1 = I5.avoid(I5._line(words, p, 0), REG, [[0]])["per_line"][0]
    print(f"   F# on {w:10s}: CO {r0['CO']:.3f} -> {r1['CO']:.3f}; same multiset: {r0['T_multiset'] == r1['T_multiset']}"
          f" (reported apart, not counted)")
# a move: F# from 'admitted' (costly) to 'the' (cost 0) keeps the multiset and lowers CO: kept side
v = stable[:6] + [66] + stable[7:]
d = v[:]; d[6], d[7] = v[7], v[6]          # a swap: 'admitted' takes 'the''s E, 'the' takes the F#
rv = I5.avoid(I5._line(words, v, 0), REG, [[0]])["per_line"][0]; rd = I5.avoid(I5._line(words, d, 0), REG, [[0]])["per_line"][0]
print(f"   F# moved from 'admitted' to 'the': same multiset {rv['T_multiset'] == rd['T_multiset']}; CO {rv['CO']:.3f} -> {rd['CO']:.3f} (lower kept)")

print("\nI5. 3. a word's inner notes are not read (T on the last syllable only)")
n2 = I5._line(words, stable, 0)
n2.insert(6, dict(n2[6], midi=66))            # 'admitted' sung over two notes, F# first, C last
r2 = I5.avoid(n2, REG, [[0]])["per_line"][0]; r0 = I5.avoid(I5._line(words, stable, 0), REG, [[0]])["per_line"][0]
print(f"   F# on the first note of 'admitted': CO {r0['CO']:.3f} -> {r2['CO']:.3f}; multiset same {r2['T_multiset'] == r0['T_multiset']}: a tie, no reading")

# ================================================================ I6
print("\nI6. last-note changes (a seam pair by the 02:44 mend): does ALIGN move the way the seam's own surprisal moves?")
DIA = [0, 2, 4, 5, 7, 9, 11]
def line(rng, n=8):
    p = [60 + rng.choice(DIA)]
    for _ in range(n - 1):
        i = DIA.index((p[-1] - 60) % 12); p.append(60 + DIA[max(0, min(6, i + rng.choice([-2, -1, 1, 2])))])
    return p
def song(seed, form=(0, 1, 0, 2, 0, 1, 0, 3) * 2):
    r = random.Random(seed); L = {f: line(r) for f in sorted(set(form))}; return [list(L[f]) for f in form]
def A(lines): return I6.align(I6._song(lines), REG)["ALIGN"]
def step(p, k):
    i = DIA.index((p - 60) % 12); j = i + k
    return None if j < 0 or j > 6 else 60 + DIA[j]
res = {"first": [0, 0], "last": [0, 0]}
for s in range(100):
    base = song(s); a0 = A(base); s0 = I6.surprisals(I6._song(base), REG)
    for li in range(1, len(base) - 1):
        for pos, name in ((0, "first"), (7, "last")):
            for st in (-1, 1):
                q = step(base[li][pos], st)
                if q is None: continue
                new = [list(x) for x in base]; new[li][pos] = q
                j = sum(len(x) for x in base[:li]) + pos + (1 if pos == 7 else 0)   # the seam transition: into a first note, out of a last note
                s1 = I6.surprisals(I6._song(new), REG); ds, da = s1[j] - s0[j], A(new) - a0
                if abs(da) < 0.005 or abs(ds) < 1e-9: continue
                res[name][0 if (ds > 0) == (da > 0) else 1] += 1
for k, (ag, di) in res.items():
    print(f"   {k:5s}-note changes: agree {ag}, opposite {di} ({ag/(ag+di):.2f} agree)")

# ================================================================ I8
print("\nI8. the closing line left out: a section of two periods (eight lines) keeps an inner close")
a_end = [60, 62, 64, 62]          # ends on degree 2 by a step down (a half close)
x_end = [64, 65, 67, 64]          # ends on degree 3 (an open line)
home = [64, 62, 60]               # ends on the tonic by a step down (a full close)
def sec(l4, l8):
    return I8._song([(x_end, "day"), (a_end, "night"), (x_end, "rain"), (l4, "light"),
                     (x_end, "road"), (a_end, "door"), (x_end, "home"), (l8, "more")])
p_per = I8.rhyme_fit(sec(home, home), REG); p_never = I8.rhyme_fit(sec(a_end, a_end), REG)
print(f"   XAXA XBXB, lines 4 and 8 home (two periods): {p_per['RHYME_FIT']}")
print(f"   the same, line 4 and 8 left on degree 2 (never home): {p_never['RHYME_FIT']}")
q_per = I8.rhyme_fit(I8._song([(x_end, "day"), (a_end, "night"), (x_end, "rain"), (home, "light")]) +
                     [dict(n, line=n["line"] + 4, section=1) for n in I8._song([(x_end, "road"), (a_end, "door"), (x_end, "home"), (home, "more")])], REG)
print(f"   the same eight lines as two four-line sections, periods: {q_per['RHYME_FIT']}")
print("   ABAB quatrain + closing line (5 lines), cadences ABAB:",
      I8.rhyme_fit(I8._song([(a_end, "night"), (x_end, "door"), (a_end, "light"), (x_end, "more"), (home, "day")]), REG)["RHYME_FIT"])
