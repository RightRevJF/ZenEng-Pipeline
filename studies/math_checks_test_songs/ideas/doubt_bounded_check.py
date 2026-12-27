"""(Needs formulas' one_calculation.py and one_state_walk.py, branch formulas at 37ea18b6, beside it.)  doubt_bounded_check.py (test songs, 27 Dec): a count of test songs' proposal of 11:16 (DOUBT_BOUNDED_proposal_test_songs.md),
made AFTER its forecasts were committed (cc353fbd).  Made-up tunes only; one level; bare prices; formulas' one_calculation and
one_state_walk (branch formulas, 37ea18b6), with P_END = P_IN = 0.5, as in formulas' one_state_bound_forms.py.
The bound: Open (the dearest open unit among the readings held, at the fresh-note price log2 K + 1 a note) + Pending (H over the
readings held) <= C_hold = 17.  Readings whose own Open is over 17 are given up first (the ruled Open bound).  Then, while the
load is over 17: settle the OLDEST gap not yet settled at its likelier value (summed chance; tie: smaller load, then the cut),
give up the readings that disagree, renormalise.  Readings are extended note by note, so long records can be counted."""
import math, sys, random
import one_calculation as C, one_state_walk as W
C.K = 7; W.K = 7; W.P_END = W.P_IN = 0.5
PER = math.log2(7) + 1
CH = 17.0

def w_of(tune, longs, gaps):
    t = len(gaps); units, start = [], 0
    for i in range(t - 1):
        if gaps[i]:
            units.append(tuple(tune[start:i + 1])); start = i + 1
    u = tuple(tune[start:t])
    if gaps[t - 1]:
        w = 2.0 ** -W.cost_units(units + [u])
    else:
        store = {}
        for x in units: store[x] = store.get(x, 0) + 1
        n = len(units)
        w = 2.0 ** -W.cost_units(units) if units else 1.0
        on = sum(c for s, c in store.items() if len(s) > len(u) and s[:len(u)] == u) / (n + 1)
        on += (1.0 / (n + 1)) * W.K ** -len(u) * 0.5 ** len(u)
        w *= on
    for i in range(t):
        w *= W.sign(longs[i], gaps[i] == 1)
    return w

def open_bits(g):
    t = len(g); j = t - 1
    while j > 0 and not g[j - 1]: j -= 1
    return (t - j) * PER

def H(c):
    z = sum(c.values()); return -sum((w / z) * math.log2(w / z) for w in c.values() if w > 0)

def load(c): return max(open_bits(g) for g in c) + H(c)

def run(tune, bound=True):
    longs = [0] * len(tune); held = [()]; most = 1; settled = 0
    for t in range(1, len(tune) + 1):
        cand = {g + (b,): 0.0 for g in held for b in (0, 1)}
        cand = {g: w_of(tune, longs, g) for g in cand}
        if bound:
            kept = {g: w for g, w in cand.items() if open_bits(g) <= CH}
            cand = kept if kept else cand
            while len(cand) > 1 and load(cand) > CH:
                i = next((i for i in range(t) if len({g[i] for g in cand}) > 1), None)
                if i is None: break
                parts = {v: {g: w for g, w in cand.items() if g[i] == v} for v in (0, 1)}
                s = {v: sum(p.values()) for v, p in parts.items()}
                if abs(s[1] - s[0]) > 1e-15 * (s[0] + s[1]): v = 1 if s[1] > s[0] else 0
                else:
                    l0, l1 = load(parts[0]), load(parts[1]); v = 1 if l1 <= l0 else 0
                cand = parts[v]; settled += 1
        most = max(most, len(cand))
        held = list(cand)
    end = {g: w for g, w in cand.items() if g[-1]}; z = sum(end.values()) or 1.0
    def cuts(g): return ' | '.join(str(x) for x in [b - a for a, b in zip([0] + [i + 1 for i in range(len(g) - 1) if g[i]], [i + 1 for i in range(len(g) - 1) if g[i]] + [len(g)])])
    dist = {}
    for g, w in end.items(): dist[cuts(g)] = dist.get(cuts(g), 0) + w / z
    return most, settled, dist

tune = [0, 2, 1, 4, 3, 6, 5]
most, settled, dist = run(tune)
print('F2, formulas\' fresh seven-note tune %s, doubt bounded:' % tune)
print('   most readings held at one note %d; gaps settled %d' % (most, settled))
print('   held at the end: ' + '; '.join('%s %.2f' % kv for kv in sorted(dist.items(), key=lambda x: -x[1])[:6]))
print('   3|4 %.2f   4|3 %.2f' % (dist.get('3 | 4', 0), dist.get('4 | 3', 0)))
random.seed(0)
print('\nF1, fresh records at one level (each a random walk over 7 classes, no long notes), most readings held at any note:')
for n in (14, 28, 56):
    for k in range(3):
        tune = [random.randrange(7) for _ in range(n)]
        most, settled, _ = run(tune)
        print('   %2d notes, record %d: most held %4d; gaps settled %d' % (n, k + 1, most, settled))
print('\nThe same seven-note line heard again and again (56 notes), readings held after each note, stopped at note 24 (it doubles):')
tune = [0, 2, 1, 4, 3, 6, 5] * 8; longs = [0] * len(tune); held = [()]
for t in range(1, 25):
    cand = {g: w_of(tune, longs, g) for g in (h + (b,) for h in held for b in (0, 1))}
    kept = {g: w for g, w in cand.items() if open_bits(g) <= CH}; cand = kept if kept else cand
    while len(cand) > 1 and load(cand) > CH:
        i = next((i for i in range(t) if len({g[i] for g in cand}) > 1), None)
        if i is None: break
        parts = {v: {g: w for g, w in cand.items() if g[i] == v} for v in (0, 1)}
        s_ = {v: sum(p.values()) for v, p in parts.items()}
        v = 1 if s_[1] > s_[0] else 0
        if abs(s_[1] - s_[0]) <= 1e-15 * (s_[0] + s_[1]): v = 1 if load(parts[1]) <= load(parts[0]) else 0
        cand = parts[v]
    print('   note %2d: %7d readings held; Pending %.2f bits' % (t, len(cand), H(cand)))
    held = list(cand)
