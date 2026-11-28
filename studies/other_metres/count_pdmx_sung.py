"""PREDICTION_pdmx_sung.md.  python3 studies/other_metres/count_pdmx_sung.py -> RESULT_pdmx_sung.json"""
import os, sys, re, json, collections
from multiprocessing import Pool
import numpy as np
from scipy.stats import spearmanr
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [os.path.join(HERE, "..", "words")]
import pdmx_words as PW, mxl_words as MW, score_words as SW
def one(a):
    cat, tagged, lic, path = a
    try: root = MW.strip_ns(MW.load_xml(path))
    except Exception: return None
    for part in root.findall("part"):
        syl = []; nb = collections.Counter(); sig = None; bi = -1
        for meas in part.findall("measure"):
            bi += 1
            for el in meas:
                if el.tag == "attributes":
                    t = el.find("time")
                    if t is not None and t.find("beats") is not None: sig = f"{t.findtext('beats')}/{t.findtext('beat-type')}"
                elif el.tag == "note":
                    if (el.findtext("voice") or "1") != "1" or el.find("chord") is not None or el.find("grace") is not None or el.find("rest") is not None: continue
                    p = el.find("pitch")
                    if p is None: continue
                    midi = 12 * (int(p.findtext("octave")) + 1) + MW.STEP[p.findtext("step")] + int(float(p.findtext("alter") or 0)); tie = any(t.get("type") == "stop" for t in el.findall("tie")); ly = None
                    for l in el.findall("lyric"):
                        tx = l.findtext("text")
                        if tx and re.search(r"[A-Za-z]", tx): ly = tx.strip(); break
                    if ly is None:
                        if not syl: continue
                        if tie and syl[-1]["ps"][-1] == midi: continue
                        syl[-1]["ps"].append(midi); nb[bi] += 1; continue
                    syl.append(dict(ps=[midi], bar=bi, sig=sig, txt=ly)); nb[bi] += 1
        if len(syl) >= 20: break
    else: return None
    try: eng = bool(SW.english(MW.song_notes(path)))
    except Exception: eng = False
    sigs = collections.Counter(s["sig"] for s in syl); top, n = sigs.most_common(1)[0]
    if n < 0.8 * len(syl): top = "mixed"
    sb = collections.Counter(s["bar"] for s in syl)
    return dict(cat=cat, tagged=tagged, lic=lic, metre=top, syl=len(syl), share=100.0 * sum(len(set(s["ps"])) >= 2 for s in syl) / len(syl), syl_a_bar=len(syl) / len(sb), notes_a_bar=sum(nb.values()) / len(nb), eng=eng)
ENG = set("the and you i to a of in me my it is that on for with your be love we all so but not when do know no oh like he she they was his her our will this from have are what just can one never come go got out up down time day night heart away now if there see say".split())
q = lambda v: [round(float(x), 2) for x in np.percentile(v, [25, 50, 75])]
if __name__ == "__main__":
    d = PW.selection(); jobs = [(c, str(g) not in ("nan", "", "None") , l, os.path.join(PW.D, "x", p.lstrip("./"))) for c, g, l, p in zip(d.cat, d.genres, d.license, d.mxl) if os.path.exists(os.path.join(PW.D, "x", p.lstrip("./")))]
    with Pool(4) as pool: rows = [r for r in pool.imap_unordered(one, jobs, chunksize=40) if r]
    rows = [r for r in rows if r["eng"]]       # English as studies/words/score_words.english takes it
    for r in rows:
        if r["cat"] == "other classical" and not r["tagged"]: r["cat"] = "no genre tag"
    out = dict(selected=len(d), extracted=len(jobs), english_scores_read=len(rows), by_licence=dict(collections.Counter(r["lic"] for r in rows)), by_category_and_metre={}, factor_3_4_over_4_4={})
    cats = ["popular", "folk", "hymns and sacred", "other classical", "no genre tag"]; fac = []
    for c in cats:
        out["by_category_and_metre"][c] = {}
        for m in ("4/4", "3/4", "6/8"):
            v = [r for r in rows if r["cat"] == c and r["metre"] == m]
            if v: out["by_category_and_metre"][c][m] = dict(scores=len(v), melisma_share_quartiles=q([r["share"] for r in v]), syllables_a_bar_quartiles=q([r["syl_a_bar"] for r in v]), notes_a_bar_quartiles=q([r["notes_a_bar"] for r in v]))
        b = out["by_category_and_metre"][c]
        if "3/4" in b and "4/4" in b:
            ok = b["3/4"]["melisma_share_quartiles"][1] >= 2.0 and b["4/4"]["melisma_share_quartiles"][1] >= 2.0 and b["3/4"]["scores"] >= 30
            f = dict(readable=bool(ok), on_the_median=round(b["3/4"]["melisma_share_quartiles"][1] / b["4/4"]["melisma_share_quartiles"][1], 3) if b["4/4"]["melisma_share_quartiles"][1] else None, on_the_75th=round(b["3/4"]["melisma_share_quartiles"][2] / b["4/4"]["melisma_share_quartiles"][2], 3) if b["4/4"]["melisma_share_quartiles"][2] else None, six_eight_on_the_median=(round(b["6/8"]["melisma_share_quartiles"][1] / b["4/4"]["melisma_share_quartiles"][1], 3) if "6/8" in b and b["4/4"]["melisma_share_quartiles"][1] else None), six_eight_scores=b.get("6/8", {}).get("scores"))
            out["factor_3_4_over_4_4"][c] = f
            if ok: fac.append(f["on_the_median"])
    out["median_of_the_readable_categories_factors"] = round(float(np.median(fac)), 3) if fac else None; out["readable_categories"] = len(fac)
    t = [r for r in rows if r["metre"] == "3/4"]; tp = [r for r in t if r["cat"] == "popular"]
    for nm, v in (("3/4, all categories", t), ("3/4, popular", tp), ("4/4, all categories", [r for r in rows if r["metre"] == "4/4"])):
        c_ = spearmanr([r["share"] for r in v], [r["syl_a_bar"] for r in v]); out["spearman share against syllables a bar: " + nm] = dict(scores=len(v), rho=round(float(c_[0]), 3), p=float("%.3g" % c_[1]))
    cut = np.percentile([r["syl_a_bar"] for r in t], 75); dq = [r for r in t if r["syl_a_bar"] >= cut]; out["3/4 scores, densest quarter by syllables a bar"] = dict(scores=len(dq), syllables_a_bar_from=round(float(cut), 2), melisma_share_quartiles=q([r["share"] for r in dq]), notes_a_bar_quartiles=q([r["notes_a_bar"] for r in dq]), against_all_3_4_share_quartiles=q([r["share"] for r in t]), all_3_4_notes_a_bar_quartiles=q([r["notes_a_bar"] for r in t]))
    json.dump(out, open(os.path.join(HERE, "RESULT_pdmx_sung.json"), "w"), indent=1); print(json.dumps(out, indent=1))
