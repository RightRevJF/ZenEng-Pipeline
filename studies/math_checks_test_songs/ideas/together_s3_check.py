"""Test songs, 29 Dec: deep reading's two asks (12:30). CLAIMS, written before running.
(A) WHAT_THEY_SAY_TOGETHER section 3, read as: a TURN is a line new to the song after the first line; the three
    things are (1) some line has come back before the turn, (2) the turn sounds past the half (its place t > n/2),
    (3) the last line has been heard before. Claim: no form of 1, 2 or 3 lines has all three; of the 15 forms of 4
    lines exactly A A B A and A A B B do; (also printed: 5 and 6 lines, which the page does not claim).
(B) A35 (ii) as deep reading settled it (12:31): with S = 2 states held while the song is right, and 'wrong' said
    at once (an absorbing third state that counts for nothing), parts of 4 kinds, L = 4: the largest right set in
    which every one change is heard is 2^(L-1) = 8, and no more. Searched over every such listener."""
import itertools

def forms(n):
    out = []
    def rec(f, m):
        if len(f) == n: out.append(tuple(f)); return
        for k in range(m + 1): rec(f + [k], m + 1 if k == m else m)
    rec([0], 1); return out

def ok(f):
    n = len(f)
    if f[-1] in f[:-1] and n > 1: last_known = True
    else: last_known = False
    for t in range(1, n):                       # 0-based place t, so the line is number t + 1
        if f[t] not in f[:t]:                   # a turn
            back_before = any(f[i] in f[:i] for i in range(1, t))
            past_half = (t + 1) > n / 2
            if back_before and past_half and last_known: return True
    return False

name = lambda f: " ".join("ABCDEFG"[x] for x in f)
for n in range(1, 7):
    good = [name(f) for f in forms(n) if ok(f)]
    print(f"(A) {n} lines, {len(forms(n))} forms: {len(good)} do all three" + (f": {', '.join(good)}" if n <= 5 else ""))

q, L = 4, 4
words = list(itertools.product(range(q), repeat=L)); best = 0; arg = None
for fv in itertools.product(range(3), repeat=2 * q):          # states 0, 1 while right; 2 = 'wrong', absorbing
    f = {(s, a): fv[s * q + a] for s in range(2) for a in range(q)}
    ends = {}
    for w in words:
        s = 0
        for a in w:
            s = 2 if s == 2 else f[(s, a)]
        ends[w] = s
    for acc in [{0}, {1}, {0, 1}]:
        lang = [w for w in words if ends[w] in acc]
        if len(lang) <= best: continue
        lset = set(lang)
        if any(w[:i] + (a,) + w[i + 1:] in lset for w in lang for i in range(L) for a in range(q) if a != w[i]): continue
        best = len(lang)
print(f"(B) two states while right plus an absorbing 'wrong', 4 kinds, L = 4: largest {best}; S^(L-1) = 8")
