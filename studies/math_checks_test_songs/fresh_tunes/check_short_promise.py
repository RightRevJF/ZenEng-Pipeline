"""Count the keepings and breaks of 'a rise of two steps is followed by a step down' in RULE_mark_grows's short songs,
over the whole song (inside lines and across them)."""
def chk(L):
    s = [x for l in L for x in l]; k = b = 0; br = []
    for i in range(len(s) - 2):
        if s[i + 1] - s[i] == 2:
            if s[i + 2] - s[i + 1] == -1: k += 1
            else: b += 1; br.append(i // 6 + 1)
    return k, b, br
FIRST = [[0,2,1,5,4,3],[1,3,2,2,1,0],[2,4,3,4,3,2],[3,5,4,3,2,1],[0,2,1,1,3,2],[2,4,3,2,4,5],[1,3,2,3,5,4],[2,4,3,2,1,0]]
MENDED = [r[:] for r in FIRST]; MENDED[1] = [1,3,2,3,2,1]
KEPT = [r[:] for r in MENDED]; KEPT[5] = [2,4,3,1,3,2]
for name, L in (("as first written", FIRST), ("mended, broken", MENDED), ("mended, kept", KEPT)):
    k, b, br = chk(L); print(f"{name}: kept {k}, broken {b}, at lines {br}")
