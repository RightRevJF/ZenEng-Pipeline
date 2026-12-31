"""Run-up counts for RULE_mark_grows's short songs (first principles 21:31). For the break, and for each look-back of w
steps, count the places in the whole song (heard as one string of notes) whose last w steps are the break's last w steps,
and how many of them go on as the break does. Then the same for the figure songs written in the amendment."""
def steps(s): return [s[i + 1] - s[i] for i in range(len(s) - 1)]
def runup(lines, bline):
    s = [x for l in lines for x in l]; d = steps(s)
    # the break is the last step of line bline (1-based); its run-up is the steps before it
    end = sum(len(l) for l in lines[:bline]) - 1          # index of the break's last note
    j = end - 1                                            # index in d of the break step
    rows = []
    for w in range(1, 9):
        ctx = tuple(d[j - w:j]) if j - w >= 0 else None
        if ctx is None: break
        hits = [i for i in range(w, len(d)) if tuple(d[i - w:i]) == ctx]
        same = sum(1 for i in hits if d[i] == d[j])
        rows.append((w, len(hits), same))
    return rows
SHORT = [[0,2,1,5,4,3],[1,3,2,3,2,1],[2,4,3,4,3,2],[3,5,4,3,2,1],[0,2,1,1,3,2],[2,4,3,2,4,5],[1,3,2,3,5,4],[2,4,3,2,1,0]]
FIG = [1, 3, 2, 4, 3]
LEADS = [[5, 4, 0], [2, 5, 0], [4, 1, 0], [3, 5, 0], [5, 2, 0], [1, 4, 0], [4, 4, 0], [2, 2, 0], [3, 1, 0]]  # every lead ends on 0, so the step into the figure is the same each time
FIG_BROKEN = [l + FIG + [2] for l in LEADS]; FIG_BROKEN[6] = LEADS[6] + FIG + [4]
FIG_KEPT = [l + FIG + [2] for l in LEADS]
import math
for name, L, b in (("short, broken (line 6)", SHORT, 6), ("figure, broken (line 7)", FIG_BROKEN, 7)):
    print(name)
    for w, n, same in runup(L, b):
        print(f"  {w} steps back: walk heard {n} times, goes the break's way {same}; left log2(n/same) = {math.log2(n/same):.2f}")
s = [x for l in FIG_KEPT for x in l]
print("figure, kept: occurrences of the figure", sum(1 for i in range(len(s) - 4) if s[i:i + 5] == FIG))
s = [x for l in FIG_BROKEN for x in l]
print("figure, broken: occurrences of the figure", sum(1 for i in range(len(s) - 4) if s[i:i + 5] == FIG))
for name, L in (("figure, broken", FIG_BROKEN), ("figure, kept", FIG_KEPT)):
    print(name, " | ".join(" ".join(map(str, l)) for l in L))
