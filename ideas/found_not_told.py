"""Research vectors, 26 Dec (the maintainer's job of 12:15): the three things formulas' plain listener is TOLD, each
found instead from what my listener already finds. Made-up songs 1-7 only; touches no gated file, reads no instrument.
1. THE SCALE'S SHAPE. Told: every pitch the tune uses is a step (rank among the whole tune's pitches).
   Found: the pitch classes, as running means one-way (the_return_revised.classes_at, a new class beyond half a
   semitone); the shape is the gaps between neighbouring classes, in cents.
2. SIZES IN DOUBLINGS. Told: units of 2, 4, 8 and 16 bars. Found: the spacings, in found lines, at which a line's
   opening figure comes back (the return's own likeness: intervals within 2 x 20 cents, lengths as kinds). A spacing
   is kept if more lines return at it than at any spacing that is not a whole multiple of it.
3. THE BAR. Told. Found: the beat as tracked (its level from the gaps); then, for each k in find_beat's own list
   (2, 3, 4, 6, 8 beats), the share of line starts and long-note onsets that fall on one phase of a k-beat grid, less
   the 1/k that chance would give. The bar is the k with the largest excess over chance.
"""
import io, contextlib, math
from collections import Counter
with contextlib.redirect_stdout(io.StringIO()):
    from the_return_revised import classes_at, resnap
    from the_cut_after import cut_after
    from the_beat_window import level_by_gaps
    from the_return_cents import TOL
    from one_page_check import kinds
    from the_return_cents_noise import sing, flat
    from one_way_frame import song1, song2, song4, song5, song6, song7
K = 3
def shape(notes):
    cl = sorted(classes_at(notes)); gaps = [round((b - a)) for a, b in zip(cl, cl[1:])] + [round(cl[0] + 1200 - cl[-1])]
    return len(cl), gaps
def lines_of(notes):
    e, _, _ = cut_after(notes); out, a = [], 0
    for x in e: out.append(notes[a:x + 1]); a = x + 1
    return out
def sizes(notes):
    L = lines_of(notes); kl = kinds([d for d, _, _ in notes]); q = lambda d: min(kl, key=lambda c: abs(math.log2(d / c)))
    sn = resnap(notes, classes_at(notes)); idx = 0; Ls = []
    for ln in L: Ls.append(sn[idx: idx + len(ln)]); idx += len(ln)
    def fig(ln): return ([b[1] - a[1] for a, b in zip(ln[:K], ln[1:K])], tuple(q(x[0]) for x in ln[:K])) if len(ln) >= K else None
    F = [fig(ln) for ln in Ls]
    same = lambda a, b: a and b and a[1] == b[1] and all(abs(x - y) <= 2 * TOL for x, y in zip(a[0], b[0]))
    c = Counter()
    for i in range(len(F)):
        for j in range(i + 1, len(F)):
            if same(F[i], F[j]): c[j - i] += 1
    kept = [s for s in sorted(c) if all(c[s] > c[t] for t in c if t != s and t % s != 0)]
    return len(L), dict(sorted(c.items())), kept
def bar(notes):
    P = level_by_gaps(notes); on, t = [], 0.0
    for d, c, r in notes: on.append(t / P); t += d + r
    kl = kinds([d for d, _, _ in notes]); q = lambda d: min(kl, key=lambda c: abs(math.log2(d / c)))
    L = lines_of(notes); starts, a = set(), 0
    for ln in L: starts.add(a); a += len(ln)
    ev = sorted({i for i in starts} | {i for i, (d, _, _) in enumerate(notes) if q(d) > P * 1.05})
    best = None; table = {}
    for k in (2, 3, 4, 6, 8):
        share = max(sum(1 for i in ev if abs(((on[i] - ph) % k)) < 0.05 or abs(((on[i] - ph) % k) - k) < 0.05) for ph in [on[i] % k for i in ev]) / len(ev)
        table[k] = round(share - 1 / k, 2)
        if best is None or share - 1 / k > best[0] + 1e-9: best = (share - 1 / k, k)
    return P, table, best[1]
if __name__ == "__main__":
    for name, s in (("1", song1), ("2", song2), ("4", song4), ("5", song5), ("6", song6), ("7", song7)):
        n = flat(sing(s, 0, 1)); nc, gaps = shape(n); nl, sp, kept = sizes(n); P, tab, k = bar(n)
        print(f"song {name}: 1. {nc} classes, gaps {gaps} cents | 2. {nl} found lines; returns by spacing {sp}; sizes kept {kept} | "
              f"3. beat {P:.2f}; excess over chance by bar length {tab}; bar {k} beats")
