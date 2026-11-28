"""PREDICTION_count_4.md: the share of syllables that take a further note, on the Wikifonia lead sheets by metre.  python3 -I studies/other_metres/count_4_melisma_leadsheets.py -> RESULT_count_4.json"""
import os, sys, json, glob, zipfile, re
import xml.etree.ElementTree as ET
from multiprocessing import Pool
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
def one(path):
    try:
        z = zipfile.ZipFile(path); nm = [n for n in z.namelist() if n.endswith(".xml") and not n.startswith("META-INF")][0]; root = ET.fromstring(z.read(nm))
    except Exception: return None
    part = root.find("part")
    if part is None: return None
    sigs = set(); seq = []
    for m in part.findall("measure"):
        for t in m.iter("time"):
            b, u = t.findtext("beats"), t.findtext("beat-type"); sigs.add((b, u))
        for n in m.findall("note"):
            if n.find("rest") is not None or n.find("grace") is not None or n.find("chord") is not None: continue
            if (n.findtext("voice") or "1") != "1": continue
            if any(t.get("type") == "stop" for t in n.findall("tie")): continue
            ly = [l for l in n.findall("lyric") if (l.get("number") or "1") == "1" and (l.findtext("text") or "").strip()]
            seq.append(1 if ly else 0)
    if len(sigs) != 1: return None
    sig = "/".join(sigs.pop())
    if sig not in ("3/4", "4/4", "6/8") or sum(seq) < 30: return None
    out = {}
    for lim in (1, 3, 10 ** 6):
        syl = sum(seq); mel = 0; i = 0
        while i < len(seq):
            if seq[i] == 1:
                j = i + 1
                while j < len(seq) and seq[j] == 0: j += 1
                if j < len(seq) and 0 < j - i - 1 <= lim: mel += 1
                i = j
            else: i += 1
        out[str(lim) if lim < 10 ** 6 else "any"] = 100.0 * mel / syl
    return sig, out
if __name__ == "__main__":
    files = sorted(glob.glob("/home/claude/corpus/choco/partitions/wikifonia/raw/*.mxl"))
    with Pool(4) as pool: rows = [r for r in pool.map(one, files, chunksize=50) if r]
    res = dict(files=len(files), read=len(rows), by_metre={})
    for sig in ("3/4", "4/4", "6/8"):
        v = [o for s, o in rows if s == sig]
        res["by_metre"][sig] = dict(songs=len(v), **{f"run limit {k}": dict(zip(("p25", "median", "p75", "mean", "share of songs with none"), [round(float(x), 2) for x in (*np.percentile([o[k] for o in v], [25, 50, 75]), np.mean([o[k] for o in v]), np.mean([o[k] == 0 for o in v]))])) for k in ("1", "3", "any")}) if v else dict(songs=0)
    k848 = (3.8, 8.6, 16.2); res["848_quartiles_4_4"] = k848
    for sig in ("3/4", "6/8"):
        a, b = res["by_metre"][sig], res["by_metre"]["4/4"]
        if a["songs"] and b["run limit 3"]["median"] > 0:
            res[f"factor {sig} over 4/4"] = {f"run limit {k}": {q: (round(a[f"run limit {k}"][q] / b[f"run limit {k}"][q], 3) if b[f"run limit {k}"][q] else None) for q in ("p25", "median", "p75", "mean")} for k in ("1", "3", "any")}
            f = res[f"factor {sig} over 4/4"]["run limit 3"]; res[f"deduced {sig} quartiles (848 x factor at its own quartile)"] = [round(x * f[q], 1) if f[q] else None for x, q in zip(k848, ("p25", "median", "p75"))]
    json.dump(res, open(os.path.join(HERE, "RESULT_count_4.json"), "w"), indent=1); print(json.dumps(res, indent=1))
