"""run_p5.py: PREDICTION.md's rule. python3 run_p5.py <pdmx dir holding pairs_scores.pkl and ./mid/...> ; writes readings.json (outside), prints the table."""
import sys, os, json, hashlib, collections, statistics, warnings
import pandas as pd
from scipy.stats import binomtest
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..")); sys.path.insert(0, os.path.join(HERE, "..", "order_harmony"))
import midi_to_record as M, oh_measures as O
warnings.filterwarnings("ignore")
READ = ["PART_MOTION", "SUPPORT", "ENTRIES", "OFF_VOICE", "RANGE_SPREAD"]


def plain(rec):
    bar = rec["bar"]; parts = {k: v for k, v in rec["parts"].items() if isinstance(v, list) and v}
    nb = 1 + max([e["on"] for v in parts.values() for e in v] + [n["on"] for n in rec["melody"]["notes"]]) // bar
    sets = [frozenset(k for k, v in parts.items() if any(b * bar <= e["on"] < (b + 1) * bar for e in v)) for b in range(nb)]
    entries = sum(a != b for a, b in zip(sets, sets[1:])) / max(1, nb - 1)
    von = {n["on"] for n in rec["melody"]["notes"]}; acc = [e["on"] for k, v in parts.items() if "drum" not in k.lower() for e in v]
    off = sum(t not in von for t in acc) / len(acc) if acc else None
    med = [statistics.median([p for e in v for p in e["p"]]) for k, v in parts.items() if "drum" not in k.lower() and any(e.get("p") for e in v)]
    return dict(ENTRIES=entries, OFF_VOICE=off, RANGE_SPREAD=(max(med) - min(med)) if len(med) >= 2 else None, bars=nb)


def main(D):
    x = pd.read_pickle(os.path.join(D, "pairs_scores.pkl")); x = x[x.genres.fillna("") .str.contains("folk") == False]
    out = {}; refused = collections.Counter(); cache = os.path.join(D, "readings.json")
    if os.path.exists(cache): out = json.load(open(cache))
    for _, r in x.iterrows():
        if r.path in out: continue
        try:
            rec = M.convert(os.path.join(D, r.mid.lstrip("./")))
            if isinstance(rec, tuple): rec = rec[0]
            R = O.Rec(rec, "C", None); d = plain(rec); d["PART_MOTION"] = O.part_motion(R); d["SUPPORT"] = O.support(R)      # the two part readings do not use the key; MIDI carries none
            out[r.path] = d
        except SystemExit as e: refused[str(e)[:40]] += 1; out[r.path] = None
        except Exception as e: refused[type(e).__name__ + ": " + str(e)[:40]] += 1; out[r.path] = None
    json.dump(out, open(cache, "w"))
    x = x[[out.get(p) is not None for p in x.path]].copy(); x["fr"] = x.n_favorites / x.n_views
    for k in READ + ["bars"]: x[k] = [out[p].get(k) for p in x.path]
    x["npb"] = x.notes_per_bar
    print("scores read", len(x), "| refused", dict(refused.most_common(6)))
    res = {}
    for k in READ + ["n_tracks", "npb", "bars"]:
        for same in (False, True):
            T = {"A": [0, 0, 0], "B": [0, 0, 0]}; P = {"A": [0, 0], "B": [0, 0]}
            for sn, g in x.groupby("sn"):
                h = "A" if int(hashlib.md5(sn.encode()).hexdigest(), 16) % 2 == 0 else "B"; rows = g.to_dict("records"); r_ = w_ = 0
                for i in range(len(rows)):
                    for j in range(i + 1, len(rows)):
                        a, b = rows[i], rows[j]
                        if a["fr"] == b["fr"] or a[k] is None or b[k] is None or a[k] != a[k] or b[k] != b[k]: continue
                        if same and a["n_tracks"] != b["n_tracks"]: continue
                        hi, lo = (a, b) if a["fr"] > b["fr"] else (b, a)
                        if hi[k] > lo[k]: r_ += 1
                        elif hi[k] < lo[k]: w_ += 1
                P[h][0] += r_; P[h][1] += w_
                if r_ + w_: T[h][0 if r_ > w_ else 1 if w_ > r_ else 2] += 1
            res[(k, same)] = {h: dict(titles_right=T[h][0], titles_wrong=T[h][1], share=round(T[h][0] / max(1, T[h][0] + T[h][1]), 3),
                                      p=float(binomtest(T[h][0], T[h][0] + T[h][1]).pvalue) if T[h][0] + T[h][1] else None, pairs_share=round(P[h][0] / max(1, sum(P[h])), 3), pairs=sum(P[h])) for h in "AB"}
    print("| reading | same tracks only | A: titles right/wrong, share | B: titles right/wrong, share, p | pairs share A / B (pairs) |"); print("|---|---|---|---|---|")
    for (k, same), v in res.items():
        a, b = v["A"], v["B"]
        print(f"| {k} | {'yes' if same else 'no'} | {a['titles_right']}/{a['titles_wrong']}, {a['share']} | {b['titles_right']}/{b['titles_wrong']}, {b['share']}, p {b['p'] if b['p'] is None else round(b['p'],4)} | {a['pairs_share']} / {b['pairs_share']} ({a['pairs']}, {b['pairs']}) |")
    json.dump({f"{k}|{s}": v for (k, s), v in res.items()}, open(os.path.join(HERE, "result.json"), "w"), indent=1)


if __name__ == "__main__": main(sys.argv[1])
