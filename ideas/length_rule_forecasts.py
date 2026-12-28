"""Formulas' PROPOSAL_length_rule.md ("both, kept", forecasts 1-6 and 8 written before any count; the maintainer's order
of 05:11 ET: research vectors builds and runs once). Built in lengths_units.py (rule "both_kept", which reproduces formulas'
one_state_lengths.py on its two counted rows to the cent: 49.42 and 63.72 bits). One level, K = 16, cuts given, the
sign as told (3/4, 1/4), unless a forecast says otherwise. Units are made up here by fixed choices, printed."""
import itertools, math, json, sys, random
import lengths_units as LU
U = lambda ps, ls: tuple(zip(ps, ls))
def unit_costs(seq, rule):
    return [LU.bits(seq[:i + 1], rule) - (LU.bits(seq[:i], rule) if i else 0.0) for i in range(len(seq))]
def unrelated(ps, others):
    for o in others:
        if LU.given(ps, o, LU.K) > 0 or LU.given(o, ps, LU.K) > 0: return False
        if any(a == b for a, b in zip(ps, o)): return False      # not one or more notes in place in common
        if len(set(zip(ps, ps[1:])) & set(zip(o, o[1:]))): return False
    return True
rng = random.Random(28122026)
def fresh(n, taken):
    while True:
        ps = tuple(rng.randrange(LU.K) for _ in range(n))
        if len(set(ps)) == n and unrelated(ps, taken): return ps
R = (0, 0, 0, 1); X1 = (0, 4, 1, 6)
out = []
def say(s): print(s, flush=True); out.append(s)
# 1
taken = [X1]; lines = [X1]
for _ in range(5): p = fresh(4, taken); taken.append(p); lines.append(p)
seq = [U(p, R) for p in lines]; bk = unit_costs(seq, "both_kept"); sg = unit_costs(seq, "sign")
ok1 = all(18.2 <= x <= 19.0 for x in bk[1:])
say(f"F1 one rhythm {R}, six new lines {lines}: both,kept lines 2-6 {' '.join(f'{x:.2f}' for x in bk[1:])} (band 18.2-19.0): {'HOLDS' if ok1 else 'FAILS'}; as drafted {' '.join(f'{x:.2f}' for x in sg[1:])}")
# 2
S2 = fresh(4, [X1]); seq = [U(X1, R), U(S2, (0, 1, 0, 0)), U(X1, (1, 0, 0, 0)), U(X1, (1, 0, 0, 0))]
c4 = unit_costs(seq, "both_kept")[3]; c4b = unit_costs(seq, "both")[3]
say(f"F2 X1, a stranger {S2} (0,1,0,0), X1 in rhythm (1,0,0,0), the same again: fourth unit both,kept {c4:.2f} (band 3.8-5.5): {'HOLDS' if 3.8 <= c4 <= 5.5 else 'FAILS'}; 'both' as first written {c4b:.2f}")
# 3
taken = [X1]; ps = [X1]
for _ in range(3): p = fresh(4, taken); taken.append(p); ps.append(p)
rh = [(0, 0, 0, 1), (0, 1, 0, 0), (1, 0, 0, 0), (0, 0, 1, 0)]
seq = [U(p, r) for p, r in zip(ps, rh)]; bk = unit_costs(seq, "both_kept"); sg = unit_costs(seq, "sign")
d3 = [abs(a - b) for a, b in zip(bk[1:], sg[1:])]
say(f"F3 four strangers {ps} with rhythms {rh}: units 2-4 both,kept minus as drafted {' '.join(f'{x:+.2f}' for x in [a - b for a, b in zip(bk[1:], sg[1:])])} (within 0.2): {'HOLDS' if max(d3) <= 0.2 else 'FAILS'}")
# 4
FR = [fresh(4, [X1]) for _ in range(12)]; fi = [0]
def move(u, m):
    ps, ls = tuple(x for x, _ in u), tuple(l for _, l in u)
    if m == "same": return u
    if m == "one pitch": return U(ps[:3] + ((ps[3] + 3) % LU.K,), ls)
    if m == "one length": return U(ps, ls[:3] + (1 - ls[3],))
    if m == "another rhythm": return U(ps, (1 - ls[0],) + ls[1:3] + (1 - ls[3],))
    if m == "other pitches": p = FR[fi[0] % 12]; fi[0] += 1; return U(p, ls)
    if m == "backwards": return U(ps[::-1], ls[::-1])
    if m == "stranger": p = FR[fi[0] % 12]; fi[0] += 1; return U(p, (0, 1, 0, 0) if ls != (0, 1, 0, 0) else (0, 0, 1, 0))
