"""Hostile reading of A51 (candidate 13) and A53 (candidate 15): arithmetic checks.
Judging research, 31 Dec 2026, 02:17 pass. Made-up lines and chances only; no song,
corpus or listener data opened. Run: python3 checks_A51_A53.py
"""
import itertools, math, random
L2 = math.log2

# ---------------------------------------------------------------- A51 on words
# Copying hearer: each line after the first is, with chance lam, a copy of an earlier
# line chosen uniformly; otherwise a fresh draw.  Line 3 (the chairs) is the strangest:
# ask = -log2 P(l3 | l1, l2) = 4.6 bits (the page's figure), so p = 2**-4.6.
# x = the chairs sung again as line 4.  Its term for line 3 (exact, taking the fresh
# chance of the chairs to be unchanged by having heard them once, which favours the cup):
#   gain = log2[ (lam/3 + p) / ( p*(lam/3 + p) + (1-p)*p ) ] = log2[(lam/3+p)/(p*(1+lam/3))]
# (the fresh share (1-lam)F of the chairs equals p, since P(l3=chairs|l1,l2)=(1-lam)F).
print("A51. The chairs sung again, against the cup (page: cup's term for the chairs 1.4, reply 1.5)")
p = 2 ** -4.6
for lam in (0.05, 0.1, 0.2, 0.23, 0.25, 0.3, 0.5, 0.7):
    g = L2((lam / 3 + p) / (p * (1 + lam / 3)))
    print(f"  lam {lam:4.2f}: repeat of the chairs answers the chairs by {g:5.2f} bits (ask 4.60)")
# threshold where the repeat's term equals the cup's whole reply, 1.5
lo, hi = 0.0001, 1.0
for _ in range(60):
    m = (lo + hi) / 2
    if L2((m / 3 + p) / (p * (1 + m / 3))) < 1.5: lo = m
    else: hi = m
print(f"  the repeat out-replies the cup (1.5) once lam > {hi:.3f}")
# with the term for the step and the lamp: a copy of line 3 says nothing of lines 1, 2
# under a pure copy model (they are not copied), so the repeat's reply is its one term.

# ---------------------------------------------------------------- A53 on notes
N, LEN, REST = 7, 6, 0
def step_w(a, b): return 2 ** (-0.8 * abs(a - b)) if a != b else 2 ** -0.8 * 0.5
T = [[step_w(a, b) for b in range(N)] for a in range(N)]
T = [[v / sum(r) for v in r] for r in T]
P0 = [1 / N] * N
def C(line):  # custom chance of a whole line
    pr = P0[line[0]]
    for a, b in zip(line, line[1:]): pr *= T[a][b]
    return pr
def endrest(a, steps):  # P(custom walk from a ends at REST after `steps` moves)
    v = [1.0 if i == REST else 0.0 for i in range(N)]
    for _ in range(steps): v = [sum(T[i][j] * v[j] for j in range(N)) for i in range(N)]
    return v[a]
ALL = list(itertools.product(range(N), repeat=LEN))
WEND = lambda e: 1.0 if e == REST else 0.03
Zdone = sum(C(x) * WEND(x[-1]) for x in ALL)
EPS = 0.01

def p_done(x, q, rep=0.2, sigma=0.0):
    """finished line, then: an old line again (rep), a line that begins alike (sigma),
    else a fresh finished line; plus eps of anything."""
    fresh = C(x) * WEND(x[-1]) / Zdone
    return (1 - EPS) * ((1 - rep - sigma) * fresh + rep * (x == q) + sigma * restate(x, q)) + EPS * C(x)
def restate(x, q):
    """says the opening again, k = 1..5 notes (uniform), then custom, and comes home"""
    if x[-1] != REST: return 0.0
    tot = 0.0
    for k in range(1, LEN):
        if x[:k] != q[:k]: break
        cont = 1.0
        for a, b in zip(x[k - 1:], x[k:]): cont *= T[a][b]
        tot += cont / endrest(x[k - 1], LEN - k) / (LEN - 1)
    return tot
def takeup(x, q):
    """takes up near where the voice was left, and comes home"""
    if x[-1] != REST: return 0.0
    return C((q[-1],) + tuple(x)) / P0[q[-1]] / endrest(q[-1], LEN)
