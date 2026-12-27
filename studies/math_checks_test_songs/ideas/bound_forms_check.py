"""bound_forms_check.py (test songs, 27 Dec): formulas' one_state_bound_forms.py (branch formulas, 37ea18b6), with test songs'
two definitions of 05:25 added as further forms.  Made-up tune only.  No song is opened.  Read-only of formulas' work:
nothing of formulas' is changed; this copy lives in test songs' folder.
To run: put formulas' one_calculation.py and one_state_walk.py (branch formulas, same commit) beside this file.
Added forms:
  ts   : load = max over the readings held of that reading's Open (+ Pending, nil at one level); NO H term;
         when over C_hold, give up least probable first ONLY among readings whose own load is over C_hold
  tsH  : as ts, with H(cut | heard) added to the load (to show the H term's part)
  noH  : formulas' 'max' with H taken out, any reading given up least probable first (to show the giving-up rule's part)
Output of 27 Dec, under formulas' tune [0, 2, 1, 4, 3, 6, 5]: see bound_forms_check.out.txt.
"""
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
                o = max(open_bits(g) for g in c) if form in ('max','ts','tsH','noH') else sum(w / z * open_bits(g) for g, w in c.items())
                return o if form in ('ts','noH') else o + H(ws)
            z0 = sum(cand.values())
            while len(cand) > 1 and load(cand) > CH:
                if form in ('ts','tsH'):
                    over = [g for g in order if g in cand and open_bits(g) > CH]
                    if not over: break
                    g = over[0]; order.remove(g); cand.pop(g)
                else:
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
for name, form in (('no bound', None), ('crude', 'crude'), ('sum, by the dearest', 'max'), ('sum, by the average', 'avg'), ('sum, by the average, no first step', 'avg0'), ('TS: max Open, no H, over-bound only', 'ts'), ('TS, with H added', 'tsH'), ('max Open, no H, any reading dropped', 'noH')):
    peak, dropped, top, w = run(tune, 17.0, form)
    print('%-20s peak average load %.2f; most chance given up at one note %.2f' % (name, peak, dropped))
    print('    held at the end: ' + '; '.join('%s %.2f' % x for x in top))
    print('    whole %.2f   3|4 %.2f   4|3 %.2f   2|5 %.2f   5|2 %.2f' % (w['7'], w['3 | 4'], w['4 | 3'], w['2 | 5'], w['5 | 2']))
