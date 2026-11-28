"""PREDICTION_bars_with_a_note.md.  python3 count_bars_with_a_note.py DIR -> RESULT_bars_with_a_note.json (DIR holds 55_s13/lyric55.song.json ...)"""
import json, sys, os, collections
import numpy as np
D = sys.argv[1]; HERE = os.path.dirname(os.path.abspath(__file__))
def sbin(x): return "under 2" if x < 2 else "2 to under 3" if x < 3 else "3 and over"
def read(ly, sd):
    j = json.load(open(f"{D}/{ly}_s{sd}/lyric{ly}.song.json")); sp = j["spec"]; ns = j["melody"]["notes"]; BAR = 36
    sung = {nm: sy for nm, _, sy in sp["sung"]}; held = set(n["on"] // BAR for n in ns)
    order = []; 
    for n in sorted(ns, key=lambda x: x["on"]):
        if n["sec"] not in order: order.append(n["sec"])
    by = collections.defaultdict(list)
    for n in ns: by[(n["sec"], n["line"])].append(n["on"])
    # a section's first bar: its first line's first note at or after... take from the engine's own arithmetic: the earliest note of line 0 is at or before the slot start; slot starts are found from the record's form
    form = j.get("form") or sp.get("form"); start = {}
    b = 0
    for nm, kind, bars in (j["form"] if "form" in j else []):
        start[nm] = b; b += bars
    lines = []; slotbars = set()
    for sec in order:
        s0 = start[sec]
        for i, sl in enumerate(sp["slots"][sec]):
            a = s0 + sum(sp["slots"][sec][:i]); bars = list(range(a, a + sl)); slotbars.update(bars); sil = [k for k, x in enumerate(bars) if x not in held]
            lines.append(dict(sec=sec, line=i, slot=sl, syl=len(sung[sec][i]), notes=len(by[(sec, i)]), silent=len(sil), silent_last=sum(k == sl - 1 for k in sil), silent_first=sum(k == 0 for k in sil), bin=sbin(len(sung[sec][i]) / sl)))
    spill = len(held - slotbars); tot = dict(slot_bars=len(slotbars), silent=sum(l["silent"] for l in lines), spill=spill, bars_with_a_note=len(held)); tot["identity"] = tot["slot_bars"] - tot["silent"] + tot["spill"] == tot["bars_with_a_note"]
    return lines, tot
out = {"picks": {}}; L = {}
for ly in ("55", "49"):
    for sd in (13, 14, 15): L[(ly, sd)], out["picks"][f"{ly} seed {sd}"] = read(ly, sd)
allv = [l for v in L.values() for l in v]
out["silent bars a line, by slot length and syllables a slot bar (all six picks)"] = {f"{sl} bars, {b}": dict(lines=len(v), mean_silent=round(float(np.mean([l["silent"] for l in v])), 3)) for sl in (1, 2, 3, 4) for b in ("under 2", "2 to under 3", "3 and over") for v in [[l for l in allv if l["slot"] == sl and l["bin"] == b]] if v}
ts = sum(l["silent"] for l in allv); out["silent bars: last bar of the slot, share"] = round(sum(l["silent_last"] for l in allv) / ts, 3) if ts else None; out["silent bars: first bar of the slot, share"] = round(sum(l["silent_first"] for l in allv) / ts, 3) if ts else None
fit = [l for (ly, sd), v in L.items() if ly == "55" for l in v]; tab = {}
for l in fit: tab.setdefault((l["slot"], l["bin"]), []).append(l["silent"])
tab = {k: float(np.mean(v)) for k, v in tab.items()}; glob_ = float(np.mean([l["silent"] for l in fit])); spill55 = float(np.mean([out["picks"][f"55 seed {sd}"]["spill"] / len(L[("55", sd)]) for sd in (13, 14, 15)]))
out["rule from song 55's picks"] = dict(mean_silent={f"{k[0]} bars, {k[1]}": round(v, 3) for k, v in tab.items()}, spill_a_line=round(spill55, 4)); out["laid on song 49's picks"] = {}
for sd in (13, 14, 15):
    v = L[("49", sd)]; t = out["picks"][f"49 seed {sd}"]; pred = t["slot_bars"] - sum(tab.get((l["slot"], l["bin"]), glob_) for l in v) + spill55 * len(v)
    out["laid on song 49's picks"][f"seed {sd}"] = dict(predicted=round(pred, 1), true=t["bars_with_a_note"], off_in_100=round(100 * (pred - t["bars_with_a_note"]) / t["bars_with_a_note"], 1))
out["mark met"] = all(abs(v["off_in_100"]) <= 4 for v in out["laid on song 49's picks"].values()) and all(t["identity"] for t in out["picks"].values())
json.dump(out, open(os.path.join(HERE, "RESULT_bars_with_a_note.json"), "w"), indent=1); print(json.dumps(out, indent=1))
