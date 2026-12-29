"""Test songs, 29 Dec: deep reading's ask (11:33) to check A35 (i) and (ii) by my own count. CLAIMS, written
before running (made-up codes only; deep reading's script not opened):
(i) For parts from q = 2 kinds, L = 3 and 4, and every deadline g from 0 to L - 1: the largest set of right songs
    in which any one part put wrong is known for wrong by g parts after it (its prefix to min(i + g, L) is the
    prefix of no right song) has exactly q^(L - ceil(L/(g + 1))) songs.
(ii) For parts from 4 kinds, L = 4, and a listener of 2 states (half a part of room) with a fixed start, a rule
    for the next state, and a set of states that say 'right': the largest set it calls right in which no one
    part changed is still called right has at most 2^(L-1) = 8 songs, and 8 is reached. The crossing argument
    (two right songs with the same states at every gap can swap a part unheard) holds for a listener that
    decides its next state from its state and the part alone."""
import itertools
from math import ceil

def ok_i(code, q, L, g):
    prefixes = {}
    for c in code:
        for t in range(1, L + 1): prefixes.setdefault(t, set()).add(c[:t])
    for c in code:
        for i in range(L):
            for a in range(q):
                if a == c[i]: continue
                w = c[:i] + (a,) + c[i + 1:]
                t = min(i + 1 + g, L)
                if w[:t] in prefixes[t]: return False
    return True

for q, L in [(2, 3), (2, 4)]:
    words = list(itertools.product(range(q), repeat=L))
    for g in range(L):
        best = 0
        for mask in range(1, 1 << len(words)):
            if bin(mask).count("1") <= best: continue
            code = [words[j] for j in range(len(words)) if mask >> j & 1]
            if ok_i(code, q, L, g): best = len(code)
        print(f"(i) q={q} L={L} g={g}: largest {best}; law 1 says {q ** (L - ceil(L / (g + 1)))}")

q, L, S = 4, 4, 2
words = list(itertools.product(range(q), repeat=L))
best = 0
for fv in itertools.product(range(S), repeat=S * q):
    f = {(s, a): fv[s * q + a] for s in range(S) for a in range(q)}
    ends = {}
    for w in words:
        s = 0
        for a in w: s = f[(s, a)]
        ends[w] = s
    for acc in [{0}, {1}, {0, 1}]:
        lang = [w for w in words if ends[w] in acc]
        lset = set(lang)
        if any(w[:i] + (a,) + w[i + 1:] in lset for w in lang for i in range(L) for a in range(q) if a != w[i]): continue
        best = max(best, len(lang))
print(f"(ii) parts of 4 kinds, L=4, a listener of 2 states: largest right set with every one change heard: {best}; law 2 says at most {S ** (L - 1)}")
