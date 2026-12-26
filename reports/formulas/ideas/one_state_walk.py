"""one_state_walk.py: the one state, walked note by note on a made-up tune (for THE_ONE_STATE.md).

The listener of one_calculation.py (units new or met before; a long note has chance 3/4 at a
unit's end and 1/4 inside one), read from its state after every note, at that note's own time:

  PAID      -log2 of the chance it gave the note it then heard (pitch and length)
  END NOW   the chance that a unit ends at this note
  PENDING   H(cuts | heard so far), in bits
  OPEN      the price of the open unit's notes that no stored unit explains, averaged over the readings
  KEPT      the bits it takes to spell the store, averaged over the readings
  HELD      KEPT + OPEN + PENDING
  FORETOLD  the rest of the tune's cost to a listener beginning with nothing at this note,
            less its cost to this listener (read after the tune, about the state at this note)
  SETTLED   the gaps whose chance of a cut has passed one half (this note's own gap included)

and, at the end: told it has ended; a second hearing begun with what the best cut kept; learned;
what was spared; and learned split into understood (kept and met again) and rote (kept, never met again).
Every set of cuts is counted, so the figures are exact for this small listener.  It has one level
of units and one alphabet: the nest and the second alphabet are not built here.
No song is opened.  Nothing here is an instrument.
"""
import itertools, math
from one_calculation import K, cost_units

P_END, P_IN = 0.75, 0.25


def sign(is_long, ends):
    p = P_END if ends else P_IN
    return p if is_long else 1 - p


def weights(tune, longs, t):
    """For the first t notes: the chance of each pattern of cuts over gaps 1..t together with the
    notes heard.  Gap t says whether a unit ends at note t (1) or goes on (0)."""
    out = {}
    for gaps in itertools.product((0, 1), repeat=t):
        units, start = [], 0
        for i in range(t - 1):
            if gaps[i]:
                units.append(tuple(tune[start:i + 1])); start = i + 1
        u = tuple(tune[start:t])
        if gaps[t - 1]:
            w = 2.0 ** -cost_units(units + [u])
        else:
            store = {}
            for x in units:
                store[x] = store.get(x, 0) + 1
            n = len(units)
            w = 2.0 ** -cost_units(units) if units else 1.0
            on = sum(c for s, c in store.items() if len(s) > len(u) and s[:len(u)] == u) / (n + 1)
            on += (1.0 / (n + 1)) * K ** -len(u) * 0.5 ** len(u)
            w *= on
        for i in range(t):
            w *= sign(longs[i], gaps[i] == 1)
        out[gaps] = w
    return out


def kept_open(tune, gaps, t):
    """For one reading of the first t notes: KEPT, the bits it takes to spell the units in its store
    (each kind once: log2 K and one bit for goes on / ends, a note); and OPEN, the same price for the
    notes of the open unit, unless a stored unit already begins that way (then nothing is open)."""
    units, start = [], 0
    for i in range(t - 1):
        if gaps[i]:
            units.append(tuple(tune[start:i + 1])); start = i + 1
    u = tuple(tune[start:t])
    per = math.log2(K) + 1
    if gaps[t - 1]:
        units.append(u); u = ()
    kept = sum(len(x) * per for x in set(units))
    explained = any(len(x) > len(u) and x[:len(u)] == u for x in set(units))
    return kept, (0.0 if (not u or explained) else len(u) * per)


def second_hearing(tune, longs, gaps, only_met_again=False, nothing=False):
    """The tune heard again by a listener that begins with the store the best cut kept
    (or with only the units that were met again in the first hearing; or with nothing,
    each unit priced as if it were the first thing heard)."""
    units, start = [], 0
    for i, g in enumerate(gaps):
        if g:
            units.append(tuple(tune[start:i + 1])); start = i + 1
    store, bits = {}, 0.0
    for u in units:
        store[u] = store.get(u, 0) + 1
    if only_met_again:
        store = {u: c for u, c in store.items() if c > 1}
    n = sum(store.values())
    for u in units:
        if nothing:
            bits += len(u) * math.log2(K) + len(u)
        elif u in store:
            bits += math.log2((n + 1) / store[u]); store[u] += 1; n += 1
        else:
            bits += math.log2(n + 1) + len(u) * math.log2(K) + len(u); store[u] = 1; n += 1
    for i in range(len(tune)):
        bits += -math.log2(sign(longs[i], gaps[i] == 1))
    return bits


