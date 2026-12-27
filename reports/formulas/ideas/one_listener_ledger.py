"""one_listener_ledger.py: the ledger of THE_ONE_STATE as arithmetic on the readings (formulas' row of step 3).

It takes a function  readings(tune, longs, t) -> [(bits, gaps), ...]  : the readings the listener still holds after
note t, each with its cost in bits and its cuts (gaps[i] = 1 if a unit ends at note i + 1; the last gap says whether
a unit ends at note t or goes on).  That is the interface agreed with research vectors (26 Dec 23:59), whose module
one_listener_readings.py supplies it.  Nothing here prices a note: every figure below is read from the readings.

  PAID(t)      the fall in -log2 of the readings' summed chances when note t is heard
  END NOW(t)   the summed chances of the readings in which a unit ends at note t
  CUT(i, t)    the same for each earlier gap i; SETTLED = those past one half
  PENDING(t)   the entropy of the readings' chances
  OPEN(t), KEPT(t)   averaged over the readings: the price of the open unit's unexplained notes; the bits to spell the store
  HELD(t)      KEPT + OPEN + PENDING
  FORETOLD(t)  the rest of the tune to a listener beginning with nothing at t, less its cost to this one   (after)
  TOLD END, BEST CUT, PAID IN ALL                                                                           (after)
  SECOND HEARING, LEARNED   second_hearing(): the tune twice over less the tune once; LEARNED = the whole - that   (after)
  UNDERSTOOD and ROTE are not here: they need a store with units taken out, which no sum of readings gives.
  Forced cuts are counted by the instrument that makes them (research vectors' listeners), not by this ledger.

Its own check (run this file): fed the exact readings of one_state_walk.py, it must give that script's figures.
Made-up tunes only.  No song is opened.  This is a piece of the instrument, not yet the instrument.
"""
import math


def ledger(readings, tune, longs, K, foretold=True):
    per = math.log2(K) + 1
    n, rows, z_prev, zs = len(tune), [], 1.0, []
    for t in range(1, n + 1):
        R = readings(tune, longs, t)
        w = [(2.0 ** -b, g) for b, g in R]
        z = sum(x for x, _ in w); zs.append(z)
        paid = -math.log2(z / z_prev); z_prev = z
        end_now = sum(x for x, g in w if g[t - 1]) / z
        cut = [sum(x for x, g in w if g[i]) / z for i in range(t)]
        pending = -sum((x / z) * math.log2(x / z) for x, _ in w if x > 0)
        kept = opn = 0.0
        for x, g in w:
            k, o = kept_open(tune, g, t, per)
            kept += (x / z) * k; opn += (x / z) * o
        rows.append(dict(t=t, paid=paid, end_now=end_now, cut=cut, settled=[i + 1 for i in range(t) if cut[i] > 0.5],
                         pending=pending, open=opn, kept=kept, held=kept + opn + pending))
    closed = [(x, g) for x, g in w if g[n - 1]]
    zc = sum(x for x, _ in closed)
    best_x, best_g = max(closed)
    out = dict(rows=rows, paid_in_all=-math.log2(zs[-1]), told_end=-math.log2(zc / zs[-1]),
               whole=-math.log2(zc), best_cut=best_g, best_bits=-math.log2(best_x),
               pending_at_end=-sum((x / zc) * math.log2(x / zc) for x, _ in closed if x > 0))
    if foretold:
        for r in rows:
            t = r["t"]
            rest_here = out["whole"] + math.log2(zs[t - 1])          # what this listener pays from note t + 1 on, told end included
            alone = whole_cost(readings, tune[t:], longs[t:])       # the same notes to a listener beginning with nothing
            r["foretold"] = alone - rest_here
    return out


def second_hearing(readings, tune, longs):
    """The tune heard a second time by the listener that has just heard it once and been told it ended: the cost of the
    tune twice over, the cut between the two hearings told, less the cost of the tune once.  Read from the readings
    alone: every reading of the first hearing is still held when the second begins, each at its chance.
    (one_state_walk.py's second hearing begins with what the BEST cut kept, one reading only.  This is the sum.)"""
    n = len(tune)
    R = readings(tune + tune, longs + longs, 2 * n)
    twice = -math.log2(sum(2.0 ** -b for b, g in R if g[n - 1] and g[-1]))
    return twice - whole_cost(readings, tune, longs)


def whole_cost(readings, tune, longs):
    if not tune:
        return 0.0
    R = readings(tune, longs, len(tune))
    return -math.log2(sum(2.0 ** -b for b, g in R if g[-1]))


