"""Notes only, for 749.286 (the summit): in real hits, is the highest note sung once, where does it fall, which section holds it?
Hooktheory clips (absolute pitch) with section labels from the raw companion (outside the repo). Per clip: the highest pitch's count, the
position of its first occurrence (0 = start, 1 = end, by note index), whether it lands on a downbeat-ish strong place is not read. Per song with a
'Verse' and a 'Chorus' clip (octave slips |mean difference| > 9 left out): which holds the higher top note. Usage: python3 summit_real.py"""
import os, json, gzip, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
P = json.load(gzip.open("/home/claude/dl/hooktheory/Hooktheory.json.gz")); RAW = json.load(gzip.open("/home/claude/dl/hookraw/H.json.gz"))
clip = collections.defaultdict(lambda: dict(once=[], pos=[], n=0)); song = collections.defaultdict(dict)
for k, r in P.items():
    a = r["annotations"]; sec = ((RAW.get(k) or {}).get("json_api") or {}).get("section") or "?"
    ns = sorted([(float(n["onset"]), float(n["offset"] - n["onset"]), 12 * (n.get("octave", 0) + 5) + n["pitch_class"]) for n in (a.get("melody") or []) if n.get("pitch_class") is not None and n["offset"] > n["onset"]])
    if len(ns) < 12: continue
    p = np.array([x[2] for x in ns]); top = p.max(); idx = np.where(p == top)[0]
    lab = sec if sec in ("Verse", "Chorus", "Bridge", "Pre-Chorus") else "other"
    for L in (lab, "all"):
        clip[L]["once"].append(len(idx) == 1); clip[L]["pos"].append(idx[0] / (len(p) - 1)); clip[L]["n"] += 1
    if sec in ("Verse", "Chorus"):
        key = (r["hooktheory"]["artist"], r["hooktheory"]["song"]); d = np.array([x[1] for x in ns])
        song[key].setdefault(sec, dict(top=int(top), mean=float((d * p).sum() / d.sum())))
out = {L: dict(clips=v["n"], top_note_sung_once=round(float(np.mean(v["once"])), 3), first_top_position_median=round(float(np.median(v["pos"])), 2),
               first_top_in_last_third=round(float(np.mean(np.array(v["pos"]) >= 2 / 3)), 3)) for L, v in clip.items()}
both = [s for s in song.values() if "Verse" in s and "Chorus" in s and abs(s["Chorus"]["mean"] - s["Verse"]["mean"]) <= 9]
c = np.array([np.sign(s["Chorus"]["top"] - s["Verse"]["top"]) for s in both])
out["songs_verse_and_chorus"] = dict(songs=len(both), chorus_top_higher=round(float(np.mean(c > 0)), 3), same_top=round(float(np.mean(c == 0)), 3), verse_top_higher=round(float(np.mean(c < 0)), 3))
json.dump(out, open(os.path.join(HERE, "summit_real.json"), "w"), indent=1); print(json.dumps(out, indent=1))
