"""one_calculation.py: least cost and most probable are one calculation (made-up tunes only).

A listener that names a tune as units (a unit is new, or a unit met before) is a
probability over (tune, cuts).  The cost of the tune under one set of cuts is
-log2 of that probability.  This script checks, by counting every set of cuts:

  1  note by note:  the sum of the costs paid as each note is heard, plus the cost
     of being told the tune has ended, equals -log2 of the sum over all cuts.
  2  best cut:      least cost over cuts = that sum's cost + (-log2 of the best cut's chance)
  3  on average:    the cost averaged over the cuts' chances = that sum's cost + H(cut | heard)
  4  a sign (a long note) enters as one more factor: its log-odds added at each gap.
  5  two alphabets held together cost at most one bit more than the cheaper.

Nothing here is an instrument.  No song is opened.  K, the price of a new unit and the
sign's two chances are stated numbers for the worked example, not fitted to anything.
"""
import itertools, math

K = 4            # pitch classes in the made-up tune: a new note costs log2 K = 2 bits


def cost_units(units):
    """Bits for a tune cut into these units, heard in order.
    A unit met before costs log2((N+1)/count); a new one costs log2(N+1), then each
    note log2 K, then one bit a note for 'goes on' / 'ends here' (N = units so far)."""
    store, n, bits = {}, 0, 0.0
    for u in units:
        if u in store:
            bits += math.log2((n + 1) / store[u])
        else:
            bits += math.log2(n + 1) + len(u) * math.log2(K) + len(u)
        store[u] = store.get(u, 0) + 1
        n += 1
    return bits


def cuts_of(tune):
    """Every way of cutting the tune: a tuple of gaps (1 = cut) for the gaps between notes."""
    for gaps in itertools.product((0, 1), repeat=len(tune) - 1):
        units, start = [], 0
        for i, g in enumerate(gaps):
            if g:
                units.append(tuple(tune[start:i + 1])); start = i + 1
        units.append(tuple(tune[start:]))
        yield gaps, units


def sign_bits(gaps, longs, p_end, p_in):
    """Bits for the notes' lengths given the cuts: a long note has chance p_end where a
    unit ends and p_in inside one.  (The last note ends a unit under every cut.)"""
    bits = 0.0
    for i, is_long in enumerate(longs):
        ends = (i == len(longs) - 1) or gaps[i] == 1
        p = p_end if ends else p_in
        bits += -math.log2(p if is_long else 1 - p)
    return bits


def table(tune, longs=None, p_end=0.75, p_in=0.25):
    rows = []
    for gaps, units in cuts_of(tune):
        c = cost_units(units)
        if longs is not None:
            c += sign_bits(gaps, longs, p_end, p_in)
        rows.append((c, gaps, units))
    total = sum(2.0 ** -c for c, _, _ in rows)
    mix = -math.log2(total)
    post = [(2.0 ** -c) / total for c, _, _ in rows]
    H = -sum(p * math.log2(p) for p in post if p > 0)
    avg = sum(p * c for p, (c, _, _) in zip(post, rows))
    best = min(range(len(rows)), key=lambda i: rows[i][0])
    gap_post = [sum(p for p, (_, g, _) in zip(post, rows) if g[i]) for i in range(len(tune) - 1)]
    return dict(rows=rows, mix=mix, post=post, H=H, avg=avg, best=best, gap_post=gap_post)


def prefix_prob(tune, t):
    """Chance of hearing the first t notes (the tune may go on): the sum over every cut of
    the closed part, times the chance that the open stretch begins the next unit."""
    tot = 0.0
    for j in range(t):                       # the open stretch is notes j..t-1
        head, u = tune[:j], tuple(tune[j:t])
        heads = [((), [])] if j == 0 else list(cuts_of(head))
        for _, units in heads:
            store = {}
            for x in units:
                store[x] = store.get(x, 0) + 1
            n = len(units)
            p_closed = 2.0 ** -cost_units(units) if units else 1.0
            p_open = sum(cnt for s, cnt in store.items() if s[:len(u)] == u) / (n + 1)
            p_open += (1.0 / (n + 1)) * K ** -len(u) * 0.5 ** (len(u) - 1)
            tot += p_closed * p_open
    return tot


def show(name, tune, longs=None):
    T = table(tune, longs)
    print("\n%s   tune %s%s" % (name, " ".join(map(str, tune)),
                               "" if longs is None else "   long notes at " + " ".join(str(i + 1) for i, l in enumerate(longs) if l)))
    order = sorted(range(len(T['rows'])), key=lambda i: T['rows'][i][0])
    for i in order[:4]:
        c, gaps, units = T['rows'][i]
        print("   %7.3f bits   chance %.3f   %s" % (c, T['post'][i], " | ".join(" ".join(map(str, u)) for u in units)))
    c_best = T['rows'][T['best']][0]
    print("   all cuts summed: %.3f bits.  Best cut: %.3f = %.3f + %.3f (-log2 of its chance)"
          % (T['mix'], c_best, T['mix'], -math.log2(T['post'][T['best']])))
    print("   averaged over the cuts' chances: %.3f = %.3f + H(cut | heard) %.3f" % (T['avg'], T['mix'], T['H']))
    print("   chance of a cut at each gap: " + " ".join("%.2f" % g for g in T['gap_post']))
    assert abs(c_best - T['mix'] + math.log2(T['post'][T['best']])) < 1e-9
    assert abs(T['avg'] - T['mix'] - T['H']) < 1e-9
    return T


if __name__ == "__main__":
    # by hand (IDEA_one_calculation.md, part 4): the tune 0 1 0 1
    for units in ([(0, 1), (0, 1)], [(0, 1, 0, 1)], [(0,), (1,), (0,), (1,)]):
        print("by hand  %-22s %.3f bits" % (" | ".join(" ".join(map(str, u)) for u in units), cost_units(units)))
    T = show("A", [0, 1, 0, 1])

    # 1  note by note = all cuts summed
    tune = [0, 1, 0, 1]
    prev, paid = 1.0, []
    for t in range(1, len(tune) + 1):
        p = prefix_prob(tune, t); paid.append(-math.log2(p / prev)); prev = p
    told = -math.log2(2.0 ** -T['mix'] / prev)
    print("   paid note by note: " + " ".join("%.3f" % x for x in paid) + "; told it has ended: %.3f; sum %.3f"
          % (told, sum(paid) + told))
    assert abs(sum(paid) + told - T['mix']) < 1e-9

    # a longer made-up tune, without and with the sign
    tune = [0, 1, 2, 0, 1, 2, 3, 3]
    show("B", tune)
    show("B with long notes", tune, longs=[0, 0, 1, 0, 0, 1, 0, 1])
    show("B with the long notes misplaced", tune, longs=[0, 1, 0, 0, 1, 0, 0, 1])

    # 5  two alphabets held together
    for a, b in ((40.0, 31.0), (31.0, 31.0), (12.0, 57.0)):
        m = -math.log2(0.5 * 2 ** -a + 0.5 * 2 ** -b)
        print("alphabets at %.0f and %.0f bits, held together: %.3f (at most %.0f + 1)" % (a, b, m, min(a, b)))
        assert m <= min(a, b) + 1 + 1e-12
    print("\nall identities hold")