def kept_open(tune, gaps, t, per):
    units, start = [], 0
    for i in range(t - 1):
        if gaps[i]:
            units.append(tuple(tune[start:i + 1])); start = i + 1
    u = tuple(tune[start:t])
    if gaps[t - 1]:
        units.append(u); u = ()
    kinds = set(units)
    kept = sum(len(x) * per for x in kinds)
    explained = any(len(x) > len(u) and x[:len(u)] == u for x in kinds)
    return kept, (0.0 if (not u or explained) else len(u) * per)


def show(name, L, tune, longs):
    print("\n%s   tune %s   long notes at %s" % (name, " ".join(map(str, tune)),
                                              " ".join(str(i + 1) for i, l in enumerate(longs) if l) or "none"))
    print("   note    PAID  END NOW  PENDING    OPEN    KEPT    HELD  FORETOLD  SETTLED")
    for r in L["rows"]:
        print("   %4d %7.3f  %7.2f  %7.3f %7.3f %7.3f %7.3f  %8.3f  %s" % (
            r["t"], r["paid"], r["end_now"], r["pending"], r["open"], r["kept"], r["held"], r.get("foretold", float("nan")),
            " ".join(map(str, r["settled"])) or "-"))
    print("   paid in all %.3f + told it has ended %.3f = %.3f; best cut %.3f; pending at the end %.3f"
          % (L["paid_in_all"], L["told_end"], L["whole"], L["best_bits"], L["pending_at_end"]))


if __name__ == "__main__":
    # the check: the exact readings of one_state_walk.py, put into the agreed shape
    import one_state_walk as W
    from one_calculation import K

    def exact(tune, longs, t):
        return sorted((-math.log2(w), g) for g, w in W.weights(tune, longs, t).items() if w > 0)

    worst = 0.0
    for tune, longs in (([0, 1, 2, 0, 1, 2, 3, 3], [0, 0, 1, 0, 0, 1, 0, 1]), ([0, 1, 2, 0, 1, 2, 3, 3], [0] * 8),
                        ([0, 1, 2, 0, 1, 2, 3, 3], [0, 1, 0, 0, 1, 0, 0, 1]), ([0, 2, 1, 3, 2, 0, 3, 1], [0, 0, 1, 0, 0, 1, 0, 1])):
        L = ledger(exact, tune, longs, K)
        prev = 1.0
        for r in L["rows"]:
            t = r["t"]; Wt = W.weights(tune, longs, t); z = sum(Wt.values())
            ko = [W.kept_open(tune, g, t) for g in Wt]
            mine = dict(paid=-math.log2(z / prev), end_now=sum(w for g, w in Wt.items() if g[t - 1]) / z,
                        pending=-sum((w / z) * math.log2(w / z) for w in Wt.values() if w > 0),
                        kept=sum((w / z) * k for (k, _), w in zip(ko, Wt.values())),
                        open=sum((w / z) * o for (_, o), w in zip(ko, Wt.values())))
            prev = z
            worst = max(worst, max(abs(mine[k] - r[k]) for k in mine))
            fore = W.full_cost(tune[t:], longs[t:]) - (W.full_cost(tune, longs) - sum(x["paid"] for x in L["rows"][:t]))
            worst = max(worst, abs(fore - r["foretold"]))
        if tune[-1] == 3 and longs[2] == 1:
            show("the page's walk", L, tune, longs)
    print("\nthe ledger on the readings against one_state_walk.py, four tunes, every figure: worst difference %.1e bits" % worst)
    assert worst < 1e-9

    # the second hearing by the sum, beside the walk's (begun with what the best cut kept, read along that cut alone)
    print("\n   tune / long notes                     the whole   second (sum)  learned   second (best cut)  learned")
    for tune, longs in (([0, 1, 2, 0, 1, 2, 3, 3], [0, 0, 1, 0, 0, 1, 0, 1]), ([0, 1, 2, 0, 1, 2, 3, 3], [0] * 8),
                        ([0, 2, 1, 3, 2, 0, 3, 1], [0, 0, 1, 0, 0, 1, 0, 1]), ([0, 2, 1, 3, 2, 0, 3, 1], [0] * 8)):
        L = ledger(exact, tune, longs, K, foretold=False)
        sec = second_hearing(exact, tune, longs)
        best = W.second_hearing(tune, longs, L["best_cut"])
        print("   %s / %s   %9.3f   %11.3f  %7.3f   %17.3f  %7.3f" % (" ".join(map(str, tune)), "".join(map(str, longs)),
              L["whole"], sec, L["whole"] - sec, best, L["whole"] - best))
        assert sec > 0 and sec < L["whole"]