def p_cut(x, q, r=0.5, rho=0.0):
    """the rest of it: restate (r) or take up (1-r); rho: starts over and is cut again"""
    return (1 - EPS) * ((1 - rho) * (r * restate(x, q) + (1 - r) * takeup(x, q)) + rho * (x == q)) + EPS * C(x)
def answer(x, q, **kw):
    kc = {k: v for k, v in kw.items() if k in ("r", "rho")}
    kd = {k: v for k, v in kw.items() if k in ("rep", "sigma")}
    return L2(p_cut(x, q, **kc) / p_done(x, q, **kd))

q = (0, 1, 2, 4, 3, 1)
rows = [("answer 0 1 2 4 1 0", (0, 1, 2, 4, 1, 0)), ("takes up 2 3 2 1 1 0", (2, 3, 2, 1, 1, 0)),
        ("follower 4 3 5 4 2 0", (4, 3, 5, 4, 2, 0)), ("follower 5 4 2 3 1 0", (5, 4, 2, 3, 1, 0)),
        ("repeat 0 1 2 4 3 1", q)]
print("\nA53, my build of the page's hearer (r = 1/2; values mine, orders to compare):")
for name, x in rows: print(f"  {name:24s} {answer(x, q):+6.2f}")

print("\nA53 (a). The repeat's place is set by two chances the page chose:")
print("  P(the question again | finished) = rep, and P(the question again | cut) = rho")
for rho in (0.0, 0.05, 0.1, 0.2, 0.3):
    print(f"  rho {rho:4.2f}: repeat {answer(q, q, rho=rho):+6.2f}   (rep 0.2)")

def shared_open(a, b):
    k = 0
    while k < LEN and a[k] == b[k]: k += 1
    return k
print("\nA53 (b). The reversal test against a plain count of shared opening notes, no breath:")
print(f"  page's pair forwards: shared opening {shared_open(q, rows[0][1])}; backwards: "
      f"{shared_open(rows[0][1][::-1], q[::-1])}; the repeat shares {shared_open(q, q)}, the most of all")
random.seed(1)
def draw_line(start=None, end_rest=None):
    while True:
        x = [start if start is not None else random.randrange(N)]
        for _ in range(LEN - 1):
            x.append(random.choices(range(N), T[x[-1]])[0])
        if end_rest is None or (x[-1] == REST) == end_rest: return tuple(x)
agree = tot = fwd_win = cnt_win = 0
for _ in range(400):
    qq = draw_line(end_rest=False)
    k = random.randint(2, 4)
    while True:
        tail = draw_line(start=qq[k - 1], end_rest=True)
        a = qq[:k] + tail[1:LEN - k + 1]
        if len(a) == LEN and a[-1] == REST and a[k] != qq[k]: break
    f = answer(a, qq); b = answer(qq[::-1], a[::-1])
    cf = shared_open(qq, a); cb = shared_open(a[::-1], qq[::-1])
    tot += 1; fwd_win += f > b; cnt_win += cf > cb; agree += (f > b) == (cf > cb)
print(f"  {tot} random question-answer pairs: answer forwards > backwards {fwd_win};"
      f" shared-opening count forwards > backwards {cnt_win}; the two agree {agree}")

print("\nA53 (c). The measure does not look at where the first line stopped.")
qf = (0, 1, 2, 4, 3, 0)   # the same line, finished at rest
xa = (0, 1, 2, 4, 1, 0)
def post_cut(qline, x, sigma=0.0, prior=0.3):
    lc = C(qline)                      # a cut line may stop anywhere
    ld = C(qline) * WEND(qline[-1]) / Zdone
    o = prior * lc / ((1 - prior) * ld)
    o *= p_cut(x, qline) / p_done(x, qline, sigma=sigma)
    return o / (1 + o)
for sigma in (0.0, 0.01, 0.1, 0.33):
    print(f"  sigma {sigma:4.2f}: after the OPEN line  answer {answer(xa, q, sigma=sigma):+6.2f}, cut {post_cut(q, xa, sigma):.2f};"
          f"  after the FINISHED line  answer {answer(xa, qf, sigma=sigma):+6.2f}, cut {post_cut(qf, xa, sigma):.2f}"
          )
pc = lambda ql: 0.3 * C(ql) / (0.3 * C(ql) + 0.7 * C(ql) * WEND(ql[-1]) / Zdone)
print(f"  heard alone: open line cut {pc(q):.2f}; finished line cut {pc(qf):.2f}")
