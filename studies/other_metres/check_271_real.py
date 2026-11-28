"""749.271: the check on real 6/8 tunes, fixed in PREDICTION_271.md.  python3 studies/other_metres/check_271_real.py -> CHECK_271_real_6_8.json"""
import os, sys, json, re, collections
from multiprocessing import Pool
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..", "words")]
import derived_judge as DJ
def essen():
    from music21 import corpus, converter
    out = []
    for p in corpus.getComposer('essenFolksong'):
        try: op = converter.parse(p)
        except Exception: continue
        for sc in (op.scores if hasattr(op, 'scores') else [op]):
            ts = sc.recurse().getElementsByClass('TimeSignature')
            if not ts or any(t.ratioString != '6/8' for t in ts): continue
            ns = []
            for m in sc.recurse().getElementsByClass('Measure'):
                pad = 3.0 - float(m.barDuration.quarterLength) if False else 0.0
                short = 3.0 - float(m.duration.quarterLength) if (m.number in (0, None) or m.paddingLeft) else 0.0
                for n in m.notes:
                    if n.isChord or (n.tie is not None and n.tie.type in ("stop", "continue")): continue
                    ns.append((int(m.number or 0), float(n.offset) + float(m.paddingLeft or 0), n.pitch.midi))
            if len(ns) >= 16: out.append(ns)
    return out
def pdmx_one(path):
    import mxl_words as MW
    try: root = MW.strip_ns(MW.load_xml(path))
    except Exception: return None
    for part in root.findall("part"):
        ns = []; nly = 0; div = 1; bi = -1
        for meas in part.findall("measure"):
            bi += 1; t = 0.0; last = 0.0; blen = None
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
                    on = t; t += dur
                    if (el.findtext("voice") or "1") != "1" or el.find("rest") is not None: continue
                    p = el.find("pitch")
                    if p is None or any(x.get("type") == "stop" for x in el.findall("tie")): continue
                    midi = 12 * (int(p.findtext("octave")) + 1) + MW.STEP[p.findtext("step")] + int(float(p.findtext("alter") or 0))
                    if any((l.findtext("text") or "").strip() for l in el.findall("lyric")): nly += 1
                    ns.append([bi, on, midi, t])
            full = max([x[3] for x in ns if x[0] == bi], default=0.0)
            if 0 < full < 2.9 and bi == 0:                                   # a pickup bar: its notes lie at the bar's end
                for x in ns:
                    if x[0] == bi: x[1] += 3.0 - full
        if nly >= 20: return [(a, b, c) for a, b, c, _ in ns]
    return None
def summ(rows):
    o = dict(tunes=len(rows))
    for k in ("J1", "J2", "J3", "J4", "J5"):
        v = [r[k]["inside"] for r in rows if r[k]["inside"] is not None]; o[k] = dict(read=len(v), inside_in_100=round(100 * float(np.mean(v)), 1) if v else None, holds=bool(v and np.mean(v) >= 0.75))
    o["pass_all_five_in_100"] = round(100 * float(np.mean([r["passes"] for r in rows])), 1)
    d1 = collections.Counter((s["bars"], s["rhythms"]) for r in rows for s in r["J1"]["sections"]); o["J1_rhythms_by_bars_read"] = {str(n): {str(k): d1[(n, k)] for k in sorted(set(kk for nn, kk in d1 if nn == n))} for n in (8, 12, 16)}
    o["J4_share_quartiles"] = [round(float(x), 3) for x in np.percentile([r["J4"]["share"] for r in rows], [25, 50, 75, 90])]; o["J5_step_share_quartiles"] = [round(float(x), 3) for x in np.percentile([r["J5"]["step_share_of_moves"] for r in rows if r["J5"]["step_share_of_moves"] is not None], [10, 25, 50, 75])]; o["J2_range_quartiles"] = [float(x) for x in np.percentile([r["J2"]["range"] for r in rows], [10, 25, 50, 75])]
    return o
if __name__ == "__main__":
    out = {}; E = essen(); R = [DJ.read([t], "6/8") for t in E]; out["Essen 6/8"] = summ(R); RR = {"Essen 6/8": R}
    import count_pdmx_sung as CP, pdmx_words as PW
    d = PW.selection(); jobs = [(c, True, l, os.path.join(PW.D, "x", p.lstrip("./"))) for c, l, p in zip(d.cat, d.license, d.mxl) if os.path.exists(os.path.join(PW.D, "x", p.lstrip("./")))]
    with Pool(4) as pool: rows = pool.map(CP.one, jobs, chunksize=40)
    paths = [j[3] for j, r in zip(jobs, rows) if r and r["eng"] and r["metre"] == "6/8"]
    with Pool(4) as pool: T = [t for t in pool.map(pdmx_one, paths, chunksize=10) if t and len(t) >= 16]
    RR["PDMX 6/8, English, public domain or CC0"] = [DJ.read([t], "6/8") for t in T]; out["PDMX 6/8, English, public domain or CC0"] = summ(RR["PDMX 6/8, English, public domain or CC0"])
    for k in ("J1", "J2", "J3", "J4", "J5"): out[k + " holds in both sources"] = bool(out["Essen 6/8"][k]["holds"] and out["PDMX 6/8, English, public domain or CC0"][k]["holds"])
    left = [k for k in ("J1", "J2", "J3", "J4", "J5") if out[k + " holds in both sources"]]; out["quantities left in the judge"] = left
    out["passing every quantity left, in 100"] = {nm: round(100 * float(np.mean([all(r[k]["inside"] for k in left if r[k]["inside"] is not None) for r in rows])), 1) for nm, rows in RR.items()}; out["the judge holds"] = bool(all(v >= 50 for v in out["passing every quantity left, in 100"].values()))
    json.dump(out, open(os.path.join(HERE, "CHECK_271_real_6_8.json"), "w"), indent=1); print(json.dumps(out, indent=1))
