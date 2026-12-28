"""Research vectors, 27 Dec: a note's length inside a unit, written from formulas' text (one_state_lengths.py docstring
and THE_ONE_STATE fifteenth draft) to be matched to its count. Three rules: sign, inside, both. One level, cuts given.
K = 16; a long note's sign 3/4 at a unit's end, 1/4 inside; unit prices as one_listener_units (both alphabets, changes)."""
import math
from one_listener_units import given, forms, steps_of, n_starts
K, P_ONE, P_END, P_IN = 16, 0.125, 0.75, 0.25
SIGN = [P_END, P_IN]   # the sign as told; [0.5, 0.5] for 'no sign told'
PITCH_SIGN = False      # deep reading's learned pitch sign (IDEA_one_witness_is_not_enough, 04:59): two tables, the note
                        # after a cut and the other notes, learned within the reading (KT, 1/2 a class), from every note heard;
                        # they price every note whose pitch is paid: in a new unit, and in a unit met by its lengths alone
def signs(lengths):
    p = 1.0
    for i, l in enumerate(lengths):
        q = SIGN[0] if i == len(lengths) - 1 else SIGN[1]; p *= q if l else 1 - q
    return p
def whole(u, s):
    """inside: u and s are tuples of (pitch, length); s met again with its lengths"""
    if len(u) != len(s): return 0.0
    up, ul = tuple(x for x, _ in u), tuple(l for _, l in u); sp, sl = tuple(x for x, _ in s), tuple(l for _, l in s)
    n = len(s)
    if n == 1: return 1.0 if u == s else 0.0
    p = 0.0
    for way, pw, f in forms(sp, True):
        want = sl[::-1] if way in ("backwards", "both") else sl
        if ul != want: continue
        if all(0 <= x < K for x in f) and up == f: p += 0.5 * pw
        m = n_starts(steps_of(f), K)
        if m and steps_of(up) == steps_of(f): p += 0.5 * pw / m
    if n >= 3:
        dp = sum(a != b for a, b in zip(up, sp)); dl = sum(a != b for a, b in zip(ul, sl))
        if dp == 1 and dl == 0: p += P_ONE / (2 * n * (K - 1))
        if dp == 0 and dl == 1: p += P_ONE / (2 * n * 1)
    return p
def chance(units, rule):
    store, N, p = {}, 0, 1.0
    tab = {True: [0.0] * K, False: [0.0] * K}; tot_t = {True: 0, False: 0}
    def lp(ps):   # the price of these pitches as paid: K^-len, or by the learned tables (first note after a cut, others)
        if not PITCH_SIGN: return K ** -len(ps)
        q = 1.0
        for i, x in enumerate(ps): f = (i == 0); q *= (tab[f][x] + 0.5) / (tot_t[f] + K / 2)
        return q
    for u in units:
        up, ul = tuple(x for x, _ in u), tuple(l for _, l in u)
        if rule == "sign":
            key = up; new = lp(up) * 0.5 ** len(u) / (N + 1); tot = new; best, bp = None, 0.0
            for s, c in store.items():
                ps = c / (N + 1) * given(up, s, K); tot += ps
                if ps > bp: best, bp = s, ps
            p *= tot * signs(ul)
        else:
            key = u; new = lp(up) * 0.5 ** len(u) * signs(ul) / (N + 1); tot = new; best, bp = None, 0.0; inpart = 0.0
            for s, c in store.items():
                if rule == "inside": g = whole(u, s); gw = g
                else:
                    sp, sl = tuple(x for x, _ in s), tuple(l for _, l in s)
                    gw = 0.5 * whole(u, s)
                    g = gw + 0.25 * given(up, sp, K) * signs(ul) + 0.25 * (1.0 if ul == sl else 0.0) * lp(up)
                ps = c / (N + 1) * g; tot += ps
                # "both, kept" (formulas, PROPOSAL_length_rule 22:03): only a unit that comes back WHOLE adds to its
                # source's count; a unit met in part is a new unit and is kept itself
                score = c / (N + 1) * gw if rule == "both_kept" else ps
                if rule == "both_kept": inpart = max(inpart, ps - score)
                if score > bp: best, bp = s, score
            p *= tot
        floor = max(new, inpart) if (rule == "both_kept") else new   # a whole return must beat new and any part (formulas' code)
        if best is not None and bp > floor: store[best] += 1
        else: store[key] = store.get(key, 0) + 1
        N += 1
        if PITCH_SIGN:
            for i, x in enumerate(up): f = (i == 0 and first_begun); tab[f][x] += 1; tot_t[f] += 1
    return p
