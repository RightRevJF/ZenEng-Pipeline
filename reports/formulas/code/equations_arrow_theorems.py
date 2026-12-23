"""equations_arrow_theorems.py (formulas window, 23 Dec 2026). A check BY NUMBER of the two theorems in
reports/formulas/debate/FOR_the_arrow.md. No song is read: random numbers, random chains, and one hand-made path of
two lines for the candidate's own arithmetic. Expectations are in the paper, committed before this was run."""
import math
import numpy as np

rng = np.random.default_rng(20261223)
H = 4.0
k = lambda a: (np.abs(a) / H + 1.0) ** -0.5


def logN(x, m, v):
    return -0.5 * math.log(2 * math.pi * v) - (x - m) ** 2 / (2 * v)


print("THEOREM 1. A reversible listener, the head read and not predicted: arrow = log pi(last) - log pi(first)")
worst = 0.0
for trial in range(200):                                   # (a) regression to home with any forgetting rate, uneven note lengths
    n = int(rng.integers(3, 30)); y = rng.normal(0, 2.0, n); dt = rng.uniform(0.1, 6.0, n - 1)
    s2 = float(rng.uniform(0.3, 5.0)); tau = float(rng.uniform(0.5, 20.0)); rho = np.exp(-dt / tau)
    f = sum(logN(y[i + 1], rho[i] * y[i], s2 * (1 - rho[i] ** 2)) for i in range(n - 1))
    yr, rr = y[::-1], rho[::-1]
    b = sum(logN(yr[i + 1], rr[i] * yr[i], s2 * (1 - rr[i] ** 2)) for i in range(n - 1))
    worst = max(worst, abs((f - b) - (y[0] ** 2 - y[-1] ** 2) / (2 * s2)))
print("   (a) regression to home, 200 random paths: largest difference from (y_first^2 - y_last^2)/(2 s^2): %.2e" % worst)

worst = 0.0
for trial in range(200):                                   # (b) the set's own fade as the listener's whole memory (a Gaussian law with covariance s^2 k)
    n = int(rng.integers(3, 16)); y = rng.normal(0, 2.0, n); t = np.cumsum(rng.uniform(0.2, 5.0, n)); s2 = float(rng.uniform(0.3, 5.0))

    def cond(yy, tt):
        S = s2 * k(tt[:, None] - tt[None, :])
        sign, ld = np.linalg.slogdet(S)
        joint = -0.5 * (len(yy) * math.log(2 * math.pi) + ld + yy @ np.linalg.solve(S, yy))
        return joint - logN(yy[0], 0.0, s2)
    f = cond(y, t); b = cond(y[::-1].copy(), (t[-1] - t[::-1]).copy())
    worst = max(worst, abs((f - b) - (y[0] ** 2 - y[-1] ** 2) / (2 * s2)))
print("   (b) memory by the set's clock, 200 random paths: largest difference: %.2e" % worst)

worst, worst_irr = 0.0, 0.0
for trial in range(200):                                   # (c) any reversible chain, not Gaussian; and a chain that is not reversible
    m = int(rng.integers(3, 9)); W = rng.uniform(0.05, 1.0, (m, m)); W = W + W.T
    Pm = W / W.sum(1, keepdims=True); pi = W.sum(1) / W.sum()
    x = rng.integers(0, m, int(rng.integers(3, 40)))
    f = sum(math.log(Pm[x[i], x[i + 1]]) for i in range(len(x) - 1)); xr = x[::-1]
    b = sum(math.log(Pm[xr[i], xr[i + 1]]) for i in range(len(xr) - 1))
    worst = max(worst, abs((f - b) - (math.log(pi[x[-1]]) - math.log(pi[x[0]]))))
    R = rng.uniform(0.05, 1.0, (m, m)); R = R / R.sum(1, keepdims=True)
    ev, vec = np.linalg.eig(R.T); st = np.real(vec[:, np.argmax(np.real(ev))]); st = st / st.sum()
    f = sum(math.log(R[x[i], x[i + 1]]) for i in range(len(x) - 1)); b = sum(math.log(R[xr[i], xr[i + 1]]) for i in range(len(xr) - 1))
    worst_irr = max(worst_irr, abs((f - b) - (math.log(st[x[-1]]) - math.log(st[x[0]]))))
print("   (c) 200 random reversible chains: largest difference from log pi(last) - log pi(first): %.2e" % worst)
print("       the same on 200 chains that are NOT reversible: largest difference %.2f (an arrow needs a listener that is not reversible)" % worst_irr)

print()
print("THEOREM 2. A sum over pairs (similarity x fade of the gap) is the same forwards and backwards")
worst = 0.0
for trial in range(200):
    m = int(rng.integers(2, 7)); S = rng.uniform(0, 1, (m, m)); S = (S + S.T) / 2
    x = rng.integers(0, m, int(rng.integers(3, 30))); t = np.cumsum(rng.uniform(0.5, 6.0, len(x)))

    def total(xx, tt):
        return sum(S[xx[j], xx[i]] * k(tt[j] - tt[i]) for j in range(len(xx)) for i in range(j))
    worst = max(worst, abs(total(x, t) - total(x[::-1], (t[-1] - t[::-1]))))
print("   200 random orders of random lines: largest difference in total return: %.2e" % worst)

print()
print("THE CANDIDATE'S OWN ARITHMETIC, on one hand-made path of two lines (not a song; home is C, no mode told)")
import equations_arrow as AR


def turned(song):
    s = {k_: v for k_, v in song.items() if k_ != "sections"}
    s["sections"] = [{"kind": sec.get("kind", "V"), "lines": [ln[::-1] for ln in sec["lines"][::-1]],
                      "chords": [ch[::-1] for ch in sec["chords"][::-1]]} for sec in song["sections"][::-1]]
    return s


path = {"key": 0, "beats": 4, "bpm": 100.0, "sections": [{"kind": "V",
        "lines": [[(1.0, 67), (1.0, 65), (1.0, 62), (1.0, 60)], [(1.0, 64), (1.0, 69), (1.0, 62), (1.0, 60)]],
        "chords": [[(2.0, 0), (1.0, 4), (1.0, 0)], [(1.0, 0), (1.0, 3), (1.0, 4), (1.0, 0)]]}]}
terms, cbar = AR.line_terms(path)
print("   each line's c at its first and last note: %s;  c_bar %.4f" % (terms, cbar))
print("   A = %.6f;  turned round A = %.6f;  their sum %.2e" % (AR.A(path), AR.A(turned(path)), AR.A(path) + AR.A(turned(path))))
same = {"key": 0, "beats": 4, "bpm": 100.0, "sections": [{"kind": "V",
        "lines": [[(1.0, 60), (1.0, 64), (1.0, 67), (1.0, 60)], [(1.0, 60), (1.0, 62), (1.0, 64), (1.0, 60)]],
        "chords": [[(4.0, 0)], [(4.0, 0)]]}]}
print("   two lines that begin and end on the same note at home: A = %.6f" % AR.A(same))
