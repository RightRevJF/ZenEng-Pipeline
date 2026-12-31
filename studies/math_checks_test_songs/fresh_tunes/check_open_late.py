"""Check every property RULE_open_late.md claims of its lines (rule written first). Six heights 0..5, five notes a line.
The tie (codes' page 2, its own made-up IF): the settling line S ends on a note the first line L1 used."""
L1 = [3, 0, 1, 3, 1]
S  = [5, 4, 2, 3, 1]
X  = [[2, 3, 5, 4, 2], [4, 5, 3, 2, 4], [1, 0, 2, 4, 5], [3, 5, 4, 1, 2], [0, 2, 3, 5, 4], [5, 4, 2, 0, 2]]
LATE = [L1] + X + [S]
ONCE = [L1, S] + X
used = set(L1)
print("L1 uses", sorted(used), "=", len(used), "of 6")
print("S ends on", S[-1], "in L1's notes:", S[-1] in used, "; S's last two notes match L1's:", S[-2:] == L1[-2:])
print("every X ends outside L1's notes:", all(x[-1] not in used for x in X), [x[-1] for x in X])
print("no X ends as L1 does (last two notes):", all(x[-2:] != L1[-2:] for x in X))
brk, keep = S[:-1] + [2], S[:-1] + [0]
print("break probe ends", brk[-1], "(in L1's notes:", brk[-1] in used, ") step", abs(brk[-1] - S[-1]))
print("keep probe ends", keep[-1], "(in L1's notes:", keep[-1] in used, ") step", abs(keep[-1] - S[-1]))
for name, song in (("LATE", LATE), ("ONCE", ONCE)):
    j = song.index(S) + 1
    print(f"{name}: S is line {j} of {len(song)}; joins the range stays open: {j - 1}; song ends on {song[-1][-1]} (in L1's notes: {song[-1][-1] in used})")
    print("   " + " | ".join(" ".join(map(str, l)) for l in song))
print("same eight lines in both:", sorted(map(tuple, LATE)) == sorted(map(tuple, ONCE)), "; all lines different:", len(set(map(tuple, LATE))) == 8)