def bits(units, rule): return -math.log2(chance(units, rule))
if __name__ == "__main__":
    import importlib.util, sys
    sys.path.insert(0, "/tmp/fref")
    spec = importlib.util.spec_from_file_location("FL", "/tmp/fref/one_state_lengths.py"); FL = importlib.util.module_from_spec(spec)
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(FL)
    U = lambda ps, ls: tuple(zip(ps, ls)); A = U((0, 4, 1, 6), (0, 0, 0, 1))
    rows = [((0, 4, 1, 6), (0, 0, 0, 1)), ((0, 4, 1, 6), (0, 0, 0, 0)), ((0, 4, 1, 6), (1, 0, 0, 0)), ((3, 3, 9, 2), (0, 0, 0, 1)),
            ((0, 4, 1, 9), (0, 0, 0, 1)), ((2, 6, 3, 8), (0, 0, 0, 1)), ((6, 1, 4, 0), (1, 0, 0, 0)), ((3, 3, 9, 2), (0, 1, 0, 0))]
    worst = 0.0
    for ps, ls in rows:
        out = []
        for r in ("sign", "inside", "both"):
            mine = bits([A, U(ps, ls)], r) - bits([A], r); theirs = FL.bits([FL.A, FL.unit(ps, ls)], r) - FL.bits([FL.A], r)
            worst = max(worst, abs(mine - theirs)); out.append(f"{r} {mine:.6f}/{theirs:.6f}")
        print(ps, ls, " | ".join(out))
    print(f"worst difference {worst:.2e} bits")

def law_chance(units, rule="both_kept"):
    """The law of the first note (deep reading, IDEA_the_first_note_is_not_always_a_beginning; its three conditions of
    07:07), on a cutting of a whole tune into units, at one level. Written as one chance for the whole cutting, in the
    order inner pieces, first piece, last piece:
      1. the inner pieces are priced first, as the page prices units; they alone make the STOCK OF LENGTHS:
         p(r) = sum over the inner pieces' stored units of count/(N+1) [len = r] + 1/(N+1) 2^-r  (the page as drafted
         learns no length: p(r) = 2^-r, formulas 07:18);  T(r) = sum over r' >= r of p(r');  m = sum r p(r);
      2. the first piece is priced as the page prices a unit given the inner pieces' store (its count/(N+1) weights and
         every way of meeting a stored unit), except that a NEW unit's length factor 2^-r is replaced by the two readings
         added as chances, lengths and pitches together: 1/2 p(r) (its first note with the first-note table: begun)
         + 1/2 T(r)/m (every note with the other-note table: come into);
      3. the last piece, given the inner pieces and the first: a new unit's length factor 2^-r replaced by
         1/2 p(r) + 1/2 T(r) (a line complete, or broken off).
    The first piece is a unit heard, so it is in the store for meeting (and its notes teach the pitch tables, as
    begun or come into by the likelier reading); its length is not in the stock (condition 1). With the page as drafted
    and no pitch sign, the first piece's price is then the page's, and the last piece is log2 1.5 cheaper, up to the
    change of order (formulas' identity, 07:18)."""
    k = len(units)
    first, inner, last = units[0], (units[1:-1] if k > 1 else []), (units[-1] if k > 1 else None)
    st = _state(inner, rule)
    lstore = dict(st["store"]); lN = st["N"]
    maxr = 64
    def p_len(r):
        if rule == "sign": return 0.5 ** r
        return sum(c for s, c in lstore.items() if len(s) == r) / (lN + 1) + 0.5 ** r / (lN + 1)
    P = [0.0] + [p_len(r) for r in range(1, maxr + 1)]
    T = [sum(P[r:]) for r in range(maxr + 2)] + [0.0]
    m = sum(r * P[r] for r in range(1, maxr + 1))
    tab, tot_t = st["tab"], st["tot"]
    def tp(ps, begun):
        if not PITCH_SIGN: return K ** -len(ps)
        q = 1.0
        for i, x in enumerate(ps): f = (i == 0 and begun); q *= (tab[f][x] + 0.5) / (tot_t[f] + K / 2)
        return q
    fp = tuple(x for x, _ in first); r1 = len(first)
    likelier_begun = 0.5 * P[r1] * tp(fp, True) >= 0.5 * T[r1] / m * tp(fp, False)
    pf = _unit_chance(first, st, rule, newfac=lambda up, rr, lp_begun, lp_in: 0.5 * P[rr] * lp_begun + 0.5 * T[rr] / m * lp_in,
                      update=True, first_begun=likelier_begun)
    if last is None: return st["p"] * pf
    pl = _unit_chance(last, st, rule, newfac=lambda up, rr, lp_begun, lp_in: (0.5 * P[rr] + 0.5 * T[rr]) * lp_begun)
    return st["p"] * pf * pl
