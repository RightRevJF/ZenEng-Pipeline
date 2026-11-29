"""Notes only, for 749.284 (a chorus that lifts): in real hits, how far does the chorus sit over the verse? Hooktheory processed clips
(absolute pitch) joined one to one to Hooktheory_Raw's section label (json_api.section; raw outside the repo, CC BY-NC-SA 3.0). Per song with a
'Verse' clip and a 'Chorus' clip (labels exactly those, first of each): duration-weighted mean pitch, range and notes a bar of each; chorus minus
verse. Also by beats a bar. Octave slips between clips (different annotators) show as differences near +-12: reported with and without
|lift| > 9. Usage: python3 chorus_lift.py -> chorus_lift.json"""
import os, sys, json, gzip, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
P = json.load(gzip.open("/home/claude/dl/hooktheory/Hooktheory.json.gz")); RAW = json.load(gzip.open("/home/claude/dl/hookraw/H.json.gz"))
song = collections.defaultdict(dict)
for k, r in P.items():
    sec = ((RAW.get(k) or {}).get("json_api") or {}).get("section"); a = r["annotations"]
    if sec not in ("Verse", "Chorus"): continue
    ns = [(float(n["onset"]), float(n["offset"] - n["onset"]), 12 * (n.get("octave", 0) + 5) + n["pitch_class"]) for n in (a.get("melody") or []) if n.get("pitch_class") is not None and n["offset"] > n["onset"]]
    if len(ns) < 8: continue
    bpb = ((a.get("meters") or [{"beats_per_bar": 4}])[0].get("beats_per_bar") or 4)
    key = (r["hooktheory"]["artist"], r["hooktheory"]["song"])
    if sec not in song[key]:
        d = np.array([x[1] for x in ns]); p = np.array([x[2] for x in ns])
        bars = len(set(int(o // bpb) for o, _, _ in ns))
        song[key][sec] = dict(mean=float((d * p).sum() / d.sum()), range=int(p.max() - p.min()), npb=len(ns) / bars, bpb=bpb)
out = {}
for m in ("all", 4, 3, 6):
    L = [(s["Chorus"]["mean"] - s["Verse"]["mean"], s["Chorus"]["range"] - s["Verse"]["range"], s["Chorus"]["npb"] - s["Verse"]["npb"]) for s in song.values()
         if "Verse" in s and "Chorus" in s and (m == "all" or (s["Verse"]["bpb"] == m and s["Chorus"]["bpb"] == m))]
    if not L: continue
    A = np.array(L); ok = np.abs(A[:, 0]) <= 9
    q = lambda v: {f"p{x}": round(float(np.percentile(v, x)), 2) for x in (10, 25, 50, 75, 90)}
    out[str(m)] = dict(songs=len(A), lift_semitones=q(A[:, 0]), lift_without_octave_slips=q(A[ok, 0]), share_slips=round(float(1 - ok.mean()), 3),
                       share_chorus_higher=round(float((A[ok, 0] > 0).mean()), 3), share_lift_2_or_more=round(float((A[ok, 0] >= 2).mean()), 3), share_lift_4_or_more=round(float((A[ok, 0] >= 4).mean()), 3),
                       range_chorus_minus_verse=q(A[ok, 1]), notes_a_bar_chorus_minus_verse=q(A[ok, 2]))
json.dump(out, open(os.path.join(HERE, "chorus_lift.json"), "w"), indent=1); print(json.dumps(out, indent=1))
