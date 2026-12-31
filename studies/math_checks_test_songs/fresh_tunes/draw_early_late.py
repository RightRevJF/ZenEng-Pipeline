"""Write and check the two songs of RULE_early_late.md (rule written first). Lines are those of RULE_mark_grows's figure
song: lead notes ending on 0, then the figure 1 3 2 4 3, then one more note, 2 (the usual way) or 4 (the odd way).
EARLY: the odd way at line 2 of 9. LATE: the odd way at line 8 of 9. Counted: keepings, breaks, and how far back the
break's walk matches the kept ones."""
FIG = [1, 3, 2, 4, 3]
LEADS = [[5, 4, 0], [2, 5, 0], [4, 1, 0], [3, 5, 0], [5, 2, 0], [1, 4, 0], [4, 4, 0], [2, 2, 0], [3, 1, 0]]
def song(odd_line): return [l + FIG + ([4] if i + 1 == odd_line else [2]) for i, l in enumerate(LEADS)]
def count(L):
    s = [x for l in L for x in l]; k = b = 0
    for i in range(len(s) - 5):
        if s[i:i + 5] == FIG: k, b = (k + 1, b) if s[i + 5] == 2 else (k, b + 1)
    return k, b
def back(L, odd_line):
    s = [x for l in L for x in l]; d = [s[i + 1] - s[i] for i in range(len(s) - 1)]
    j = sum(len(l) for l in L[:odd_line]) - 2; out = []
    for w in range(1, 8):
        ctx = tuple(d[j - w:j]); hits = [i for i in range(w, len(d)) if tuple(d[i - w:i]) == ctx]
        out.append((w, len(hits), sum(1 for i in hits if d[i] == d[j])))
    return out
for name, n in (("EARLY", 2), ("LATE", 8)):
    L = song(n); k, b = count(L)
    print(f"{name}: odd way at line {n}; figure kept {k}, broken {b}")
    print("   " + " | ".join(" ".join(map(str, l)) for l in L))
    print("   steps back (w, walk heard, goes the odd way):", back(L, n))