MOVES = ["same", "one pitch", "one length", "another rhythm", "other pitches", "backwards", "stranger"]
worst_u, worst_r, nrows, bad = -1e9, -1e9, 0, []
A = U(X1, R)
for b2, m2 in itertools.product([0], MOVES):
    for b3, m3 in itertools.product([0, 1], MOVES):
        for b4, m4 in itertools.product([0, 1, 2], MOVES):
            fi[0] = 0; seq = [A]; seq.append(move(seq[b2], m2)); seq.append(move(seq[b3], m3)); seq.append(move(seq[b4], m4))
            bk, sg, ins = unit_costs(seq, "both_kept"), unit_costs(seq, "sign"), unit_costs(seq, "inside")
            du = max(b - min(s, i) for b, s, i in zip(bk, sg, ins)); dr = sum(bk) - min(sum(sg), sum(ins)); nrows += 1
            worst_u, worst_r = max(worst_u, du), max(worst_r, dr)
            if du > 2.2 or dr > 4: bad.append(((m2, b3, m3, b4, m4), round(du, 2), round(dr, 2)))
say(f"F4 {nrows} rows of four units from the moves: worst unit over the better control {worst_u:.2f} (at most 2.2), worst row {worst_r:.2f} (at most 4): {'HOLDS' if not bad else 'FAILS on ' + str(len(bad)) + ' rows, e.g. ' + str(bad[:3])}")
# 5 and 6: cuts not given, every reading held
def cut_chances(tune, rule, cap=None):
    n = len(tune); res = {}
    for gaps in itertools.product((0, 1), repeat=n - 1):
        units, a = [], 0
        for i, g in enumerate(gaps):
            if g: units.append(tuple(tune[a:i + 1])); a = i + 1
        units.append(tuple(tune[a:]))
        if cap and max(len(u) for u in units) > cap: continue
        res[gaps] = LU.chance(units, rule)
    return res
taken = []; ps = []
for _ in range(4): p = fresh(4, taken); taken.append(p); ps.append(p)
tune = [x for p in ps for x in U(p, R)]
for label, sign in (("F5 (no sign told: 1/2, 1/2)", [0.5, 0.5]), ("F6 (the sign told: 3/4, 1/4)", [0.75, 0.25])):
    LU.SIGN = sign; res = cut_chances(tune, "both_kept")
    phase = {f: tuple(1 if (i + 1 - f) % 4 == 0 else 0 for i in range(15)) for f in range(4)}
    pb = {f: -math.log2(res[g]) for f, g in phase.items()}
    others = min(-math.log2(p) for g, p in res.items() if g not in phase.values())
    spread = max(pb.values()) - min(pb.values()); margin = others - max(pb.values())
    if label.startswith("F5"):
        ok = spread <= 1 and margin >= 3
        say(f"{label} four new lines {ps} of rhythm {R}: the four phases {' '.join(f'{pb[f]:.2f}' for f in range(4))} bits (spread {spread:.2f}, at most 1); best uneven cutting {others:.2f} (margin {margin:.2f}, at least 3): {'HOLDS' if ok else 'FAILS'}")
    else:
        order = sorted(pb.values()); m6 = order[1] - pb[0] if pb[0] == order[0] else -(pb[0] - order[0])
        say(f"{label} same tune: phase after the long notes {pb[0]:.2f}, next phase {order[1] if pb[0]==order[0] else order[0]:.2f} (margin {m6:.2f}, at least 3; and it must beat every uneven cutting: best uneven {others:.2f}): {'HOLDS' if m6 >= 3 and others - pb[0] >= 3 else 'FAILS'}")
# 8: test songs' first twenty fresh tunes, unmarked, one level, K = 7, no sign told, units of at most 8 notes (as formulas' one_state_fresh_tunes.py)
LU.SIGN = [0.5, 0.5]; LU.K = 7; SCALE = [0, 200, 400, 500, 700, 900, 1100]
D = json.load(open(sys.argv[1])); r8 = []
for tu in D["tunes"]:
    if tu["pattern"] not in ("ABCA", "ABCC"): continue
    tune = [(SCALE.index(int(round(x[1]))), 0) for x in tu["notes"]]
    row = []
    for rule in ("sign", "both_kept"):
        res = cut_chances(tune, rule, cap=8); z = sum(res.values())
        row.append([sum(p for g, p in res.items() if g[k - 1]) / z for k in (4, 8, 12)])
    r8.append((tu["tune"], tu["pattern"], row))
    say(f"F8 tune {tu['tune']:2d} {tu['pattern']}: chance of a cut at 4, 8, 12: as drafted {' '.join(f'{x:.2f}' for x in row[0])} | both,kept {' '.join(f'{x:.2f}' for x in row[1])}")
a = sum(1 for t, p, row in r8 if p == "ABCA" and row[1][1] > 0.5); c = sum(1 for t, p, row in r8 if p == "ABCC" and row[1][0] > 0.5)
say(f"F8: A B C A with the cut at 8 over 1/2: {a} of 4 (at least 3); A B C C with the cut at 4 over 1/2: {c} of 3 (at least 2): {'HOLDS' if a >= 3 and c >= 2 else 'FAILS'}")
