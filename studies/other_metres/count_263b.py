"""PREDICTION_263b.md.  python3 studies/other_metres/count_263b.py RECORD.song.json ... -> RESULT_263b.json"""
import os, sys, json, gzip, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE]
import hooktheory_tables as HT
def measure(bars, whole=False):
    b = bars if whole else bars[:8]; units = [tuple(b[i:i + 2]) for i in range(0, len(b) - 1, 2)]
    if len(units) < 4: return None
    again = sum(units[i] in units[:i] for i in range(1, len(units))) / (len(units) - 1)
    return dict(again=again, one=len(set(units)) == 1, two_chords=len(set(c for x in b for c in x)) <= 2)
def summ(v): return dict(n=len(v), units_again_mean=round(float(np.mean([m["again"] for m in v])), 3), one_unit_throughout_share=round(float(np.mean([m["one"] for m in v])), 3), two_chords_or_fewer_share=round(float(np.mean([m["two_chords"] for m in v])), 3)) if v else None
D = json.load(gzip.open(HT.SRC)); songs = collections.defaultdict(lambda: collections.defaultdict(list))
for k, x in D.items():
    a = x["annotations"]; m = a["meters"]
    if len(m) != 1 or "HARMONY" not in x["tags"] or HT.left_out(x["hooktheory"]) or not a.get("harmony"): continue
    sig = (m[0]["beats_per_bar"], m[0]["beat_unit"])
    if sig not in ((4, 4), (3, 4)): continue
    bpb = sig[0]; h = sorted(a["harmony"], key=lambda c: c["onset"]); t0 = (h[0]["onset"] // bpb) * bpb; nb = int((h[-1]["offset"] - t0) // bpb); bars = []
    for i in range(nb):
        lo, hi = t0 + i * bpb, t0 + (i + 1) * bpb; pat = []
        for c in h:
            if c["onset"] < hi and c["offset"] > lo:
                tok = (c["root_pitch_class"], tuple(c["root_position_intervals"]))
                if not pat or pat[-1] != tok: pat.append(tok)
        bars.append(tuple(pat))
    mm = measure(bars)
    if mm: songs["%d/%d" % sig][(x["hooktheory"]["artist"], x["hooktheory"]["song"])].append(mm)
out = {"clips, first 8 bars (a song counted once: its first clip of 8 bars or more)": {sig: summ([v[0] for v in S.values()]) for sig, S in songs.items()}}
eng = collections.defaultdict(list); engw = collections.defaultdict(list); per = {}
for f in sys.argv[1:]:
    j = json.load(open(f)); nm = f.split("/")[-2]; per[nm] = {}
    for sec, bars in j["chords"].items():
        kind = "verse" if sec.startswith("Verse") else "chorus" if sec.startswith("Chorus") else None
        if not kind: continue
        bb = [tuple(b.split()) for b in bars]; m8 = measure(bb); mw = measure(bb, True)
        if m8: eng[kind].append(m8)
        if mw: engw[kind].append(mw)
        per[nm][sec] = dict(first_8=bars[:8], m8=m8)
out["engine, seen pop 3/4 picks, first 8 bars"] = {k: summ(v) for k, v in eng.items()}; out["engine, whole sections"] = {k: summ(v) for k, v in engw.items()}
ev = out["engine, seen pop 3/4 picks, first 8 bars"]["verse"]["one_unit_throughout_share"]; cl = out["clips, first 8 bars (a song counted once: its first clip of 8 bars or more)"]["3/4"]["one_unit_throughout_share"]
out["mark"] = dict(engine_verses_one_unit=ev, clips_3_4_one_unit=cl, loops_more=bool(ev > 2 * cl and ev - cl >= 0.10)); out["engine, by record"] = per
json.dump(out, open(os.path.join(HERE, "RESULT_263b.json"), "w"), indent=1); print(json.dumps({k: v for k, v in out.items() if k != "engine, by record"}, indent=1))
for nm, v in list(per.items())[:4]:
    for sec, d in v.items(): print(nm, sec, d["first_8"], d["m8"])
