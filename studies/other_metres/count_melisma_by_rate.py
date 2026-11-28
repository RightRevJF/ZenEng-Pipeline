"""PREDICTION_melisma_by_rate.md.  python3 studies/other_metres/count_melisma_by_rate.py -> RESULT_melisma_by_rate.json"""
import os, sys, re, glob, json
import numpy as np
from scipy.stats import spearmanr
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "words"))
import parse_words as PW
def song(path):
    spines = None; meter = None; t = 0.0; stamps = []; lines = []; cur = None; syl = []; newline = False
    for line in open(path, encoding="utf-8", errors="replace"):
        line = line.rstrip("\n")
        if not line or line.startswith("!"): continue
        toks = line.split("\t")
        if line.startswith("**"): spines = toks[:]; continue
        if spines is None: continue
        if line.startswith("*"):
            if any(x in ("*^", "*v", "*-", "*+", "*x") for x in toks): spines = PW.update_spines(spines, toks); continue
            for x in toks:
                m = re.match(r"^\*M(\d+)/(\d+)$", x)
                if m: meter = (int(m.group(1)), int(m.group(2)))
            continue
        if line.startswith("="): continue
        if len(toks) != len(spines): continue
        try: ki = spines.index("**kern"); si = spines.index("**silbe", ki)
        except ValueError: continue
        ti = spines.index("**timestamp") if "**timestamp" in spines else None; phi = spines.index("**phrase") if "**phrase" in spines else None
        k = toks[ki]; s = toks[si]; step = PW.dur(k) if k != "." and PW.dur(k) else 0.0
        if ti is not None and toks[ti] not in (".", ""):
            try: stamps.append((t, float(toks[ti])))
            except ValueError: pass
        if phi is not None and toks[phi] == "newline": newline = True
        if k != "." and not k.startswith("r") and "r" != k.strip("0123456789.") and re.search(r"[a-gA-G]", k):
            tie = k.endswith("]") or k.endswith("_")
            if tie or s in ("_", "."):
                if syl and (tie or s == "_"): syl[-1]["end"] = t + step
                if s == "_" and not tie and syl: syl[-1]["n"] += 1
            else:
                syl.append(dict(on=t, end=t + step, n=1, m44=meter == (4, 4), new=newline, bar=None)); newline = False
        t += step
    return syl, stamps
rows = []
for f in sorted(glob.glob(PW.D + "/Billboard/Data/*.hum")):
    syl, stamps = song(f); s4 = [x for x in syl if x["m44"]]
    if len(s4) < 50: continue
    sq = [(b[1] - a[1]) / (b[0] - a[0]) for a, b in zip(stamps, stamps[1:]) if b[0] - a[0] > 0 and b[1] > a[1]]
    if len(sq) < 3: continue
    spq = float(np.median(sq)); lines = []; cur = []
    for x in s4:
        if x["new"] and cur: lines.append(cur); cur = []
        cur.append(x)
    if cur: lines.append(cur)
    rates = [len(l) / ((l[-1]["end"] - l[0]["on"]) * spq) for l in lines if len(l) >= 4 and l[-1]["end"] > l[0]["on"]]
    if len(rates) < 5: continue
    bars = {}
    for x in s4: bars[int(x["on"] // 4)] = bars.get(int(x["on"] // 4), 0) + 1
    rows.append(dict(song=os.path.basename(f).split(".")[0], share=100.0 * sum(x["n"] >= 2 for x in s4) / len(s4), rate=float(np.median(rates)), syl_a_bar=float(np.median(list(bars.values()))), sec_a_bar=4 * spq))
sh = np.array([r["share"] for r in rows]); rt = np.array([r["rate"] for r in rows]); out = dict(songs=len(rows), share_quartiles=[round(float(x), 1) for x in np.percentile(sh, [25, 50, 75])], rate_quartiles=[round(float(x), 2) for x in np.percentile(rt, [25, 50, 75])], seconds_a_bar_quartiles=[round(float(x), 2) for x in np.percentile([r["sec_a_bar"] for r in rows], [25, 50, 75])])
for k, nm in (("rate", "syllables a second"), ("syl_a_bar", "syllables a bar"), ("sec_a_bar", "seconds a bar")):
    c = spearmanr(sh, [r[k] for r in rows]); out["spearman, share against " + nm] = dict(rho=round(float(c[0]), 3), p=float("%.3g" % c[1]))
o = np.argsort(rt); n = len(o); out["thirds by syllable rate"] = [dict(songs=len(ix), rate_from_to=[round(float(rt[ix].min()), 2), round(float(rt[ix].max()), 2)], share_quartiles=[round(float(x), 1) for x in np.percentile(sh[ix], [25, 50, 75])]) for ix in (o[:n // 3], o[n // 3:2 * n // 3], o[2 * n // 3:])]
json.dump(out, open(os.path.join(HERE, "RESULT_melisma_by_rate.json"), "w"), indent=1); print(json.dumps(out, indent=1))
