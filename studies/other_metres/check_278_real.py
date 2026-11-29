"""PREDICTION_278_formula_source.md: do the formula's two terms hold in real worded songs?  python3 studies/other_metres/check_278_real.py -> CHECK_278_real.json
In the tune check a syllable's time before the next is capped at one bar (settled before the run: a rest between lines should not swamp the term)."""
import os, sys, json, re, random
from multiprocessing import Pool
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..", "words"), os.path.join(HERE, "..", "..", "lib", "luthier"), os.path.join(HERE, "..", "..", "lib", "carol")]
def tune(a):
    path, metre = a
    import mxl_words as MW, lyricsearch as LS
    try: root = MW.strip_ns(MW.load_xml(path))
    except Exception: return None
    for part in root.findall("part"):
        syl = []; div = 1.0; T0 = 0.0
        for meas in part.findall("measure"):
            t = 0.0; mx = 0.0
            for el in meas:
                if el.tag == "attributes":
                    d = el.find("divisions")
                    if d is not None: div = float(d.text)
                elif el.tag == "backup": t -= float(el.findtext("duration")) / div
                elif el.tag == "forward": t += float(el.findtext("duration")) / div
                elif el.tag == "note":
                    if el.find("grace") is not None: continue
                    dur = float(el.findtext("duration") or 0) / div
                    if el.find("chord") is not None: continue
                    on = t; t += dur; mx = max(mx, t)
                    if (el.findtext("voice") or "1") != "1" or el.find("rest") is not None or el.find("pitch") is None: continue
                    for l in el.findall("lyric"):
                        tx = (l.findtext("text") or "").strip()
                        if tx and re.search(r"[A-Za-z]", tx): syl.append(dict(pos=on, at=T0 + on, tx=re.sub(r"[^A-Za-z']", "", tx), sy=l.findtext("syllabic") or "single")); break
            T0 += mx if mx > 0 else (3.0)
        if len(syl) >= 20: break
    else: return None
    word = []; 
    for s in syl:
        word.append(s)
        if s["sy"] in ("single", "end"):
            txt = "".join(x["tx"] for x in word).lower()
            try: r = LS.syllables(txt)
            except Exception: r = None
            if r and len(r) == len(word):
                for x, y in zip(word, r): x["st"] = bool(y[2])
            word = []
    bar = 3.0
    def W(p):
        p = round(p * 12) % 36
        if p == 0: return 3
        if metre == "6/8": return 2 if p == 18 else 1
        return 2 if p in (12, 24) else 1
    rd = [i for i, s in enumerate(syl) if "st" in s]
    if len(rd) < 40: return None
    w = np.array([W(syl[i]["pos"]) for i in rd], float); g = np.array([min(bar, syl[i + 1]["at"] - syl[i]["at"]) * 2 if i + 1 < len(syl) and syl[i + 1]["at"] > syl[i]["at"] else np.nan for i in rd]); st = np.array([syl[i]["st"] for i in rd])
    if st.sum() < 5 or (~st).sum() < 5: return None
    def terms(s): a = np.where(s, w, -(w - 1)).mean(); ok = ~np.isnan(g); b = np.where(s[ok], g[ok], -g[ok]).mean(); return a, b
    real = terms(st); rng = np.random.default_rng(278); sh = np.array([terms(rng.permutation(st)) for _ in range(200)])
    return dict(metre=metre, syllables=len(rd), strong_on_strong=float(real[0]), its_shuffles_median=float(np.median(sh[:, 0])), above_1=bool(real[0] > np.median(sh[:, 0])), long_on_strong=float(real[1]), shuffles_median_2=float(np.median(sh[:, 1])), above_2=bool(real[1] > np.median(sh[:, 1])), stressed_share=float(st.mean()))
if __name__ == "__main__":
    import count_pdmx_sung as CP, pdmx_words as PW
    d = PW.selection(); jobs = [(c, True, l, os.path.join(PW.D, "x", p.lstrip("./"))) for c, l, p in zip(d.cat, d.license, d.mxl) if os.path.exists(os.path.join(PW.D, "x", p.lstrip("./")))]
    with Pool(4) as pool: rows = pool.map(CP.one, jobs, chunksize=40)
    todo = [(j[3], r["metre"]) for j, r in zip(jobs, rows) if r and r["eng"] and r["metre"] in ("6/8", "3/4")]
    with Pool(4) as pool: T = [t for t in pool.map(tune, todo, chunksize=10) if t]
    out = {}
    for m in ("6/8", "3/4"):
        v = [t for t in T if t["metre"] == m]
        out[m] = dict(tunes=len(v), strong_syllables_on_strong_places=dict(above_its_shuffles_in_100=round(100 * float(np.mean([t["above_1"] for t in v])), 1), holds=bool(np.mean([t["above_1"] for t in v]) >= 0.75), real_median=round(float(np.median([t["strong_on_strong"] for t in v])), 3), shuffled_median=round(float(np.median([t["its_shuffles_median"] for t in v])), 3)),
                      long_on_strong=dict(above_its_shuffles_in_100=round(100 * float(np.mean([t["above_2"] for t in v])), 1), holds=bool(np.mean([t["above_2"] for t in v]) >= 0.75), real_median=round(float(np.median([t["long_on_strong"] for t in v])), 3), shuffled_median=round(float(np.median([t["shuffles_median_2"] for t in v])), 3)), stressed_share_median=round(float(np.median([t["stressed_share"] for t in v])), 3))
    for k in ("strong_syllables_on_strong_places", "long_on_strong"): out[k + " holds in both metres"] = bool(out["6/8"][k]["holds"] and out["3/4"][k]["holds"])
    json.dump(out, open(os.path.join(HERE, "CHECK_278_real.json"), "w"), indent=1); print(json.dumps(out, indent=1))
