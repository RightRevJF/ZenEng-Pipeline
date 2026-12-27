"""Research vectors, 27 Dec, step 3 row 2-3: the unit price of THE_ONE_STATE (sections 1 and 7), written from the
page's text for the readings, with switches, to be matched to formulas' counting scripts to the last decimal.
A unit u heard after N units, with the store S of stored units and their counts, has chance
    new(u) + sum over s in S of count(s)/(N+1) * given(u | s)
where new(u) = 1/(N+1) * K^-len(u) * 2^-len(u). given(u | s), for len(u) = len(s):
- a one-note unit is met again only as it was;
- otherwise each way of meeting it again: as it was (1/2), backwards, turned over (about its first note), both (1/8
  each; only with changes on); for each way, half the chance by PLACES (u is the form itself, inside the K classes) and
  half by STEPS (u has the form's steps, its start paid evenly over the starts that keep the form inside the K classes);
- with changes on, and len >= 3: one note changed, by places, 1/8 spread over the len x (K - 1) changed forms;
- alphabet "places" or "steps" alone takes that half at full weight (steps: a one-note unit as it was).
The store: if the best single source's term is above new(u), that source's count goes up; otherwise u is stored."""
import math
def steps_of(u): return tuple(b - a for a, b in zip(u, u[1:]))
def n_starts(st, K):
    pos = lo = hi = 0
    for d in st: pos += d; lo = min(lo, pos); hi = max(hi, pos)
    return sum(1 for x in range(K) if 0 <= x + lo and x + hi < K)
def forms(s, changes):
    out = [("as it was", 0.5 if changes else 1.0, s)]
    if changes:
        t = tuple(2 * s[0] - x for x in s)
        out += [("backwards", 0.125, s[::-1]), ("turned over", 0.125, t), ("both", 0.125, t[::-1])]
    return out
def given(u, s, K, alphabet="each", changes=True):
    if len(u) != len(s): return 0.0
    if len(s) == 1: return 1.0 if u == s else 0.0
    wp, ws = {"each": (0.5, 0.5), "places": (1.0, 0.0), "steps": (0.0, 1.0)}[alphabet]
    p = 0.0
    for _, pw, f in forms(s, changes):
        if wp and all(0 <= x < K for x in f) and u == f: p += wp * pw
        if ws:
            n = n_starts(steps_of(f), K)
            if n and steps_of(u) == steps_of(f): p += ws * pw / n
    if changes and len(s) >= 3 and sum(a != b for a, b in zip(u, s)) == 1: p += 0.125 / (len(s) * (K - 1))
    return p
def units_chance(units, K, alphabet="each", changes=True):
    store, n, p = {}, 0, 1.0
    for u in units:
        new = K ** -len(u) * 0.5 ** len(u) / (n + 1); tot = new; best, bp = None, 0.0
        for s, c in store.items():
            ps = c / (n + 1) * given(u, s, K, alphabet, changes); tot += ps
            if ps > bp: best, bp = s, ps
        p *= tot
        if best is not None and bp > new: store[best] += 1
        else: store[u] = store.get(u, 0) + 1
        n += 1
    return p
def nest_chance(lines, K, bound=None):
    """Two levels (THE_ONE_STATE section 1, 'units made of units'): a line is made of figures, a figure of notes.
    A line met before: count/(L+1), its figures not paid again. A new line: 1/(L+1), then each figure (a figure met
    before count/(F+1), or new: 1/(F+1) * K^-len * 2^-len, allowed only if its notes' bits are within the bound),
    each followed by 1/2 for goes on / ends. Store: if the line is heard as new (its new-line term is at least its
    met-before term), its figures enter the figure store; the line's count goes up either way."""
    figs, F, lns, L, p = {}, 0, {}, 0, 1.0
    for line in lines:
        old = lns.get(line, 0) / (L + 1); f2, F2, new = dict(figs), F, 1.0 / (L + 1)
        for f in line:
            pf = f2.get(f, 0) / (F2 + 1)
            if bound is None or len(f) * (math.log2(K) + 1) <= bound: pf += K ** -len(f) * 0.5 ** len(f) / (F2 + 1)
            new *= pf * 0.5; f2[f] = f2.get(f, 0) + 1; F2 += 1
        p *= old + new
        if new >= old: figs, F = f2, F2
        lns[line] = lns.get(line, 0) + 1; L += 1
    return p
