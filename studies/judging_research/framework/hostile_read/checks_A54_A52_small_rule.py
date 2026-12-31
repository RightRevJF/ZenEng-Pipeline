"""Judging research, 31 Dec 2026, 18:17 pass: hostile reading of A54, A52 and THE_SMALL_RULE_A_SONG_KEEPS
(first-principles branch, reports/first_principles/A52_A54_AS_THEY_STAND.md, CANDIDATE_14, CANDIDATE_16,
THE_SMALL_RULE_A_SONG_KEEPS.md, small_rule.py, small_rule_2.py). Made-up lines and made-up chances only; no song opened.
Run: python3 checks_A54_A52_small_rule.py > checks_A54_A52_small_rule.out.txt
"""
import itertools, math, random, collections
from math import comb, log2

# ---------------------------------------------------------------- A54
def kt(a, b):
    q = 1.0
    for i in range(a): q *= (i + .5) / (i + 1)
    for j in range(b): q *= (j + .5) / (a + j + 1)
    return q
def taught_counts(sT, sF, fT, fF):          # reason short/full x sign echo/not ; A54's number (first principles' taught())
    return log2(kt(sT, sF) * kt(fT, fF) / kt(sT + fT, sF + fF))
def counts(echo, stop):                    # echo: J bools; stop: J stops ('S'/'F') of lines 1..J
    c = collections.Counter(zip(stop, echo))
    return c['S', True], c['S', False], c['F', True], c['F', False]
def taught(echo, stop): return taught_counts(*counts(echo, stop))
def taught_T(echo, stop):                  # the same tie read the other way: the sign as the reason, the stop as its sign
    sT, sF, fT, fF = counts(echo, stop)
    return log2(kt(sT, fT) * kt(sF, fF) / kt(sT + sF, fT + fF))

print('== A54 (1): a song that keeps its word every time: taught = log2 C(J, k)?')
worst = 0
for J in range(1, 16):
    for k in range(J + 1):
        worst = max(worst, abs(taught_counts(k, 0, 0, J - k) - log2(comb(J, k))))
print(f'   all J <= 15, all k: largest gap {worst:.1e}   (Q and A four times: J=7, k=4: {log2(35):.3f})')

def rgs(n):                                 # openings up to relabelling (restricted growth strings)
    def go(p, m):
        if len(p) == n: yield tuple(p); return
        for v in range(m + 2): yield from go(p + [v], max(m, v))
    yield from go([0], 0)
R = list(rgs(8))
stops = list(itertools.product('SF', repeat=8))
print(f'\n== A54 (2): all songs of eight lines (opening up to relabelling x stop): {len(R)} x {len(stops)} = {len(R) * len(stops)}')
T = {}
for e in itertools.product((True, False), repeat=7):
    for s in itertools.product('SF', repeat=7): T[e, s] = taught(e, s)
vals = collections.Counter(); top = []; best = max(T.values())
n_all_distinct = 0; n_top_distinct = 0; rep_all = 0; rep_top = 0
rounds4 = 0; per4 = 0; usage = collections.Counter()
for o in R:
    e = tuple(o[i + 1] == o[i] for i in range(7))
    for s in stops:
        t = T[e, s[:7]]
        lines = list(zip(o, s)); nd = len(set(lines))
        is_top = abs(t - best) < 1e-9
        n_all_distinct += nd == 8
        if is_top:
            top.append((o, s)); n_top_distinct += nd == 8
            rounds4 += (nd == 4 and lines[4:] == lines[:4]); per4 += (lines[4:] == lines[:4])
            usage['short then echo' if all((s[i] == 'S') == e[i] for i in range(7)) else 'full then echo'] += 1
N = len(R) * len(stops)
print(f'   top {best:.3f} bits; songs at the top {len(top)} (one in {N / len(top):.1f}); songs that go round every four lines {per4}, of which with four different lines {rounds4}; no line twice {n_top_distinct}; usage {dict(usage)}')
print(f'   base rate of "no line twice": all songs {n_all_distinct / N:.4f}; the top {n_top_distinct / len(top):.4f}  (the top leans to repeated lines by a factor {(n_all_distinct / N) / (n_top_distinct / len(top)):.1f})')
def row(o, s): return T[tuple(o[i + 1] == o[i] for i in range(7)), tuple(s[:7])]
print('   rows: loop', round(row([0] * 8, 'S' * 8), 2), '| one Q and A over and over', round(row([0] * 8, 'SF' * 4), 2),
      '| four Q and A, all beginning differently', round(row([0, 0, 1, 1, 2, 2, 3, 3], 'SF' * 4), 2),
      '| two, then the same two again', round(row([0, 0, 1, 1, 0, 0, 1, 1], 'SF' * 4), 2))

