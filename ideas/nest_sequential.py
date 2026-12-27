"""Research vectors, 27 Dec: a DRAFT of the nest's sequential price, for formulas to check (the page is formulas').
The chance of the notes heard so far and of their gap labels (0 goes on, 1 a figure's end, 2 a line's end), given
the joined price (one_listener_units.nest_step), as the exact marginal over every completion:
  P(prefix) = P(closed lines) x [ sum over stored lines s of count/(L+1) x LP(open line so far | s)
                                  + 1/(L+1) x NP(open line so far) ]
NP: the open line's closed figures priced in turn (fig chance x 1/2 each, the store updated as nest_step does), then
the open figure's prefix chance: new K^-l 2^-l + sum over stored figures of count/(F+1) x (the chance that s, met
again some way, begins with these notes and goes on).
LP: the line s met again (as it was, backwards, turned over, both; places or steps), with its figure cuts, beginning
with what is heard and going on; plus the one-figure change: the changed figure before, at, or after the present.
Signs are not here (they are learned apart, in the instrument). No song is opened."""
import math
from one_listener_units import nest_step, NEST_START, given, forms, steps_of, n_starts
def _forms(s): return [(w, pw, f) for w, (_, pw, f) in enumerate(forms(s, True))]
def tot_given(s, K):
    if len(s) == 1: return 1.0
    t = 0.0
    for w, pw, f in _forms(s):
        if all(0 <= x < K for x in f): t += 0.5 * pw
        if n_starts(steps_of(f), K): t += 0.5 * pw
    if len(s) >= 3: t += 0.125
    return t
def valid_shift(f, u0, K):
    sh = u0 - f[0]; return all(0 <= x + sh < K for x in f)
def gp(u, s, K):
    """sum over figures X longer than u that begin with u of given(X | s)"""
    l = len(u)
    if len(s) <= l: return 0.0
    p = 0.0
    for w, pw, f in _forms(s):
        if all(0 <= x < K for x in f) and f[:l] == u: p += 0.5 * pw
        n = n_starts(steps_of(f), K)
        if n and steps_of(u) == steps_of(f[:l]) and valid_shift(f, u[0], K): p += 0.5 * pw / n
    if len(s) >= 3:
        mis = sum(a != b for a, b in zip(u, s[:l]))
        cnt = (len(s) - l) * (K - 1) if mis == 0 else (1 if mis == 1 else 0)
        p += 0.125 / (len(s) * (K - 1)) * cnt
    return p
def fig_p(u, store, F, K):
    new = K ** -len(u) * 0.5 ** len(u) / (F + 1); p = new; best, bp = None, 0.0
    for s, c in store.items():
        ps = c / (F + 1) * given(u, s, K); p += ps
        if ps > bp: best, bp = s, ps
    return p, (best if bp > new else None)
def fig_prefix(u, store, F, K):
    return K ** -len(u) * 0.5 ** len(u) / (F + 1) + sum(c / (F + 1) * gp(u, s, K) for s, c in store.items())
def fig_total(store, F, K):
    return (1.0 + sum(c * tot_given(s, K) for s, c in store.items())) / (F + 1)
def LP(H, u, s, figs, F, K):
    """the open line so far (closed figures H, open figure u, maybe empty) as line s met again, going on"""
    k, v, sl, nf = len(H), sum(s, ()), [len(x) for x in s], len(s)
    h = sum(H, ()) + u; m = len(h); p = 0.0
    if len(v) >= 2 and m < len(v):
        for w, pw, f in _forms(v):
            want = sl[::-1] if w in (1, 3) else sl
            if [len(x) for x in H] != want[:k] or k >= nf or (u and len(u) >= want[k]): continue
            if all(0 <= x < K for x in f) and f[:m] == h: p += 0.5 * pw
            n = n_starts(steps_of(f), K)
            if n and steps_of(h) == steps_of(f[:m]) and valid_shift(f, h[0], K): p += 0.5 * pw / n
    if nf >= 3 and k < nf:
        def goes_on_k(): return (not u) or (len(u) < len(s[k]) and s[k][:len(u)] == u)
        tot = None
        for i in range(nf):
            if i < k:
                if H[i] == s[i] or any(H[j] != s[j] for j in range(k) if j != i) or not goes_on_k(): continue
                p += 0.125 / nf * fig_p(H[i], figs, F, K)[0]
            else:
                if any(H[j] != s[j] for j in range(k)): continue
                if i == k:
                    if u:
                        q = fig_prefix(u, figs, F, K)
                        if len(s[k]) > len(u) and s[k][:len(u)] == u: q -= fig_p(s[k], figs, F, K)[0]
                    else:
                        if tot is None: tot = fig_total(figs, F, K)
                        q = tot - fig_p(s[k], figs, F, K)[0]
                    p += 0.125 / nf * q
                else:
                    if not goes_on_k(): continue
                    if tot is None: tot = fig_total(figs, F, K)
                    p += 0.125 / nf * (tot - fig_p(s[i], figs, F, K)[0])
    return p
def NP(H, u, figs, F, L, K):
    f2, F2, q = dict(figs), F, 1.0 / (L + 1)
    for f in H:
        pf, src = fig_p(f, f2, F2, K); q *= pf * 0.5; key = src if src is not None else f; f2[key] = f2.get(key, 0) + 1; F2 += 1
    if u: q *= fig_prefix(u, f2, F2, K)
    return q
def split(cls, gaps):
    lines, line, a = [], [], 0
    for i, g in enumerate(gaps):
        if g: line.append(tuple(cls[a:i + 1])); a = i + 1
        if g == 2: lines.append(tuple(line)); line = []
    return lines, line, tuple(cls[a:len(gaps)])
def seq_chance(cls, gaps, K):
    lines, H, u = split(cls, gaps); st, p = NEST_START, 1.0
    for ln in lines: st, q = nest_step(st, ln, K); p *= q
    if not H and not u: return p
    figs, F, lns, L = st
    return p * (sum(c / (L + 1) * LP(H, u, s, figs, F, K) for s, c in lns.items()) + NP(H, u, figs, F, L, K))