def nest_changes_chance(lines, K):
    """The joined price (formulas 09:04, THE_ONE_STATE section 1): a figure as units_chance prices a unit (changes
    and both alphabets; the figure it came from takes the count); a line met before costs count/(L+1) x how it is met:
    its notes as a figure's would be (places or steps half each; as it was 1/2, backwards, turned over, both 1/8),
    with its figure cuts in the same places (mirrored when backwards); or one figure changed (1/8; which figure
    evenly, then that figure's own chance given the figure store as it stood before the line), needing three figures
    or more. A met line's figures are not paid again; the line it came from takes the count. A new line: 1/(L+1),
    each figure in turn with 1/2 for goes on / ends; its figures enter the store."""
    def fig_p(u, store, F):
        new = K ** -len(u) * 0.5 ** len(u) / (F + 1); p = new; best, bp = None, 0.0
        for s, c in store.items():
            ps = c / (F + 1) * given(u, s, K); p += ps
            if ps > bp: best, bp = s, ps
        return p, (best if bp > new else None)
    def line_given(line, s, store, F):
        lens, slens = tuple(map(len, line)), tuple(map(len, s)); u, v = sum(line, ()), sum(s, ()); p = 0.0
        if len(u) == len(v) and len(v) < 2: p += 1.0 if (u == v and lens == slens) else 0.0
        elif len(u) == len(v):
            for way, pw, f in forms(v, True):
                want = slens[::-1] if way in ("backwards", "both") else slens
                if lens != want: continue
                if all(0 <= x < K for x in f) and u == f: p += 0.5 * pw
                n = n_starts(steps_of(f), K)
                if n and steps_of(u) == steps_of(f): p += 0.5 * pw / n
        if len(s) >= 3 and len(line) == len(s):
            d = [i for i in range(len(s)) if line[i] != s[i]]
            if len(d) == 1: p += 0.125 / len(s) * fig_p(line[d[0]], store, F)[0]
        return p
    figs, F, lns, L, p = {}, 0, {}, 0, 1.0
    for line in lines:
        f2, F2, new = dict(figs), F, 1.0 / (L + 1)
        for f in line:
            pf, src = fig_p(f, f2, F2); new *= pf * 0.5; key = src if src is not None else f; f2[key] = f2.get(key, 0) + 1; F2 += 1
        old, best, bp = 0.0, None, 0.0
        for s, c in lns.items():
            ps = c / (L + 1) * line_given(line, s, figs, F); old += ps
            if ps > bp: best, bp = s, ps
        p *= old + new
        if best is not None and bp > new: lns[best] += 1
        else: figs, F = f2, F2; lns[line] = lns.get(line, 0) + 1
        L += 1
    return p

def nest_step(state, line, K):
    """One line of nest_changes_chance, as a step: state = (figs, F, lns, L) (dicts are not changed in place);
    returns (new state, the line's chance). The product of the steps is nest_changes_chance (checked in exact_fast.py)."""
    figs, F, lns, L = state
    def fig_p(u, store, Fs):
        new = K ** -len(u) * 0.5 ** len(u) / (Fs + 1); p = new; best, bp = None, 0.0
        for s, c in store.items():
            ps = c / (Fs + 1) * given(u, s, K); p += ps
            if ps > bp: best, bp = s, ps
        return p, (best if bp > new else None)
    def line_given(line, s):
        lens, slens = tuple(map(len, line)), tuple(map(len, s)); u, v = sum(line, ()), sum(s, ()); p = 0.0
        if len(u) == len(v) and len(v) < 2: p += 1.0 if (u == v and lens == slens) else 0.0
        elif len(u) == len(v):
            for way, pw, f in forms(v, True):
                want = slens[::-1] if way in ("backwards", "both") else slens
                if lens != want: continue
                if all(0 <= x < K for x in f) and u == f: p += 0.5 * pw
                n = n_starts(steps_of(f), K)
                if n and steps_of(u) == steps_of(f): p += 0.5 * pw / n
        if len(s) >= 3 and len(line) == len(s):
            d = [i for i in range(len(s)) if line[i] != s[i]]
            if len(d) == 1: p += 0.125 / len(s) * fig_p(line[d[0]], figs, F)[0]
        return p
    f2, F2, new = dict(figs), F, 1.0 / (L + 1)
    for f in line:
        pf, src = fig_p(f, f2, F2); new *= pf * 0.5; key = src if src is not None else f; f2[key] = f2.get(key, 0) + 1; F2 += 1
    old, best, bp = 0.0, None, 0.0
    for s, c in lns.items():
        ps = c / (L + 1) * line_given(line, s); old += ps
        if ps > bp: best, bp = s, ps
    l2 = dict(lns)
    if best is not None and bp > new: l2[best] += 1; nf, nF = figs, F
    else: nf, nF = f2, F2; l2[line] = l2.get(line, 0) + 1
    return (nf, nF, l2, L + 1), old + new
NEST_START = ({}, 0, {}, 0)