print('\n== A54 (3): noise. (a) Signs drawn as the untied hearer expects: mean of the ratio, every stop pattern of 7 joins')
mx = 0
for s in itertools.product('SF', repeat=7):
    tot = 0.0
    for e in itertools.product((True, False), repeat=7):
        m = sum(e); pu = kt(m, 7 - m)
        tot += pu * 2 ** T[e, s]   # pu is the untied hearer's chance of this one sequence
    mx = max(mx, abs(tot - 1))
print(f'   largest |mean - 1| over all 128 stop patterns: {mx:.1e}  -> Markov: P(taught >= t) <= 2^-t exactly')
print('   (b) signs by a fixed chance theta of their own, stops fair coins: mean ratio and share >= 5 bits (bound 2^-5 = 31 in 1000)')
for th in (0.1, 0.2, 0.3, 0.5):
    mean = 0.0; tail = 0.0
    for s in itertools.product('SF', repeat=7):
        for e in itertools.product((True, False), repeat=7):
            m = sum(e); p = th ** m * (1 - th) ** (7 - m) / 128
            mean += p * 2 ** T[e, s]; tail += p * (T[e, s] >= 5 - 1e-9)
    print(f'     theta {th}: mean {mean:.3f}; P(>= 5 bits) {1000 * tail:.1f} in 1000')
print('   (c) the look-elsewhere price: if he may be listening for M ties, a top song (5.13 bits) by noise has chance at most M/35:')
for M in (1, 2, 5, 13, 30): print(f'     M = {M:2d}: <= {min(1, M / 35):.3f}')

print('\n== A54 (4): read the other way round (the sign as the reason for the stop). Same number?')
d = [abs(T[k] - taught_T(*k)) for k in T]
kept = [k for k in T if all((k[1][i] == 'S') == k[0][i] for i in range(7)) or all((k[1][i] == 'F') == k[0][i] for i in range(7))]
print(f'   songs whose rule is kept at every join: largest gap {max(abs(T[k] - taught_T(*k)) for k in kept):.1e} ({len(kept)} patterns)')
print(f'   all 16,384 patterns: largest gap {max(d):.2f} bits, mean {sum(d) / len(d):.3f}; same sign {sum((T[k] > 0) == (taught_T(*k) > 0) for k in T) / len(T):.3f}')

print('\n== the small rule, section 2: the uneven song against plain habits that never look at the stop (not priced)')
song = '0 2 4 3|0 2 4 1|0 2 4 5 3 1|5 4 2 1 2 0|1 3 5 4 2 3|4 2 1 2|4 2 1 5|4 2 1 3 1 0'.split('|')
L = [l.split() for l in song]
st = ['S' if len(x) < 6 else 'F' for x in L]; ec = [L[i + 1][:3] == L[i][:3] for i in range(7)]
def kt_seq(seq):                           # KT probability of a 0/1 sequence
    a = b = 0; q = 1.0
    for x in seq:
        q *= ((a if x else b) + .5) / (a + b + 1); a += x; b += 1 - x
    return q
def p_tied(ec, st):
    return kt_seq([e for e, s in zip(ec, st) if s == 'S']) * kt_seq([e for e, s in zip(ec, st) if s == 'F'])
def p_markov(ec):
    return .5 * kt_seq([ec[i] for i in range(1, 7) if ec[i - 1]]) * kt_seq([ec[i] for i in range(1, 7) if not ec[i - 1]])
def p_turns(ec):
    return kt_seq(ec[0::2]) * kt_seq(ec[1::2])
print('   signs', ''.join('E' if x else '.' for x in ec), 'stops', ''.join(st[:7]))
print(f'   against one even coin (A54):          {log2(p_tied(ec, st) / kt_seq(ec)):.2f}')
print(f'   against "echoes come in runs":        {log2(p_tied(ec, st) / p_markov(ec)):.2f}')
print(f'   against "every other join" (turns):   {log2(p_tied(ec, st) / p_turns(ec)):.2f}')
print(f'   the same tie read the other way (a like opening is the reason the last line stopped short): {taught_T(ec, st[:7]):.2f}')

print('\n== the small rule, section 4: pieces at the worst moment, when an opening takes o notes to know')
def worst(L, r, m, o):
    # first principles' worst() (small_rule_2.py) for the line's places 1..L-2 and the gap; then the next line's first o-1 places,
    # where (one who is finding out) still holds the last opening to compare, the reason, and the line asks m of him.
    inside = [1 + m + (1 if r <= t else 0) for t in range(1, L - 1)]
    gap = [2]
    nxt = [1 + 1 + m for t in range(1, o)]          # last opening (until the echo is decided) + the reason + what the new line asks
    return max(inside + gap + nxt)
for o in (1, 2, 3):
    print(f'   o = {o}:', {m: [worst(6, r, m, o) for r in range(1, 6)] for m in (1, 2)}, ' (lists: reason at place 1..5 of a six-note line; last = reason last)')

