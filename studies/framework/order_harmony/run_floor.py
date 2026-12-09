"""run_floor.py: the J4 floor for oh_measures.py on our seven songs' T1 copies (rule in PREDICTION.md, committed first).

    python3 run_floor.py <luthier-v8-stage1 worktree> > result.json   (also writes table.md beside this file)
"""
import sys, os, json, glob, collections
from scipy.stats import binom
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import oh_measures as O

SCOPE = dict(DOWNBEAT_FIT="k1 k5 k6 k9a k9b k10 k12 k13", HELD_FIT="k1 k5 k6 k9a k9b k10 k12 k13", CADENCE="k1 k6 k9a k9b",
             LINE_END_HOLD="k5 k10", STRESS_BEAT="k5 k10", TOP_ON_STRESS="k4 k6 k12", RETURN_KEPT="k6 k7 k13",
             REFRAIN_CLIMB="k2 k3 k11", PART_CELLS="k8a k8b")
ALPHA = 0.005


def songs(L):
    P = "studies/production/rated_records/"
    return [("song52", L + P + "song52_the_room_next_door.record.json", None, None),
            ("song54", L + P + "song54_the_man_mama_prayed_id_be.record.json", None, None),
            ("song55", L + P + "song55_your_yard_man.record.json", None, None),
            ("song70", L + "songs/p80/lyric70.run.song.json", None, None),
            ("song76", L + "songs/p86/lyric76.run.song.json", None, None),
            ("gardener_V3", L + "studies/production/song32/fourteenth_reading.song.json", "Dm", {55: "D"}),
            ("gardener_original", L + "studies/framework/gardener_original.song.json", "Dm", {55: "D"})]


def main(L):
    L = L.rstrip("/") + "/"
    pairs = []
    for name, path, key, turns in songs(L):
        o = O.measure(O.load(path), key, turns)
        for f in sorted(glob.glob(L + f"studies/framework/degraded/{name}/{name}__*.json.gz")):
            tag = os.path.basename(f).split("__")[1].replace(".json.gz", "")
            kind = tag.rsplit("_s", 1)[0]; k = kind.split("_")[0]
            c = O.measure(O.load(f), key, turns)
            pairs.append(dict(song=name, copy=tag, k=k, orig=o, dam=c))
    res = {}
    for m in O.MEASURES + ["OH_COMPOSITE"]:
        ks = SCOPE.get(m, None)
        ks = ks.split() if ks else None
        rows = [p for p in pairs if (ks is None or p["k"] in ks)]
        right = wrong = tie = na = 0; byk = collections.defaultdict(lambda: [0, 0])
        for p in rows:
            a, b = p["orig"][m], p["dam"][m]
            if a is None or b is None: na += 1; continue
            ok = a > b + 1e-12
            right += ok; wrong += (b > a + 1e-12); tie += (abs(a - b) <= 1e-12)
            byk[p["k"]][0] += ok; byk[p["k"]][1] += 1
        n = right + wrong + tie
        sh = right / n if n else None
        pv = binom.sf(right - 1, n, 0.5) if n else None
        verdict = "no pairs" if not n else "PASS" if (sh >= 0.75 and pv < ALPHA) else "out" if sh < 0.60 else "unsettled"
        res[m] = dict(n=n, right=right, wrong=wrong, tie=tie, unread=na, share=sh, p=pv, verdict=verdict,
                      by_kind={k: dict(right=v[0], n=v[1]) for k, v in sorted(byk.items())})
    return pairs, res


if __name__ == "__main__":
    pairs, res = main(sys.argv[1])
    here = os.path.dirname(os.path.abspath(__file__))
    json.dump(dict(result=res, pairs=pairs), open(os.path.join(here, "result.json"), "w"), indent=1)
    with open(os.path.join(here, "table.md"), "w") as f:
        f.write("| measure | pairs | right | wrong | tie | share | p | verdict | by kind (right/n) |\n|---|---|---|---|---|---|---|---|---|\n")
        for m, r in res.items():
            bk = ", ".join(f"{k} {v['right']}/{v['n']}" for k, v in r["by_kind"].items())
            sh = "%.2f" % r["share"] if r["share"] is not None else "-"
            pv = "%.1e" % r["p"] if r["p"] is not None else "-"
            f.write(f"| {m} | {r['n']} | {r['right']} | {r['wrong']} | {r['tie']} | {sh} | {pv} | {r['verdict']} | {bk} |\n")
    print(open(os.path.join(here, "table.md")).read())
