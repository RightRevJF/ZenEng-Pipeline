"""d1_design_events: notes-only features of the events a design names (the maintainer's 13:20-headed ask), per within-artist Hooktheory song.
NO outcome is read. Clips: run 04's within-artist songs (common11.rows); section labels from Hooktheory_Raw (json_api.section, joined by clip id;
the raw file stays outside the repo: /home/claude/dl/hookraw/H.json.gz). Notes (on, dur, pitch) in beats from the processed file.
Per clip (12+ notes):
  top_once   1 if the clip's highest pitch is sung on exactly one note, else 0
  top_late   position of the LAST note on the highest pitch, by note index, 0 = first note, 1 = last
  rest_top   1 if the first note on the highest pitch is preceded by a silence (its onset minus the previous note's end) of at least one bar
             (beats a bar from the clip's metre), or is the clip's first note after a silence of at least a bar from the clip start; else 0
Phrases (for head_return): cut where the gap from one onset to the next is at least 2 x the clip's median gap, or the silence after a note is at
  least the median gap (run 15's geo15 cut); phrases of 4+ notes.
  head_return (Chorus clips only) = share of the chorus's phrases after its first whose first three intervals equal the first phrase's first
             three intervals (any transposition); NaN if fewer than 2 phrases of 4+ notes.
Per song:  F1 top_once = mean over its clips; F1b top_late = mean over its clips; F4 rest_top = mean over its clips;
           F3 head_return = its first 'Chorus' clip's value; F2 chorus_lift = duration-weighted mean pitch of its first 'Chorus' clip minus its
           first 'Verse' clip's (labels exactly 'Chorus' and 'Verse'); NaN where |lift| > 9 (octave slips between annotators).
Usage: python3 features.py -> /home/claude/dl/d1/features.json {vid: {...}}"""
import os, sys, json, gzip
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); E = os.path.normpath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, E + "/run11/experiments"); import common11 as C11
P = json.load(gzip.open(C11.C5.RAW)); RAW = json.load(gzip.open("/home/claude/dl/hookraw/H.json.gz"))
def notes(a): return sorted([(float(n["onset"]), float(n["offset"] - n["onset"]), 12 * (n.get("octave", 0) + 5) + n["pitch_class"]) for n in (a.get("melody") or [])
                             if n.get("pitch_class") is not None and n["offset"] > n["onset"]], key=lambda x: (x[0], x[2]))
def phrases(ns):
    on = np.array([x[0] for x in ns]); du = np.array([x[1] for x in ns]); g = np.diff(on); mg = np.median(g) if len(g) else 0
    cuts = [0] + [i + 1 for i in range(len(g)) if mg > 0 and (g[i] >= 2 * mg or g[i] - du[i] >= mg)] + [len(ns)]
    return [ns[a:b] for a, b in zip(cuts, cuts[1:]) if b - a >= 4]
def clipf(ns, bpb):
    p = np.array([x[2] for x in ns]); top = p.max(); idx = np.where(p == top)[0]; i0 = idx[0]
    gap = ns[i0][0] - (ns[i0 - 1][0] + ns[i0 - 1][1]) if i0 > 0 else ns[0][0]
    return dict(top_once=float(len(idx) == 1), top_late=float(idx[-1] / (len(p) - 1)), rest_top=float(gap >= bpb - 1e-6))
def head(ns):
    ph = phrases(ns)
    if len(ph) < 2: return np.nan
    h = lambda q: tuple(np.diff([x[2] for x in q[:4]]).tolist())
    h0 = h(ph[0]); return float(np.mean([h(q) == h0 for q in ph[1:]]))
def mean_pitch(ns): d = np.array([x[1] for x in ns]); p = np.array([x[2] for x in ns]); return float((d * p).sum() / d.sum())
out = {}
for r in C11.rows(verbose=False):
    cl = []; ch = vs = None
    for c in r["clips"]:
        rec = P.get(c["k"])
        if rec is None: continue
        a = rec["annotations"]; ns = notes(a)
        if len(ns) < 12: continue
        bpb = ((a.get("meters") or [{"beats_per_bar": 4}])[0].get("beats_per_bar") or 4)
        sec = ((RAW.get(c["k"]) or {}).get("json_api") or {}).get("section")
        cl.append(clipf(ns, bpb))
        if sec == "Chorus" and ch is None: ch = ns
        if sec == "Verse" and vs is None: vs = ns
    if not cl: continue
    f = {k: float(np.mean([x[k] for x in cl])) for k in ("top_once", "top_late", "rest_top")}
    f["head_return"] = head(ch) if ch is not None else np.nan
    lift = mean_pitch(ch) - mean_pitch(vs) if ch is not None and vs is not None else np.nan
    f["chorus_lift"] = lift if np.isfinite(lift) and abs(lift) <= 9 else np.nan
    f["n_clips"] = len(cl); out[r["vid"]] = f
os.makedirs("/home/claude/dl/d1", exist_ok=True); json.dump(out, open("/home/claude/dl/d1/features.json", "w"))
for k in ("top_once", "top_late", "rest_top", "head_return", "chorus_lift"):
    v = np.array([o[k] for o in out.values()], float); ok = np.isfinite(v)
    print(k, "songs", int(ok.sum()), "10/50/90", [round(float(x), 3) for x in np.percentile(v[ok], [10, 50, 90])], "mean", round(float(v[ok].mean()), 3))