# ---------------------------------------------------------------- A52
print('\n== A52 (1): candidate 14 section 3, rebuilt (slip .8, line .15, song .05; e .01; a line owns one 3 in 100 alone, half under the song\'s way)')
def hearer(songs_obs, prior, e, a, b, e_drop=None, W=1):
    """songs_obs: dict line -> list of soundings (True = strange note). Accounts: slip (no line owns; each sounding strange with
    chance e/W of being THIS note... W=1 is the page), line (each line owns with chance a), song (each owns with chance b).
    An owning line sounds it with chance 1 - e_drop (page: e_drop = e). Returns P(account), P(new line has it), how strange the first."""
    ed = e if e_drop is None else e_drop; es = e / W
    def line_lik(obs, own):
        q = 1.0
        for x in obs: q *= ((1 - ed) if x else ed) if own else (es if x else 1 - es)
        return q
    def acc_lik(rate, obs_all):
        q = 1.0
        for obs in obs_all.values(): q *= rate * line_lik(obs, True) + (1 - rate) * line_lik(obs, False)
        return q
    rates = {'slip': 0.0, 'line': a, 'song': b}
    post = {k: prior[k] * acc_lik(rates[k], songs_obs) for k in rates}; Z = sum(post.values()); post = {k: v / Z for k, v in post.items()}
    new = sum(post[k] * (rates[k] * (1 - ed) + (1 - rates[k]) * es) for k in rates)
    return post, new
prior = {'slip': .8, 'line': .15, 'song': .05}
cases = {'once  A Bx C   ': {'A': [0], 'B': [1], 'C': [0]},
         'return A Bx C Bx': {'A': [0], 'B': [1, 1], 'C': [0]},
         'drop  A Bx C B  ': {'A': [0], 'B': [1, 0], 'C': [0]},
         'other A Bx C Dx ': {'A': [0], 'B': [1], 'C': [0], 'D': [1]}}
for name, obs in cases.items():
    p, new = hearer(obs, prior, .01, .03, .5)
    print(f'   {name}: meant {1 - p["slip"]:.2f}  song\'s way {p["song"]:.2f}  next new line has it {new:.2f}')

print('\n== A52 (2): 20,000 made-up hearers (accounts Dirichlet(1,1,1); e < a < b drawn uniform and sorted; e < 0.5)')
rng = random.Random(52)
c = collections.Counter(); n = 0; n_e10 = 0; c_e10 = 0
for _ in range(20000):
    w = [rng.expovariate(1) for _ in range(3)]; pr = dict(zip(('slip', 'line', 'song'), [x / sum(w) for x in w]))
    e, a, b = sorted(rng.uniform(0, 1) for _ in range(3))
    if e >= .5: continue
    n += 1
    R2 = {k: hearer(v, pr, e, a, b) for k, v in cases.items()}
    sl = {k: R2[k][0]['slip'] for k in R2}; nw = {k: R2[k][1] for k in R2}
    ks = list(cases)
    c['slip: drop > once > other > return'] += sl[ks[2]] > sl[ks[0]] > sl[ks[3]] > sl[ks[1]]
    c['next: return > once > drop'] += nw[ks[1]] > nw[ks[0]] > nw[ks[2]]
    c['next: other > return'] += nw[ks[3]] > nw[ks[1]]
    if e < .1: n_e10 += 1; c_e10 += nw[ks[3]] > nw[ks[1]]
print(f'   hearers kept {n}:', {k: round(v / n, 3) for k, v in c.items()}, f'| other > return with e < 0.1: {c_e10 / max(n_e10, 1):.3f}')

print('\n== A52 (3): the drop, when a singer smooths an owned strange note more often than he slips into one (e .01, the page\'s priors)')
for ed in (.01, .1, .3, .5, .9):
    p0, _ = hearer(cases['once  A Bx C   '], prior, .01, .03, .5, e_drop=ed)
    p1, _ = hearer(cases['drop  A Bx C B  '], prior, .01, .03, .5, e_drop=ed)
    print(f'   smoothed {ed:.2f}: meant once {1 - p0["slip"]:.2f}, after the drop {1 - p1["slip"]:.2f}  (drop worse than once: {1 - p1["slip"] < 1 - p0["slip"]})')
print('   proof: the drop lowers "meant" iff e_drop < 1 - e_slip (an owned note smoothed less often than an unowned one is sung plain).')

print('\n== A52 (4): "rise by at most log2[(1-e)/e]": a slip that lands on any of W wrong notes')
for W in (1, 3, 6):
    p0, _ = hearer(cases['once  A Bx C   '], prior, .01, .03, .5, W=W)
    p1, _ = hearer(cases['return A Bx C Bx'], prior, .01, .03, .5, W=W)
    o0 = (1 - p0['slip']) / p0['slip']; o1 = (1 - p1['slip']) / p1['slip']
    print(f'   W = {W}: the return moves the odds on "meant" by {log2(o1 / o0):.2f} bits (the page\'s cap {log2(.99 / .01):.2f})')
