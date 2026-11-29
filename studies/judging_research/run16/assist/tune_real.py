"""Notes only: the maintainer's four tune counts (07:50 post) on real hit songs: notes a sung bar, range (semitones), different pitches,
different bar rhythms / sung bars. Hooktheory, all clips of a song pooled (the song's annotated sections, any number), by beats a bar of its
first clip; and per section (one clip). Usage: python3 tune_real.py -> tune_real.json"""
import os, sys, json, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); E = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, E + "/run11/experiments"); import common11 as C11
import gzip
D = json.load(gzip.open(C11.C5.RAW))
def counts(clips):
    nb = 0; bars = []; P = []
    for bpb, ns in clips:
        B = collections.defaultdict(list)
        for on, du, p in ns:
            b = int(on // bpb + 1e-9); s = on - b * bpb; B[b].append((int(round(s * 12)), int(round(min(du, bpb - s) * 12)))); P.append(p)
        bars += [tuple(sorted(v)) for v in B.values()]
    if len(bars) < 4: return None
    return dict(npb=len(P) / len(bars), range=max(P) - min(P), pitches=len(set(P)), V=len(set(bars)) / len(bars), bars=len(bars))
song = collections.defaultdict(list)
for k, r in D.items():
    a = r["annotations"]; bpb = ((a.get("meters") or [{"beats_per_bar": 4}])[0].get("beats_per_bar") or 4)
    ns = [(float(n["onset"]), float(n["offset"] - n["onset"]), 12 * (n.get("octave", 0) + 5) + n["pitch_class"]) for n in (a.get("melody") or []) if n.get("pitch_class") is not None and n["offset"] > n["onset"]]
    if len(ns) >= 8: song[(r["hooktheory"]["artist"], r["hooktheory"]["song"])].append((bpb, ns))
out = {}
for unit in ("section", "song"):
    by = collections.defaultdict(lambda: collections.defaultdict(list))
    for key, cl in song.items():
        items = [[c] for c in cl] if unit == "section" else ([cl] if len(cl) >= 2 else [])
        for it in items:
            c = counts(it)
            if c is None: continue
            m = str(it[0][0])
            for f in ("npb", "range", "pitches", "V"): by[m][f].append(c[f])
    out[unit] = {m: {f: {q: round(float(np.percentile(v, q)), 2) for q in (10, 25, 50, 75, 90)} | {"n": len(v)} for f, v in d.items()} for m, d in by.items() if m in ("3", "4", "6")}
json.dump(out, open(os.path.join(HERE, "tune_real.json"), "w"), indent=1)
for u, d in out.items():
    for m, f in d.items(): print(u, m, {k: (v[10], v[50], v[90], v["n"]) for k, v in f.items()})
