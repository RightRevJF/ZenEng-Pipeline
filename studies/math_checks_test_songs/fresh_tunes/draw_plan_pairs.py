"""Draw the three lines of RULE_plan_pairs.md (rule written first) and check what the rule claims of them.
Six-note orders of heights 0..5, taken in sorted order: the first three that have dear count 7 (A40's twins, so the
same cost), end on 0 (finished), open on three different notes, and share no first two notes with another."""
import itertools
def dear(p): return sum(1 for i in range(6) for j in range(i + 1, 6) if p[j] > p[i])
picked = []
for p in itertools.permutations(range(6)):
    if dear(p) != 7 or p[-1] != 0: continue
    if any(p[0] == q[0] or p[:2] == q[:2] for q in picked): continue
    picked.append(p)
    if len(picked) == 3: break
A, B, C = picked
for n, l in zip("ABC", picked): print(n, " ".join(map(str, l)), "dear", dear(l))
SONGS = {"AABA": "AABA", "ABAA": "ABAA", "PLAN": "AABBCCABC", "ROUND": "ABCABCABC"}
for k, s in SONGS.items(): print(f"{k:6s} {s}  counts " + " ".join(f"{c}{s.count(c)}" for c in "ABC" if c in s))
print("AABA reversed is ABAA:", SONGS["AABA"][::-1] == SONGS["ABAA"])
print("PLAN reversed:", SONGS["PLAN"][::-1], "; ROUND reversed:", SONGS["ROUND"][::-1])
def first_gaps(s):  # for each line, how many lines pass before it comes back the first time
    return {c: s.index(c, s.index(c) + 1) - s.index(c) - 1 for c in sorted(set(s)) if s.count(c) > 1}
for k, s in SONGS.items(): print(f"{k:6s} lines between a line and its first return: {first_gaps(s)}")
