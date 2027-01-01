"""Check every property RULE_high_low_3.md claims of its lines (rule written first). Steps from home (0), negatives below.
The Muse's rule (ESSAY_what_this_song_alone_would_do): in each line the highest note stands immediately before the lowest."""
import math
L = {1: [0, 1, 0, 2, 3, -2, -1, 0],                 # the essay's four lines, as its words give them
     2: [1, 2, 1, 0, 1, 2, 4, -2, 0, 1, 0],
     3: [0, -1, 0, 1, 0, 1, 2, 3, -2, 0],
     4: [2, 1, 0, 1, 0, 1, 2, 3, 4, -1, 0, 1, 0],
     5: [0, 1, 0, 2, -1, 0, 1, 0],                  # learning progress's two narrow lines (19:58), in place of mine
     6: [1, 0, 1, 0, 2, -1, 0],
     8: [1, 2, 0, 1, 3, 4, -1, 0]}
L7_BREAK = [0, 1, 2, 0, 1, -1, 0]                    # learning progress's narrow seventh, broken
L7_KEEP = [0, 1, 0, 1, 2, -1, 0]                     # and kept: the same notes
def ext(l):
    hi, lo = max(l), min(l)
    return hi, lo, l.count(hi) == 1 and l.count(lo) == 1
def keeps(l):
    hi, lo, ok = ext(l)
    return ok and l.index(lo) == l.index(hi) + 1
def norule(l):                                       # the TOP swapped with the note before it: top, x, bottom
    l = l[:]; i = l.index(max(l)); l[i], l[i - 1] = l[i - 1], l[i]; return l
for k in sorted(L): print(f"line {k}: {' '.join(map(str, L[k]))}; top {max(L[k])}, bottom {min(L[k])}, untied {ext(L[k])[2]}, keeps {keeps(L[k])}")
for n, l in (("7 BREAK", L7_BREAK), ("7 KEEP", L7_KEEP)): print(f"line {n}: {' '.join(map(str, l))}; untied {ext(l)[2]}, keeps {keeps(l)}")
print("line 7 twins: same notes", sorted(L7_BREAK) == sorted(L7_KEEP), "; same first and last", (L7_BREAK[0], L7_BREAK[-1]) == (L7_KEEP[0], L7_KEEP[-1]))
songs = {"RULE+BREAK": [L[i] for i in range(1, 7)] + [L7_BREAK, L[8]], "RULE+KEEP": [L[i] for i in range(1, 7)] + [L7_KEEP, L[8]]}
songs["NORULE+BREAK"] = [norule(L[i]) for i in range(1, 7)] + [L7_BREAK, L[8]]
songs["NORULE+KEEP"] = [norule(L[i]) for i in range(1, 7)] + [L7_KEEP, L[8]]
for k, s in songs.items(): print(f"{k:13s} lines 1-6 keeping: {sum(keeps(l) for l in s[:6])}/6; all eight: {sum(keeps(l) for l in s)}/8")
for i in range(1, 7): print(f"  no-rule line {i}: {' '.join(map(str, norule(L[i])))}; same notes {sorted(norule(L[i])) == sorted(L[i])}; keeps {keeps(norule(L[i]))}")
exp = sum(1 / len(l) for l in songs["RULE+BREAK"])
print(f"by chance, shuffling each line's notes, a line keeps with chance 1/(its length): expected {exp:.2f} of 8")
print("every line ends on home:", all(l[-1] == 0 for s in songs.values() for l in s))
print("no-rule lines keep first and last notes:", all(norule(L[i])[0] == L[i][0] and norule(L[i])[-1] == L[i][-1] for i in range(1, 7)))
print("no-rule lines keep top and bottom untied:", all(ext(norule(L[i]))[2] for i in range(1, 7)))

def widest_drop(l): return max(a - b for a, b in zip(l, l[1:]))
for k, s_ in songs.items(): print(f"{k:13s} widest drop by line: {[widest_drop(l) for l in s_]}; lines with a drop of 5 or more: {sum(widest_drop(l) >= 5 for l in s_)}")
print("line 7 widest drop: BREAK", widest_drop(L7_BREAK), "KEEP", widest_drop(L7_KEEP), "; either 5 or more:", widest_drop(L7_BREAK) >= 5 or widest_drop(L7_KEEP) >= 5)
print("lines 5 and 6 keep the rule with no drop of 5 or more:", all(keeps(L[i]) and widest_drop(L[i]) < 5 for i in (5, 6)))
