"""Sketch for the ruling of 22:04 (B): the pair of forms added to P1, opening kept with the rest new (O_k) and end kept
with the start new (E_k), k = 3 and 4, on a 7-note pool line. TOY prices only, in the style of research vectors'
pointer_forecast_changed.py (a note costs log2 7 + 1 bits; a pointer to a held unit met n = 2 times among N = 4 costs
log2((N + 1)/n); a held unit changed in c of its m notes costs 3 + c(log2 m + log2 7 + 1) plus the pointer, only if
2c < m; the opening pointer names a piece by a held unit's first K = 3 notes plus new notes; one bit a piece). No
window's system is read. The point: what the toy listener holds of the pool line (whole, or cut into figures 3|4 or
4|3) decides whether the pair can part the page from the page with the pointer."""
import math, itertools
V, K, n, N = 7, 3, 2, 4
note = math.log2(V) + 1; p = math.log2((N + 1) / n); L = 7
def price(kept, units, pointer):
    # kept[i] True if returned note i equals the pool line's note i; units: held (start, end) segments of the pool line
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
holds = {'whole': [(0, 7)], 'figures 3|4': [(0, 3), (3, 7)], 'figures 4|3': [(0, 4), (4, 7)]}
print(f"toy S = {S:.2f} bits; gains in bits against a new line; delta_k = gain(O_k) - gain(E_k)")
print(f"{'held as':14s} {'pointer':8s} {'O3':>6s} {'E3':>6s} {'O4':>6s} {'E4':>6s} {'delta3':>7s} {'delta4':>7s}")
for name, units in holds.items():
    for ptr in (False, True):
        g = {}
        for k in (3, 4):
            g['O%d' % k] = S - price([t < k for t in range(L)], units, ptr)
            g['E%d' % k] = S - price([t >= L - k for t in range(L)], units, ptr)
        print(f"{name:14s} {str(ptr):8s} {g['O3']:6.2f} {g['E3']:6.2f} {g['O4']:6.2f} {g['E4']:6.2f} "
              f"{g['O3'] - g['E3']:+7.2f} {g['O4'] - g['E4']:+7.2f}")
