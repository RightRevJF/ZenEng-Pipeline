"""749.300 mark 1: song 32's own lines against the living builds' same lines, on the judge's line-level scores (S1 to S7). Read before the judge picks.
Usage: check_300_hand_lines.py [builds]"""
import json, sys, os, collections
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "lib", "luthier"))
import design_spec as DS, design_judge as J, metre_engine as M
H = os.path.dirname(os.path.abspath(__file__)); L = json.load(open(f"{H}/song32/lyric32.json")); D = json.load(open(f"{H}/../../songs/p32/design.json"))
T = json.load(open(f"{H}/../../songs/p32/song32_notes.json")); ex = [l for l in T["lines"] if l["kind"] == "exact"]; keys = [(l["section"], l["line"] - 1) for l in ex]
spec, SY = DS.build(L, D); spec["keep_pool"] = True; E = M.Engine(spec); r = E.run(int(sys.argv[1]) if len(sys.argv) > 1 else 1000, spec["seed"]); ctx = dict(bar=E.BAR, beats=E.BEATS)
def tot(lines):
    t = collections.defaultdict(float); c = collections.defaultdict(int)
    for k, v in lines.items():
        for a, x in J.line_scores(v, spec["line_rules"].get(f"{k[0]}:{k[1]}", {}), ctx).items(): t[a] += x; c[a] += 1
    per = {a: t[a] / c[a] for a in t}; w = sum(J.W[a] for a in per); return sum(J.W[a] * per[a] for a in per) / w, per
hand = {}
for l in ex:
    sy = SY[l["section"]][l["line"] - 1]; ns = [n for n in l["notes"] if n.get("dur")]
    hand[(l["section"], l["line"] - 1)] = [dict(on=n["on"] * 6, dur=n["dur"] * 6, p=n["midi"], stress=sy[min(i, len(sy) - 1)][1]) for i, n in enumerate(ns)]
hs, hper = tot(hand); pool = []
for c in E._pool:
    Lc = collections.OrderedDict()
    for n in c["notes"]:
        if (n["sec"], n["line"]) in hand: Lc.setdefault((n["sec"], n["line"]), []).append(n)
    pool.append(tot(Lc)[0])
pool.sort(); q = lambda x: pool[int(x * (len(pool) - 1))]; rank = sum(1 for x in pool if x <= hs) / len(pool)
print(json.dumps(dict(lines=len(hand), living=len(pool), song_32_hand_lines=round(hs, 4), its_scores={k: round(v, 3) for k, v in hper.items()}, living_quartiles=[round(q(x), 4) for x in (0.25, 0.5, 0.75, 1.0)], share_of_living_at_or_under_the_hand_lines=round(rank, 3)), indent=1))
