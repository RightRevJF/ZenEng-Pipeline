"""Judging research: step check of test songs' I8 (RHYME_FIT), made-up lines only (15 Dec 2026, 02:17 pass).

Runs test songs' committed i8_rhyme.py read-only from a worktree of origin/main (dc96f0be).
No song, no P1 record and no rated record is read.
"""
import itertools
import sys

sys.path.insert(0, "/home/claude/mainro/studies/invariance")
import i8_rhyme as I8  # noqa: E402

REG = [(0, 0, "major")]
# line endings (pitches), named by where they end in C major
OPEN3 = [60, 62, 64]        # ends on degree 3 (E), by a step up
HALF = [64, 62, 62]         # ends on degree 2 (D), repeated note (interval 0)
HALF_S = [64, 64, 62]       # ends on degree 2 (D), by a step down
FULL = [64, 62, 60]         # ends on the tonic, by a step down
FULL_UP = [57, 59, 60]      # ends on the tonic, by a step up (7 -> 1)
FRESH = [[60, 65, 69], [60, 64, 67], [62, 65, 71], [64, 67, 72], [60, 62, 65], [67, 69, 67]]


def song(lines, section=0):
    return I8._song(lines, section)


def fit(lines):
    return I8.rhyme_fit(song(lines), REG)


def fmt(r):
    v = r["RHYME_FIT"]
    return ("None" if v is None else f"{v:+.3f}") + f" (R {r['R']}, N {r['N']})"


out = []
p = out.append

I8.selftest()
p("0. i8_rhyme.selftest(): 5 of 5 reproduces")

# A. Direction: the period (antecedent ends open, consequent closes on the tonic)
p("\nA. Direction: a period against the same tune left unresolved")
xaxa = ["sky", "door", "sea", "more"]          # only lines 2 and 4 rhyme (door / more)
abab = ["night", "door", "light", "more"]
for name, words in (("XAXA", xaxa), ("ABAB", abab)):
    period = fit([(OPEN3, words[0]), (HALF, words[1]), (OPEN3, words[2]), (FULL, words[3])])
    unres = fit([(OPEN3, words[0]), (HALF, words[1]), (OPEN3, words[2]), (HALF, words[3])])
    p(f"   {name}: period (line 4 home on the tonic) {fmt(period)};  line 4 left on degree 2 {fmt(unres)}")

# B. Page step 4 against the code: a chorus with nothing but rhymes
p("\nB. A section with nothing but rhymes: page says no reading; the code pools it")
verse = [(OPEN3, "night"), (HALF, "door"), (OPEN3, "light"), (HALF, "more")]
chorus = [(FRESH[0], "fly"), (FRESH[1], "high"), (FRESH[2], "sky"), (FULL, "goodbye")]
two = song(verse, 0) + [dict(n, line=n["line"] + 10) for n in song(chorus, 1)]
p(f"   verse alone {fmt(fit(verse))};  chorus alone {fmt(fit(chorus))}")
p(f"   verse + chorus, as the code reads it {fmt(I8.rhyme_fit(two, REG))}  (page step 4 implies +1.000)")

# C. Scheme shape: the reachable range of RHYME_FIT over every cadence assignment of 4 lines
p("\nC. Scheme shape: range over all 15 ways four lines can share cadences")


def partitions(n):
    def rec(i, labels):
        if i == n:
            yield list(labels)
            return
        for k in range(max(labels, default=-1) + 2):
            yield from rec(i + 1, labels + [k])
    yield from rec(0, [])


schemes = {"ABAB": ["night", "door", "light", "more"], "AABB": ["night", "light", "door", "more"],
           "XAXA": ["sky", "door", "sea", "more"], "AAAX": ["night", "light", "bright", "door"],
           "ABBA": ["night", "door", "more", "light"]}
for s, words in schemes.items():
    vals = []
    for lab in partitions(4):
        r = fit([(FRESH[lab[i]], words[i]) for i in range(4)])
        if r["RHYME_FIT"] is not None:
            vals.append(r["RHYME_FIT"])
    perfect = max(vals)
    p(f"   {s}: min {min(vals):+.3f}, max {perfect:+.3f}; distinct values {len(set(round(v, 3) for v in vals))}")