def _state(units, rule):
    """price units in order as chance() does, returning the running state (store, N, tables) and the chance"""
    st = {"store": {}, "N": 0, "p": 1.0, "tab": {True: [0.0] * K, False: [0.0] * K}, "tot": {True: 0, False: 0}}
    for u in units: st["p"] *= _unit_chance(u, st, rule, update=True)
    return st
def _unit_chance(u, st, rule, newfac=None, update=False, first_begun=True):
    store, N, tab, tot_t = st["store"], st["N"], st["tab"], st["tot"]
    def lp(ps, begun=True):
        if not PITCH_SIGN: return K ** -len(ps)
        q = 1.0
        for i, x in enumerate(ps): f = (i == 0 and begun); q *= (tab[f][x] + 0.5) / (tot_t[f] + K / 2)
        return q
    up, ul = tuple(x for x, _ in u), tuple(l for _, l in u)
    nf = newfac(up, len(u), lp(up, True), lp(up, False)) if newfac else lp(up) * 0.5 ** len(u)
    if rule == "sign":
        key = up; new = nf / (N + 1); tot = new; best, bp = None, 0.0; inpart = 0.0
        for s, c in store.items():
            ps = c / (N + 1) * given(up, s, K); tot += ps
            if ps > bp: best, bp = s, ps
        p = tot * signs(ul)
    else:
        key = u; new = nf * signs(ul) / (N + 1); tot = new; best, bp = None, 0.0; inpart = 0.0
        for s, c in store.items():
            sp, sl = tuple(x for x, _ in s), tuple(l for _, l in s)
            gw = 0.5 * whole(u, s) if rule != "inside" else whole(u, s)
            g = gw if rule == "inside" else gw + 0.25 * given(up, sp, K) * signs(ul) + 0.25 * (1.0 if ul == sl else 0.0) * lp(up)
            ps = c / (N + 1) * g; tot += ps
            score = c / (N + 1) * gw if rule == "both_kept" else ps
            if rule == "both_kept": inpart = max(inpart, ps - score)
            if score > bp: best, bp = s, score
        p = tot
    if update:
        floor = max(new, inpart) if rule == "both_kept" else new
        if best is not None and bp > floor: store[best] += 1
        else: store[key] = store.get(key, 0) + 1
        st["N"] += 1
        if PITCH_SIGN:
            for i, x in enumerate(up): f = (i == 0 and first_begun); tab[f][x] += 1; tot_t[f] += 1
    return p
