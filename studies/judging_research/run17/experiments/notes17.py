"""Notes side only (no outcome). Note lists for run 17 (a copy of run 16 notes16.py; the engine from run 17 builds d_<song>.json, builds 150-299, which no imaginer read) -> /home/claude/dl/run17/notes17.json
  hook  : run 04's within-artist songs: per vid the song's melody = its clips' notes in clip order, each clip re-zeroed and placed
          after the last (a gap of one beat between clips is NOT added; clip boundaries are kept in 'cuts'); (on, dur, pitch) in
          beats; beat_sec per clip from Sheet Sage's refined alignment (median beat period)
  lakh  : run 07's within-artist songs: the FIRST listed MIDI file's skyline melody (run14/lakh14.skyline; first 400 notes), beats,
          and beat_sec = 60 / median tempo of the file
  engine: run 16's fresh 4/4 builds (seeds 2600 + song) (songs 50 54 55 58 60 61 62 66; 150 survivors each, seeded shuffle): the whole build, beats, beat_sec = 60/bpm
Credit: Hooktheory via Sheet Sage (CC BY-NC-SA 3.0); Lakh MIDI / LPD (CC BY 4.0); the Luthier engine (read only)."""
import os, sys, json, gzip, random
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "run11", "experiments")))
sys.path.insert(0, os.path.normpath(os.path.join(HERE, "..", "..", "run14", "experiments")))
import common11 as C11, lakh14 as L
OUT = "/home/claude/dl/run17/notes17.json"
SONGS = ["50", "54", "55", "58", "60", "61", "62", "66"]

def clip_notes(a):
    return sorted([(float(n["onset"]), float(n["offset"] - n["onset"]), 12 * (n.get("octave", 0) + 5) + n["pitch_class"]) for n in (a.get("melody") or [])
                   if n.get("pitch_class") is not None and n["offset"] > n["onset"]], key=lambda x: (x[0], x[2]))

def lakh_job(a):
    key, path = a
    try:
        ns = L.skyline(path)[:400]; tempo = float(np.median(np.load(path)["tempo"]))
    except Exception: return key, None
    if len(ns) < 12: return key, None
    return key, dict(notes=ns, beat_sec=60.0 / tempo if tempo > 0 else None)

if __name__ == "__main__":
    out = dict(hook={}, lakh={}, engine={})
    FULL = json.load(gzip.open(C11.C5.RAW))
    for r in C11.rows(verbose=False):
        mel = []; cuts = []; bs = []; t = 0.0
        for c in r["clips"]:
            rec = FULL.get(c["k"]);
            if rec is None: continue
            ns = clip_notes(rec["annotations"])
            if len(ns) < 2: continue
            o0 = ns[0][0]; cuts.append(len(mel))
            mel += [(t + o - o0, d, p) for o, d, p in ns]; t = mel[-1][0] + mel[-1][1]
            try: bs.append(float(np.median(np.diff(rec["alignment"]["refined"]["times"]))))
            except Exception: pass
        if mel: out["hook"][r["vid"]] = dict(artist=r["artist"], notes=mel, cuts=cuts, beat_sec=float(np.median(bs)) if bs else None)
    from multiprocessing import Pool
    side = json.load(open("/home/claude/dl/run12/lakh_notes_side.json")); jobs = [(s["key"], os.path.join(L.LPD, s["tids"][0][2], s["tids"][0][3], s["tids"][0][4], s["tids"][0], s["md5s"][0] + ".npz")) for s in side]
    with Pool(2) as P:
        for key, v in P.imap_unordered(lakh_job, jobs, chunksize=20):
            if v: out["lakh"][key] = v
    for s in SONGS:
        d = json.load(open(f"/home/claude/dl/run17/d_{s}.json")); bl = d["builds"][150:300]; B = d["BEAT"]
        out["engine"][s] = dict(beat_sec=60.0 / d["bpm"], builds=[[(on / B, (dur or 0) / B, int(p)) for on, p, dur, sec, line, st in b if dur] for b in bl[:150]])
    json.dump(out, open(OUT, "w")); print({k: len(v) for k, v in out.items()})