def full_cost(tune, longs):
    """Paid in all plus told it has ended, for this stretch heard as a song of its own."""
    if not tune:
        return 0.0
    W = weights(tune, longs, len(tune))
    return -math.log2(sum(w for g, w in W.items() if g[-1]))


def walk(name, tune, longs):
    print("\n%s   tune %s   long notes at %s" % (name, " ".join(map(str, tune)),
                                              " ".join(str(i + 1) for i, l in enumerate(longs) if l) or "none"))
    print("   note  pitch long    PAID  END NOW  PENDING    OPEN    KEPT    HELD  FORETOLD  SETTLED (cut after notes)")
    prev, total = 1.0, 0.0
    whole = full_cost(tune, longs); rows = []
    for t in range(1, len(tune) + 1):
        W = weights(tune, longs, t)
        z = sum(W.values())
        paid = -math.log2(z / prev); total += paid; prev = z
        end_now = sum(w for g, w in W.items() if g[t - 1]) / z
        pend = -sum((w / z) * math.log2(w / z) for w in W.values() if w > 0)
        settled = [i + 1 for i in range(t) if sum(w for g, w in W.items() if g[i]) / z > 0.5]
        ko = [kept_open(tune, g, t) for g in W]
        kept = sum((w / z) * k for (k, _), w in zip(ko, W.values()))
        opn = sum((w / z) * o for (_, o), w in zip(ko, W.values()))
        rows.append((t, paid, end_now, pend, settled, kept, opn))
    for t, paid, end_now, pend, settled, kept, opn in rows:
        # FORETOLD: the rest of the tune to a listener beginning with nothing at t, less its cost to this one
        rest_here = whole - sum(r[1] for r in rows[:t])
        fore = full_cost(tune[t:], longs[t:]) - rest_here
        print("   %4d  %5d %4s %7.3f  %7.2f  %7.3f %7.3f %7.3f %7.3f  %8.3f  %s" % (
            t, tune[t - 1], "long" if longs[t - 1] else "", paid, end_now, pend, opn, kept, kept + opn + pend, fore,
            " ".join(map(str, settled)) or "-"))
    t = len(tune)
    closed = {g: w for g, w in W.items() if g[t - 1]}
    zc = sum(closed.values())
    told = -math.log2(zc / z)
    best = max(closed, key=closed.get)
    best_cost = -math.log2(closed[best])
    H = -sum((w / zc) * math.log2(w / zc) for w in closed.values())
    again = second_hearing(tune, longs, best)
    full = total + told
    assert abs(best_cost - full + math.log2(closed[best] / zc)) < 1e-9
    print("   paid in all %.3f + told it has ended %.3f = %.3f bits" % (total, told, full))
    print("   best cut costs %.3f = %.3f + %.3f; pending at the end %.3f bits" % (best_cost, full, best_cost - full, H))
    print("   a second hearing, begun with what the best cut kept: %.3f; learned %.3f" % (again, full - again))
    fresh = second_hearing(tune, longs, best, nothing=True)
    left = second_hearing(tune, longs, best, only_met_again=True)
    print("   new to a listener who keeps nothing %.3f; spared %.3f" % (fresh, fresh - full))
    print("   a second hearing with only what was met again: %.3f; understood %.3f; rote %.3f"
          % (left, full - left, (full - again) - (full - left)))
    return full, again


if __name__ == "__main__":
    tune = [0, 1, 2, 0, 1, 2, 3, 3]
    walk("B, long notes where the units end", tune, [0, 0, 1, 0, 0, 1, 0, 1])
    walk("B, no long notes", tune, [0, 0, 0, 0, 0, 0, 0, 0])
    walk("B, long notes inside the units", tune, [0, 1, 0, 0, 1, 0, 0, 1])
    walk("C, nothing comes back", [0, 2, 1, 3, 2, 0, 3, 1], [0, 0, 1, 0, 0, 1, 0, 1])
