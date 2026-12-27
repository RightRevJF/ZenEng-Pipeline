"""Sketch for the maintainer's ask of 27 Dec 07:03: on a fresh seven-note line the page holds the tie w34 = w43; is the
pair of forms (O_k opening kept, E_k end kept) void for parting the page from the opening pointer, and is there a fair
form that parts them? TOY prices only: the same prices as sketch_p1_pair.py (research vectors' pointer_forecast_changed
style). No window's system is read and no instrument exists yet.

Three things are added to sketch_p1_pair.py:
 1. the tie, priced two ways, because the page's instrument has to say which it does:
    'cheapest' = the cheapest reading of the whole record (the past reading may be chosen in hindsight, so the ending
                 picks whichever cut suits it);
    'mixture'  = the readings held, weighted by their chances (gain = log2 sum_r w_r 2^gain_r).
 2. a line with a sign inside it (a long note or a silence after note a), so that the page holds a | 7-a with chance w
    and the other cut with 1 - w; the forecast for Delta as a function of w.
 3. the parting rule of DESIGN.md (bands +-1 bit, at least 1 bit between them, so forecasts must differ by >= 3 bits)
    applied to every row, and the cuts the bound of 17 bits allows (each figure's new price <= 17).
"""
import math
V, K, n, N = 7, 3, 2, 4
note = math.log2(V) + 1; p = math.log2((N + 1) / n); L = 7; C_HOLD = 17.0
def price(kept, units, pointer):
    best = [0.0] + [math.inf] * L
    for j in range(1, L + 1):
        for i in range(j):
            m = j - i; opts = [m * note]
            for (a, b) in units:
                if (a, b) == (i, j):
                    c = sum(not kept[t] for t in range(i, j))
                    if c == 0: opts.append(p)
                    elif 2 * c < m: opts.append(3 + c * (math.log2(m) + math.log2(V) + 1) + p)
                if pointer and a == i and b - a >= K and j - i >= K and all(kept[t] for t in range(i, i + K)):
                    opts.append(p + (m - K) * note)
            best[j] = min(best[j], best[i] + min(opts) + 1)
    return best[L]
S = L * note + 1
def gains(units, ptr):
    g = {}
    for k in (3, 4):
        g['O%d' % k] = S - price([t < k for t in range(L)], units, ptr)
        g['E%d' % k] = S - price([t >= L - k for t in range(L)], units, ptr)
    return g
def mix(gs, ws): return math.log2(sum(w * 2 ** x for x, w in zip(gs, ws)))
def cut(a): return [(0, a), (a, L)]
print(f"toy S = {S:.2f} bits; note = {note:.2f} bits; a figure of m notes is new at m*note; bound {C_HOLD} bits")
print("cuts the bound allows (every figure's new price <= 17):",
      [f"{a}|{L-a}" for a in range(1, L) if max(a, L - a) * note <= C_HOLD])
print("\n1. THE TIE (w34 = w43 = 1/2), fresh line, nothing signed")
h34, h43 = cut(3), cut(4)
for agg in ('cheapest', 'mixture'):
    for ptr in (False, True):
        g34, g43 = gains(h34, ptr), gains(h43, ptr)
        g = {f: (max(g34[f], g43[f]) if agg == 'cheapest' else mix([g34[f], g43[f]], [.5, .5])) for f in g34}
        print(f"  {agg:9s} pointer={str(ptr):5s} O3 {g['O3']:6.2f} E3 {g['E3']:6.2f} O4 {g['O4']:6.2f} E4 {g['E4']:6.2f}"
              f"  delta3 {g['O3'] - g['E3']:+6.2f} delta4 {g['O4'] - g['E4']:+6.2f}")
print("  parting needs the two forecasts >= 3 bits apart (bands +-1, gap >= 1)")
print("\n2. A SIGNED CUT a|7-a held with chance w, the other allowed cut with 1 - w (mixture); the forecast gap")
print(f"  {'held':6s} {'w':>5s} {'page d3':>8s} {'ptr d3':>8s} {'gap3':>6s} {'page d4':>8s} {'ptr d4':>8s} {'gap4':>6s}  parts?")
for a in (3, 4):
    other = 7 - a
    for w in (1.0, 0.95, 0.9, 0.8, 0.774, 0.7, 0.5):
        r = {}
        for ptr in (False, True):
            ga, gb = gains(cut(a), ptr), gains(cut(other), ptr)
            r[ptr] = {f: mix([ga[f], gb[f]], [w, 1 - w]) for f in ga}
        d3 = [r[x]['O3'] - r[x]['E3'] for x in (False, True)]; d4 = [r[x]['O4'] - r[x]['E4'] for x in (False, True)]
        part = [abs(d[1] - d[0]) >= 3 for d in (d3, d4)]
        print(f"  {a}|{other:<4d} {w:5.3f} {d3[0]:+8.2f} {d3[1]:+8.2f} {d3[1]-d3[0]:+6.2f} {d4[0]:+8.2f} {d4[1]:+8.2f} "
              f"{d4[1]-d4[0]:+6.2f}  {'delta3' if part[0] else ''} {'delta4' if part[1] else ''}")
print("\n3. Under 'cheapest', a signed 4|3 line holds only if the sign makes 3|4 dearer than what the ending saves by"
      " re-cutting:")
g43, g34 = gains(h43, False), gains(h34, False)
print(f"  page O3 gains {g34['O3'] - g43['O3']:.2f} bits by re-cutting the beginning to 3|4; so the sign must cost the"
      f" 3|4 reading more than that, or the cut is chosen by the ending")
