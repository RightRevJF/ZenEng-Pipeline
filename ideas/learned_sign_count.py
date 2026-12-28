"""The learned pitch sign beside "both, kept" (maintainer 06:12, point 3; deep reading's forecasts of 04:59 and 06:00),
run ONCE, at one level (every cutting, units of at most 8 notes, K = 7, no length sign told), the cheapest reading's cuts:
on test songs' twenty border tunes (tunes_border.json), and on the same twenty with the first note removed (test songs'
option (1), 06:21; true borders after 3, 7, 11). Four listeners: as drafted, as drafted + learned sign ("alone"),
both,kept, both,kept + learned sign ("the pair"). Forecasts: alone, true borders no more than 15 points above elsewhere;
the pair, at least 60% and at least 25 points above elsewhere; the pair on the late tunes, under 30% of true borders."""
import itertools, json, math, sys
import lengths_units as LU
LU.K = 7; LU.SIGN = [0.5, 0.5]; SCALE = [0, 200, 400, 500, 700, 900, 1100]
def cheapest(tune, rule):
    n = len(tune); best = (1e18, None)
    for gaps in itertools.product((0, 1), repeat=n - 1):
        units, a = [], 0
        for i, g in enumerate(gaps):
            if g: units.append(tuple(tune[a:i + 1])); a = i + 1
        units.append(tuple(tune[a:]))
        if max(len(u) for u in units) > 8: continue
        b = -math.log2(LU.chance(units, rule))
        if b < best[0]: best = (b, gaps)
    return best
D = json.load(open(sys.argv[1]))
CONFIGS = [("as drafted", "sign", False), ("alone (as drafted + learned sign)", "sign", True), ("both,kept", "both_kept", False), ("the pair (both,kept + learned sign)", "both_kept", True)]
res = {}
for late in (False, True):
    for name, rule, ps in CONFIGS:
        LU.PITCH_SIGN = ps; tb = [0, 0]; ot = [0, 0]
        for tu in D["tunes"]:
            tune = [(SCALE.index(int(round(x[1]))), 0) for x in tu["notes"]]
            if late: tune = tune[1:]
            true = (3, 7, 11) if late else (4, 8, 12)
            b, g = cheapest(tune, rule); cuts = {i + 1 for i, x in enumerate(g) if x}
            for k in range(1, len(tune)):
                if k in true: tb[0] += k in cuts; tb[1] += 1
                else: ot[0] += k in cuts; ot[1] += 1
        res[(late, name)] = (100 * tb[0] / tb[1], 100 * ot[0] / ot[1])
        print(f"{'first note removed' if late else 'border tunes      '} | {name:38s}: true borders cut {tb[0]}/{tb[1]} = {res[(late, name)][0]:.0f}%; other gaps {ot[0]}/{ot[1]} = {res[(late, name)][1]:.0f}%", flush=True)
a = res[(False, "alone (as drafted + learned sign)")]; p = res[(False, "the pair (both,kept + learned sign)")]; pl = res[(True, "the pair (both,kept + learned sign)")]
print(f"\nFORECAST alone, no more than 15 points above elsewhere: {a[0] - a[1]:+.0f} points: {'HOLDS' if a[0] - a[1] <= 15 else 'FAILS'}")
print(f"FORECAST the pair, at least 60% and 25 points above: {p[0]:.0f}%, {p[0] - p[1]:+.0f} points: {'HOLDS' if p[0] >= 60 and p[0] - p[1] >= 25 else 'FAILS'}")
print(f"FORECAST the pair begun late, under 30% of true borders: {pl[0]:.0f}%: {'HOLDS' if pl[0] < 30 else 'FAILS'}")
