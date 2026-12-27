"""one_state_closure_load.py: the present's load after each line, on made-up line patterns (the maintainer's item 5 of 27 Dec 04:10).
A letter is a line.  No song is opened and no generator.  NOT ON THE PAGE: it goes to the maintainer under the four conditions of 26 Dec 21:03.
The page's own listener, one level up: a phrase is a unit of lines; a line met for the first time costs log2 K + 1 bits (K = 16),
a phrase met before count/(N+1).  Read after each line, at its own time: OPEN (the open phrase's lines that no stored phrase
explains, averaged over the readings), PENDING (the entropy of the readings), and their sum, the present's load.
With the bound, as ruled on 27 Dec 07:03 (test songs' definitions): a reading whose own open phrase holds over 17 bits is given up;
the entropy of the readings is not in the bound's load.  (The first run of this script, at formulas 37ea18b6, used my own two
definitions, which were overruled; its no-bound rows are unchanged, and its bound rows are replaced by these.)"""
import sys, math
import one_calculation as C, one_state_walk as W
KK = 16; C.K = KK; W.K = KK; W.P_END = W.P_IN = 0.5
PER = math.log2(KK) + 1
def parts(tune, g):
    t = len(g); units, start = [], 0
    for i in range(t - 1):
        if g[i]: units.append(tuple(tune[start:i + 1])); start = i + 1
    return units, tuple(tune[start:t])
def open_avg(tune, g):               # the page's OPEN: nothing open if the unit ends here, or a stored unit begins this way
    units, u = parts(tune, g)
    if g[-1]: return 0.0
    return 0.0 if any(len(x) > len(u) and x[:len(u)] == u for x in set(units)) else len(u) * PER
def open_dear(tune, g):              # for the bound: the lines of the open phrase, as they must be held (explained ones are not)
    units, u = parts(tune, g)
    if any(len(x) >= len(u) and x[:len(u)] == u for x in set(units)): return 0.0
    return len(u) * PER
def H(ws):
    z = sum(ws); return -sum((w / z) * math.log2(w / z) for w in ws if w > 0)
LOG_N = False      # True: the fifth object's bound with the pipe off (test songs, 27 Dec 11:32): the dearest Open + log2 N <= C_hold,
                   # N the readings held; the least probable reading is given up first.


def run(pat, CH=None):
    tune = [ord(c) - 65 for c in pat]; longs = [0] * len(tune); held = None; out = []
    for t in range(1, len(tune) + 1):
        Wt = W.weights(tune, longs, t)
        cand = {g: w for g, w in Wt.items() if held is None or g[:-1] in held}
        if CH is not None:
            # the sum as ruled on 27 Dec 07:03: only a reading whose own open load is over the bound is given up; no H in the load
            cand = {g: w for g, w in cand.items() if open_dear(tune[:t], g) <= CH}
            if LOG_N:
                order = sorted(cand, key=cand.get)
                while len(cand) > 1 and max(open_dear(tune[:t], g) for g in cand) + math.log2(len(cand)) > CH:
                    cand.pop(order.pop(0))
        z = sum(cand.values())
        o = sum(w / z * open_avg(tune[:t], g) for g, w in cand.items()); p = H(list(cand.values()))
        best = max(cand, key=cand.get); units, u = parts(tune[:t], best)
        txt = ' | '.join(''.join(chr(65 + x) for x in un) for un in units + [u]) + (' |' if best[-1] else ' ..')
        out.append((o, p, o + p, txt, cand[best] / z)); held = set(cand)
    return out
def show(pat, CH=None):
    r = run(pat, CH)
    print('%-9s load after each line: %s   fall at the last line %+.2f   best reading at the end: %s (%.2f)' % (
        ' '.join(pat), ' '.join('%5.2f' % x[2] for x in r), r[-2][2] - r[-1][2], r[-1][3], r[-1][4]))
    return r
print('NO BOUND (a new line costs %.1f bits)' % PER)
for pat in ('ABCA', 'ABCB', 'ABCC', 'ABCD', 'AAAA'): show(pat)
print('  open and pending apart, A B C A:', ' '.join('%.2f+%.2f' % (x[0], x[1]) for x in run('ABCA')))
print('  open and pending apart, A B C D:', ' '.join('%.2f+%.2f' % (x[0], x[1]) for x in run('ABCD')))
print('\nBOUND 17 bits')
for pat in ('ABCA', 'ABCB', 'ABCC', 'ABCD', 'AAAA'): show(pat, 17.0)
print('\nthe return comes later (bound 17, then none)')
for pat in ('ABCDA', 'ABCDEA', 'ABCDEFA', 'ABCDEFG'): show(pat, 17.0)
for pat in ('ABCDEA', 'ABCDEFA', 'ABCDEFG'): show(pat)
print('\ntwo phrases that each close on their opening, then on (bound 17)')
for pat in ('ABCADEFD', 'ABCDEFGH', 'ABACDC'): show(pat, 17.0)
LOG_N = True
print('\nTHE FIFTH OBJECT, PIPE OFF: the dearest Open + log2 N <= 17, least probable given up (test songs\' R3, read once)')
for pat in ('ABCA', 'ABCB', 'ABCC', 'ABCD', 'AAAA', 'ABCDA', 'ABCDEA', 'ABCDEFG', 'ABACA'): show(pat, 17.0)