# D. One changed last note (a P1-sized change), from the tune that pairs exactly the rhymes
p("\nD. One line's last note changed, from a tune that pairs exactly the rhymes")
for s, words, lab in (("ABAB", schemes["ABAB"], [0, 1, 0, 1]), ("AABB", schemes["AABB"], [0, 0, 1, 1]),
                      ("XAXA", schemes["XAXA"], [0, 1, 2, 1])):
    base = fit([(FRESH[lab[i]], words[i]) for i in range(4)])
    lab2 = lab[:3] + [5]
    ch = fit([(FRESH[lab2[i]], words[i]) for i in range(4)])
    p(f"   {s}: {fmt(base)} -> line 4 changed {fmt(ch)}")
ab8 = ["night", "door", "light", "more", "day", "fall", "way", "call"]
lab8 = [0, 1, 0, 1, 2, 3, 2, 3]
b8 = fit([(FRESH[lab8[i]], ab8[i]) for i in range(8)])
c8 = fit([(FRESH[(lab8[:7] + [5])[i]], ab8[i]) for i in range(8)])
p(f"   ABABCDCD (8 lines): {fmt(b8)} -> line 8 changed {fmt(c8)}")

# E. 'Same cadence' is exact: the same degree reached another way is a different cadence
p("\nE. Exact equality: the tonic reached by 2->1 and by 7->1; degree 2 by a repeat and by a step")
same = fit([(OPEN3, "sky"), (FULL, "door"), (OPEN3, "sea"), (FULL, "more")])
near = fit([(OPEN3, "sky"), (FULL, "door"), (OPEN3, "sea"), (FULL_UP, "more")])
p(f"   XAXA, lines 2 and 4 both 2->1 {fmt(same)};  line 4 7->1 instead {fmt(near)}")
h1 = fit([(OPEN3, "night"), (HALF, "door"), (OPEN3, "light"), (HALF, "more")])
h2 = fit([(OPEN3, "night"), (HALF, "door"), (OPEN3, "light"), (HALF_S, "more")])
p(f"   ABAB, D by repeat both times {fmt(h1)};  line 4's D by a step down {fmt(h2)}")
t = [dict(n, midi=n["midi"] + 5) for n in song([(OPEN3, "night"), (HALF, "door"), (OPEN3, "light"), (HALF, "more")])]
p(f"   transposed up 4th with its key {fmt(I8.rhyme_fit(t, [(0, 5, 'major')]))} (unchanged, as the page says)")

# F. Slant rhyme, as songs use it: time / mine read as no rhyme
p("\nF. Slant rhyme (time / mine; home / alone): CMUdict reads no rhyme")
p(f"   rhymes('time','mine') = {I8.rhymes('time', 'mine')}; rhymes('home','alone') = {I8.rhymes('home', 'alone')}")
words = ["sky", "time", "sea", "mine"]
matched = fit([(OPEN3, words[0]), (FULL, words[1]), (FRESH[2], words[2]), (FULL, words[3])])
broken = fit([(OPEN3, words[0]), (FULL, words[1]), (FRESH[2], words[2]), (HALF, words[3])])
p(f"   XAXA on a slant rhyme: tune pairs lines 2 and 4 {fmt(matched)};  tune breaks the pair {fmt(broken)}")
words = ["night", "time", "light", "mine"]
matched = fit([(OPEN3, words[0]), (FULL, words[1]), (OPEN3, words[2]), (FULL, words[3])])
broken = fit([(OPEN3, words[0]), (FULL, words[1]), (OPEN3, words[2]), (HALF, words[3])])
p(f"   ABAB with B slant: tune pairs 2 and 4 {fmt(matched)};  tune breaks the pair {fmt(broken)}")

text = "\n".join(out)
print(text)
with open(__file__.replace("i8_check.py", "i8_check_output.txt"), "w") as f:
    f.write(text + "\n")
