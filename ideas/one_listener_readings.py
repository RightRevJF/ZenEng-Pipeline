"""Research vectors, 27 Dec (ORDER_one_listener step 3; formulas' interface of 26 Dec 23:5x): the readings the listener
still holds after each note, cheapest first, each with its cost in bits and its cuts, at THE_ONE_STATE's prices
(section 1), written independently of formulas' scripts:
- a unit met before: count / (N + 1); a new unit: 1 / (N + 1), then each note 1/K and 1/2 for "goes on" or "ends";
- an open unit (not yet ended) is priced as going on: the units met before that begin with it (their counts over N + 1)
  plus a new unit begun with it (1/(N+1) * K^-len * 2^-len);
- signs: a long note has chance p_end where a unit ends and p_in inside one. FIXED (3/4, 1/4) only for the decimal
  check against formulas' scripts (the maintainer's ruling of 00:06); LEARNED for the instrument (counts with half
  counts and n0 imagined ends, from the readings' own cuts, chance-weighted).
Every cut set is held (exact) for tunes of up to 12 notes; longer tunes keep the cheapest `beam` readings.
readings(tune, longs, t) -> list of (bits, gaps) for the first t notes, cheapest first; gaps[i] = 1 if a unit ends at
note i+1 (gap t is "ends here" or "goes on")."""
import itertools, math
def unit_bits(units, K):
    store, n, b = {}, 0, 0.0
    for u in units:
        b += math.log2((n + 1) / store[u]) if u in store else math.log2(n + 1) + len(u) * (math.log2(K) + 1)
        store[u] = store.get(u, 0) + 1; n += 1
    return b, store, n
def reading_bits(tune, longs, gaps, K, p_end, p_in):
    t = len(gaps); units, a = [], 0
    for i in range(t - 1):
        if gaps[i]: units.append(tuple(tune[a:i + 1])); a = i + 1
    u = tuple(tune[a:t])
    if gaps[t - 1]: b, _, _ = unit_bits(units + [u], K)
    else:
        b, store, n = unit_bits(units, K) if units else (0.0, {}, 0)
        on = sum(c for s, c in store.items() if len(s) > len(u) and s[:len(u)] == u) / (n + 1) + (1 / (n + 1)) * K ** -len(u) * 0.5 ** len(u)
        b += -math.log2(on)
    if p_end is not None:
        for i in range(t):
            p = p_end if gaps[i] else p_in
            b += -math.log2(p if longs[i] else 1 - p)
        return b
    # LEARNED (the instrument's form): each reading learns its own sign chances from its own past, one-way. At an end
    # (and inside a unit, apart), the chance that the note is long is (longs so far there + 1/2 + n0e) over (notes so
    # far there + 1 + n0e), a Beta(1/2, 1/2) prior plus n0 imagined long ends (n0e = n0 at ends, 0 inside).
    n0 = p_in if p_in is not None else 0.0
    cnt = {1: [0, 0], 0: [0, 0]}                     # [longs, all] at ends (1) and inside (0)
    for i in range(t):
        g = gaps[i]; a, m = cnt[g]; extra = n0 if g == 1 else 0.0
        p = (a + 0.5 + extra) / (m + 1 + extra)
        b += -math.log2(p if longs[i] else 1 - p)
        cnt[g][0] += longs[i]; cnt[g][1] += 1
    return b
def readings(tune, longs, t, K, p_end=0.75, p_in=0.25):
    """p_end = None: the LEARNED signs, with p_in then read as n0 (imagined long ends; 0 = nothing told)"""
    out = [(reading_bits(tune, longs, g, K, p_end, p_in), g) for g in itertools.product((0, 1), repeat=t)]
    return sorted(out)
def ledger(tune, longs, K, p_end=0.75, p_in=0.25):
    """Paid after each note, the told end, and the best cut, from the readings alone (formulas' arithmetic)"""
    Z = [1.0]; rows = []
    for t in range(1, len(tune) + 1):
        R = readings(tune, longs, t, K, p_end, p_in); z = sum(2.0 ** -b for b, g in R); Z.append(z)
        pend = -sum((2.0 ** -b / z) * math.log2(2.0 ** -b / z) for b, g in R if b < 1e9)
        rows.append((t, -math.log2(z / Z[-2]), sum(2.0 ** -b for b, g in R if g[-1]) / z, pend))
    R = readings(tune, longs, len(tune), K, p_end, p_in); z = Z[-1]; zend = sum(2.0 ** -b for b, g in R if g[-1])
    paid = -math.log2(z); told = -math.log2(zend / z); best = min(b for b, g in R if g[-1])
    return rows, paid, told, best
if __name__ == "__main__":
    tune = [0, 1, 2, 0, 1, 2, 3, 3]; longs = [False, False, True, False, False, True, False, True]
    rows, paid, told, best = ledger(tune, longs, K=4)
    print("formulas' worked tune 0 1 2 0 1 2 3 3, long notes at 3, 6 and 8, K = 4, signs fixed at 3/4 and 1/4")
    for t, pd, end, pe in rows: print(f"  note {t}: paid {pd:.3f}; chance a unit ends here {end:.3f}; pending {pe:.3f}")
    print(f"paid in all {paid:.3f}; told it has ended {told:.3f}; together {paid + told:.3f}; best cut {best:.3f} "
          f"(the page: 19.859, 0.284, 20.143, 20.905)")
    for n0 in (0.0, 1.0):
        rows, paid, told, best = ledger(tune, longs, K=4, p_end=None, p_in=n0)
        R = readings(tune, longs, len(tune), 4, None, n0); bg = [g for b, g in R if g[-1]][0]
        print(f"LEARNED signs, n0 = {n0:g}: paid in all {paid:.3f}; told end {told:.3f}; best cut {best:.3f}, ends after {[i + 1 for i, x in enumerate(bg) if x]}; "
              f"chance of an end at each note {' '.join(f'{r[2]:.2f}' for r in rows)}")
