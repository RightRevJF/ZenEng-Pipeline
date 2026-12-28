"""The law of the first note (deep reading, IDEA_the_first_note_is_not_always_a_beginning; forecast of 06:00 and 07:07:
on the fifteen-note row, begun late, at least 70% of true borders; on the tunes as they stand, no more than 15 points lost),
run ONCE beside the pair as counted at 07:01 (both, kept + learned pitch sign), at one level (every cutting, units of at
most 8, K = 7, no length sign told), the cheapest reading's cuts. Built as declared at 07:5x (lengths_units.law_chance)."""
import itertools, json, math, sys
import lengths_units as LU
LU.K = 7; LU.SIGN = [0.5, 0.5]; LU.PITCH_SIGN = True; SCALE = [0, 200, 400, 500, 700, 900, 1100]
def cheapest(tune, law):
    n = len(tune); best = (1e18, None)
    for gaps in itertools.product((0, 1), repeat=n - 1):
        units, a = [], 0
        for i, g in enumerate(gaps):
            if g: units.append(tuple(tune[a:i + 1])); a = i + 1
        units.append(tuple(tune[a:]))
        if max(len(u) for u in units) > 8: continue
        p = LU.law_chance(units, "both_kept") if law else LU.chance(units, "both_kept")
        b = -math.log2(p)
        if b < best[0]: best = (b, gaps)
    return best
D = json.load(open(sys.argv[1])); res = {}
for late in (False, True):
    for law in (False, True):
        tb = [0, 0]; ot = [0, 0]
        for tu in D["tunes"]:
            tune = [(SCALE.index(int(round(x[1]))), 0) for x in tu["notes"]]
            if late: tune = tune[1:]
            true = (3, 7, 11) if late else (4, 8, 12)
            b, g = cheapest(tune, law); cuts = {i + 1 for i, x in enumerate(g) if x}
            for k in range(1, len(tune)):
                if k in true: tb[0] += k in cuts; tb[1] += 1
                else: ot[0] += k in cuts; ot[1] += 1
        res[(late, law)] = (100 * tb[0] / tb[1], 100 * ot[0] / ot[1])
        print(f"{'first note removed' if late else 'border tunes      '} | the pair {'WITH the law   ' if law else 'without the law'}: true borders {tb[0]}/{tb[1]} = {res[(late, law)][0]:.0f}%; other gaps {ot[0]}/{ot[1]} = {res[(late, law)][1]:.0f}%", flush=True)
l = res[(True, True)][0]; d = res[(False, False)][0] - res[(False, True)][0]
print(f"\nFORECAST begun late, with the law, at least 70% of true borders: {l:.0f}%: {'HOLDS' if l >= 70 else 'FAILS'}")
print(f"FORECAST on the tunes as they stand, no more than 15 points lost: {d:+.0f} points lost: {'HOLDS' if d <= 15 else 'FAILS'}")
