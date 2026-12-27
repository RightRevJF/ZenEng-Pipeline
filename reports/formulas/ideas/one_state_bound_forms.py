"""one_state_bound_forms.py: how a fresh seven-note line is held under three ways the bound could act (the maintainer's ruling 3 of 27 Dec 04:10).
Made-up tune only.  No song is opened.
A fresh seven-note line (seven pitch classes, no signs, one level), heard note by note under C_hold = 17 bits,
with the bound acting in three ways.  How is the line held when it ends?
  crude: a reading is given up if its own open unit's new notes cost more than C_hold
  sum, by the dearest: (the dearest open unit among the readings held) + Pending <= C_hold
  sum, by the average: (the open unit's price averaged over the readings held) + Pending <= C_hold
When the load passes the bound, the least probable readings are given up first (a reading that could not be held
even alone goes before any other)."""
import sys, math
import one_calculation as C, one_state_walk as W
C.K = 7; W.K = 7; W.P_END = W.P_IN = 0.5
PER = math.log2(7) + 1
def open_bits(g):
    """The new notes of the unit this reading has open at note t.  A unit that ends at t was held whole at t."""
    t = len(g)
    j = t - 1
    while j > 0 and not g[j - 1]: j -= 1
    return (t - j) * PER
def H(ws):
    z = sum(ws); return -sum((w / z) * math.log2(w / z) for w in ws if w > 0)
def run(tune, CH, form):
    longs = [0] * len(tune); held = None; peak = 0.0; dropped = 0.0
    for t in range(1, len(tune) + 1):
        Wt = W.weights(tune, longs, t)
        cand = {g: w for g, w in Wt.items() if held is None or g[:-1] in held}
        if form is not None:
            if form != 'avg0':
                cand = {g: w for g, w in cand.items() if open_bits(g) <= CH}      # cannot be held even alone
            order = sorted(cand, key=cand.get)                                    # least probable first
            def load(c):
                ws = list(c.values()); z = sum(ws)
                if form == 'crude': return 0.0
                o = max(open_bits(g) for g in c) if form == 'max' else sum(w / z * open_bits(g) for g, w in c.items())
                return o + H(ws)
            z0 = sum(cand.values())
            while len(cand) > 1 and load(cand) > CH:
                g = order.pop(0); cand.pop(g)
            dropped = max(dropped, 1 - sum(cand.values()) / z0)
        ws = list(cand.values()); z = sum(ws)
        peak = max(peak, sum(w / z * open_bits(g) for g, w in cand.items()) + H(ws))
        held = set(cand)
    end = {g: w for g, w in cand.items() if g[-1]}; z = sum(end.values())
    def cuts(g): return ' | '.join(str(x) for x in [b - a for a, b in zip([0] + [i + 1 for i in range(len(g) - 1) if g[i]], [i + 1 for i in range(len(g) - 1) if g[i]] + [len(g)])])
    top = sorted(end.items(), key=lambda x: -x[1])[:6]
    return peak, dropped, [(cuts(g), w / z) for g, w in top], {k: sum(w for g, w in end.items() if cuts(g) == k) / z for k in ('7', '3 | 4', '4 | 3', '2 | 5', '5 | 2')}
tune = [0, 2, 1, 4, 3, 6, 5]
for name, form in (('no bound', None), ('crude', 'crude'), ('THE SUM AS RULED 27 Dec 07:03 (dearest Open, no H, only readings over the bound given up)', 'crude'),
                   ('formulas\' two definitions, overruled (H added, any reading given up)', 'max'), ('sum, by the average', 'avg'), ('sum, by the average, no first step', 'avg0')):
    peak, dropped, top, w = run(tune, 17.0, form)
    print('%s\n    peak average load %.2f; most chance given up at one note %.2f' % (name, peak, dropped))
    print('    held at the end: ' + '; '.join('%s %.2f' % x for x in top))
    print('    whole %.2f   3|4 %.2f   4|3 %.2f   2|5 %.2f   5|2 %.2f' % (w['7'], w['3 | 4'], w['4 | 3'], w['2 | 5'], w['5 | 2']))
