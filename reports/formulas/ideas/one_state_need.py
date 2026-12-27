"""one_state_need.py: does "need in place of count" break THE_ONE_STATE's identities?  (Made-up tunes only.)

Test songs' offer of 26 Dec (admitted beside the page by the maintainer's ruling of 22:04): a unit's count is replaced
by its NEED, the sum over its meetings of (units met since) ** -d.  A unit met before then has chance need / (Z + 1),
with Z the sum of all needs, and a new one 1 / (Z + 1).  With d = 0 this is count over N + 1.

Checked here, by counting every set of cuts on every tune of up to five notes from three pitch classes:
  1  the chances stay proper: the chance of a beginning equals the sum of the chances of its one-note continuations.
     (That is what the page's identities 1 to 3 rest on.)
  2  what a unit met once, k units ago, spares when it comes back: S - d * log2 k, where S is its price when new.
  3  whether keeping a unit met once ever stops paying (it does not: the listener points further, it does not drop).
d = 0.77 is test songs' stated value.  Nothing here is an instrument.  No song is opened.
"""
import itertools, math

K = 3


def unit_chance(u, hist, d):
    """Chance of the next unit being u, given the units met so far (hist, in order).  Returns (met, new) parts."""
    n = len(hist)
    need = {}
    for i, s in enumerate(hist):
        need[s] = need.get(s, 0.0) + (n - i) ** -d
    Z = sum(need.values())
    return need, Z


def chance_closed(units, d):
    p = 1.0
    for j, u in enumerate(units):
        need, Z = unit_chance(u, units[:j], d)
        p *= need.get(u, 0.0) / (Z + 1) + (1.0 / (Z + 1)) * K ** -len(u) * 0.5 ** len(u)
    return p


def prefix_prob(tune, d):
    """Chance of hearing these notes as a beginning (the tune may go on)."""
    t = len(tune)
    if t == 0:
        return 1.0
    tot = 0.0
    for j in range(t):
        u = tuple(tune[j:t])
        head = tune[:j]
        for gaps in itertools.product((0, 1), repeat=max(j - 1, 0)):
            units, start = [], 0
            for i, g in enumerate(gaps):
                if g:
                    units.append(tuple(head[start:i + 1])); start = i + 1
            if j:
                units.append(tuple(head[start:]))
            need, Z = unit_chance(u, units, d)
            p_open = sum(v for s, v in need.items() if s[:len(u)] == u) / (Z + 1)
            p_open += (1.0 / (Z + 1)) * K ** -len(u) * 0.5 ** (len(u) - 1)
            tot += chance_closed(units, d) * p_open
    return tot


if __name__ == "__main__":
    for d in (0.0, 0.77):
        worst = 0.0
        for t in range(0, 5):
            for tune in itertools.product(range(K), repeat=t):
                here = prefix_prob(list(tune), d)
                nxt = sum(prefix_prob(list(tune) + [x], d) for x in range(K))
                worst = max(worst, abs(here - nxt) / here)
        print("d = %.2f: every beginning of up to four notes checked against its continuations; worst gap %.1e" % (d, worst))
    d, S = 0.77, 20.0
    print("\nwhat a unit met once, k units ago, spares when it comes back (S = %.0f bits; seven other units met once each):" % S)
    for k in range(1, 9):
        hist = ["u%d" % i for i in range(8)]
        target = hist[8 - k]
        need, Z = unit_chance(target, hist, d)
        met = -math.log2(need[target] / (Z + 1)); new = math.log2(Z + 1) + S
        print("   k = %d: met again %.2f bits, as new %.2f, spared %.2f = S - d*log2 k = %.2f" % (k, met, new, new - met, S - d * math.log2(k)))
    print("   the price of a NEW unit after eight met once: %.2f bits by need, %.2f by count" % (math.log2(Z + 1), math.log2(9)))
    print("\nkeeping a unit met once, k units ago: bits it is expected to spare a unit to come, against bits it costs the others")
    for k in (1, 8, 64, 512):
        need_u = k ** -d
        Zr = 3.0                                   # the needs of the rest, a made-up figure
        spare = need_u / (Zr + need_u + 1) * (S - d * math.log2(k))
        costs = math.log2((Zr + need_u + 1) / (Zr + 1))
        print("   k = %3d: spares %.4f, costs %.4f  -> %s" % (k, spare, costs, "kept" if spare > costs else "dropped"))
