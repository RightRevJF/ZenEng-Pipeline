"""Notes only (no outcome): real-song references for the maintainer's variety measure V (749.281).
V = different sung bar rhythms / bars that hold a sung note; a bar rhythm = the bar's (onset, duration clipped to the bar) pairs in 1/12 beat.
Hooktheory: every clip (a section, usually 8 to 16 bars), by metre (beats a bar 4, 3, 6), V within the clip, read by clip length.
Lakh (LPD-5 cleansed, 4/4, run 07's within-artist songs, first file): the skyline melody of the whole song: V over the whole song, and
'same 16 bars later' = share of sung bars whose exact notes (rhythm and pitch) equal the bar 16 bars earlier (a stand-in for verse 2 = verse 1).
Usage: python3 variety_real.py -> variety_real.json beside this file."""
import os, sys, json, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); E = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, E + "/run11/experiments"); sys.path.insert(0, E + "/run14/experiments")
import common11 as C11, lakh14 as L

def bars(notes, bpb):
    B = collections.defaultdict(list)
    for on, du, p in notes:
        b = int(on // bpb + 1e-9); s = on - b * bpb; d = min(du, bpb - s)
        B[b].append((int(round(s * 12)), int(round(d * 12)), int(p)))
    return B

def V(notes, bpb):
    B = bars(notes, bpb); rh = [tuple((s, d) for s, d, _ in sorted(v)) for v in B.values() if v]
    return (len(set(rh)) / len(rh), len(rh)) if rh else (np.nan, 0)

def same16(notes, bpb=4):
    B = bars(notes, bpb); ks = sorted(B); hit = tot = 0
    for b in ks:
        if b - 16 in B:
            tot += 1; hit += tuple(sorted(B[b])) == tuple(sorted(B[b - 16]))
    return hit / tot if tot else np.nan

def pct(v): v = np.array([x for x in v if np.isfinite(x)]); return dict(n=len(v), p10=float(np.percentile(v, 10)), p25=float(np.percentile(v, 25)), p50=float(np.percentile(v, 50)), p75=float(np.percentile(v, 75)), p90=float(np.percentile(v, 90))) if len(v) else None

out = dict(hooktheory={}, lakh={})
RAW = C11.C5.raw_clips(); by = collections.defaultdict(lambda: collections.defaultdict(list))
for k, a in RAW.items():
    bpb = ((a.get("meters") or [{"beats_per_bar": 4}])[0].get("beats_per_bar") or 4)
    ns = [(float(n["onset"]), float(n["offset"] - n["onset"]), 12 * (n.get("octave", 0) + 5) + n["pitch_class"]) for n in (a.get("melody") or []) if n.get("pitch_class") is not None and n["offset"] > n["onset"]]
    if len(ns) < 8: continue
    v, nb = V(ns, bpb); band = "8 bars or fewer" if nb <= 8 else ("9 to 16 bars" if nb <= 16 else "17+ bars")
    by[str(bpb)][band].append(v); by[str(bpb)]["all"].append(v)
for m, d in by.items(): out["hooktheory"][m] = {b: pct(v) for b, v in d.items()}
side = json.load(open("/home/claude/dl/run12/lakh_notes_side.json")); vs = []; s16 = []; nbars = []
for s in side:
    t, m = s["tids"][0], s["md5s"][0]
    try: ns = L.skyline(os.path.join(L.LPD, t[2], t[3], t[4], t, m + ".npz"))
    except Exception: continue
    if len(ns) < 32: continue
    v, nb = V(ns, 4); vs.append(v); nbars.append(nb); s16.append(same16(ns))
out["lakh"] = dict(V_whole_song=pct(vs), sung_bars=pct(nbars), same_16_bars_later=pct(s16))
json.dump(out, open(os.path.join(HERE, "variety_real.json"), "w"), indent=1)
for m, d in out["hooktheory"].items():
    for b, p in d.items(): print("Hooktheory", m, "beats a bar", b, {k: round(x, 2) for k, x in p.items()} if p else None)
for k, p in out["lakh"].items(): print("Lakh", k, {a: round(x, 2) for a, x in p.items()})
