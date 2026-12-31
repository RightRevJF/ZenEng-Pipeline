"""First principles' 02:35 ask: does the mended A53 hold the stop? In my build of 02:17
(checks_A51_A53.py's hearer, imported unchanged).  Mended measure:
  answer(i -> x) = log2[ P(x | how line i stopped) / P(x | not knowing how it stopped) ]
P(x | line q) = c(q) p_cut(x, q) + (1 - c(q)) p_done(x, q), c(q) the belief that q was cut,
heard alone; 'not knowing' averages that over q's last note, weighted as the hearer would.
Run: python3 checks_A53_mended.py  (prints the 02:17 output first)."""
import io, contextlib, math
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    exec(open("checks_A51_A53.py").read())
L2 = math.log2
def c_of(ql, prior=0.3):
    return prior * C(ql) / (prior * C(ql) + (1 - prior) * C(ql) * WEND(ql[-1]) / Zdone)
def p_given(x, ql):
    c = c_of(ql); return c * p_cut(x, ql) + (1 - c) * p_done(x, ql)
def p_unknown(x, ql, prior=0.3):
    ws = []; ps = []
    for e in range(N):
        qe = ql[:-1] + (e,)
        ws.append(prior * C(qe) + (1 - prior) * C(qe) * WEND(e) / Zdone); ps.append(p_given(x, qe))
    return sum(w * p for w, p in zip(ws, ps)) / sum(ws)
def mended(x, ql): return L2(p_given(x, ql) / p_unknown(x, ql))
q_open, q_home = (0, 1, 2, 4, 3, 1), (0, 1, 2, 4, 3, 0)
for nm, x in (("answer 0 1 2 4 1 0", (0, 1, 2, 4, 1, 0)), ("takes up 2 3 2 1 1 0", (2, 3, 2, 1, 1, 0)),
              ("follower 4 3 5 4 2 0", (4, 3, 5, 4, 2, 0)), ("repeat of the open line", q_open)):
    print(f"  {nm:24s} after the OPEN line {mended(x, q_open):+6.2f}   after the line brought HOME {mended(x, q_home):+6.2f}")
print(f"  belief cut, heard alone: open {c_of(q_open):.2f}, home {c_of(q_home):.2f}")
cnt = shared = 0
import random as _r
_r.seed(5)
for _ in range(200):
    ql = draw_line(end_rest=False); qh = ql[:-1] + (REST,)
    k = _r.randint(2, 4)
    while True:
        tail = draw_line(start=ql[k - 1], end_rest=True); a = ql[:k] + tail[1:LEN - k + 1]
        if len(a) == LEN and a[-1] == REST and a[k] != ql[k]: break
    cnt += mended(a, ql) > mended(a, qh); shared += 1
print(f"  200 random openings: the answer scores higher after the open line than after the same line brought home: {cnt} of {shared}")
print("  the repeat's place hangs on P(the old line again | finished) = rep (page's figure 0.2):")
_pd = p_done
for rep in (0.0, 0.02, 0.05, 0.1, 0.2):
    p_done = lambda x, q, rep=rep, sigma=0.0: _pd(x, q, rep=rep, sigma=sigma)
    print(f"    rep {rep:4.2f}: repeat after the OPEN line {mended(q_open, q_open):+6.2f};"
          f" answer 0 1 2 4 1 0 {mended((0, 1, 2, 4, 1, 0), q_open):+6.2f}")
p_done = _pd
