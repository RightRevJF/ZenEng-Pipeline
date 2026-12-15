"""build_checks.py: the checks that told a song from its damaged copy away from home (10 Dec 2026). PRINTS ONLY.

Nothing in the engine imports this file; no song's bytes change. It reads a finished record and prints the checks beside
the design's own prediction, for the songwriting session and the design route (fix 968: rule file first; fix 971).

Evidence (judging research, coord/judging_research.md, 10 Dec 02:25 and 10:32; test songs' T1 copies):
  LINE_END_HOLD  0.89 ours, 0.93 Hooktheory, 0.89 CoCoPops   passes away from home twice
  RETURN_KEPT    0.86 ours, 0.86 CoCoPops                    passes away from home
  STRESS_BEAT    1.00 ours, 0.79 CoCoPops                    passes away from home
  PART_MOTION    0.86 ours, 0.96 Lakh                        passes away from home (reads motion, not support)
  SUPPORT        k8a 14/14 ours, 0.98 Lakh                   passes away from home (near its ceiling on real records)
  PROSODY_FIT    (PR03, the tune as heightened speech; derived, research vectors' principles/PR03; judging research's bench)
                 sees its own damage 14 of 14 on ours with the control unmoved; 0.856 of 146 pairs on CoCoPops, control 0 of 74 moved   passes away from home
  DOWNBEAT_FIT, HELD_FIT: a net for a broken build only. HIGHER IS NOT BETTER (real songs about 72% on the downbeat, fix 432).
None of these orders our rated songs (test 3). They are a floor, never a judge, and never a ranking (Window 90).

    python3 lib/luthier/build_checks.py record.song.json [--key Dm] [--turn 55=D] [--design design_reading.json]
"""
import sys, os, json, importlib.util

_P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "studies", "framework", "order_harmony", "oh_measures.py")
FLOOR = ["LINE_END_HOLD", "RETURN_KEPT", "STRESS_BEAT", "PART_MOTION", "SUPPORT", "PROSODY_FIT"]
_P3 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "studies", "bench", "pr03.py")      # judging research's reading, copied unchanged
NET = ["DOWNBEAT_FIT", "HELD_FIT"]


def _oh():
    s = importlib.util.spec_from_file_location("oh_measures", _P); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    return m


def read(rec, key=None, turns=None):
    O = _oh(); R = O.Rec(rec, key, turns)
    f = dict(LINE_END_HOLD=O.line_end_hold, RETURN_KEPT=O.return_kept, STRESS_BEAT=O.stress_beat, PART_MOTION=O.part_motion,
             SUPPORT=O.support, DOWNBEAT_FIT=O.downbeat_fit, HELD_FIT=O.held_fit)
    out = {k: f[k](R) for k in FLOOR + NET if k in f}
    try:
        s3 = importlib.util.spec_from_file_location("pr03", _P3); m3 = importlib.util.module_from_spec(s3); s3.loader.exec_module(m3); A3 = m3.analyse(rec, R); c = m3.song_cost(A3, "FIT"); out["PROSODY_FIT"] = None if c is None else -c; c2 = m3.song_cost(A3, "FIT2"); out["FIT_NO_PITCH"] = None if c2 is None else -c2; c3 = m3.song_cost(A3, "FIT3"); out["FIT_ACCENT"] = None if c3 is None else -c3
    except Exception: out["PROSODY_FIT"] = None
    return out


def felt_lift(rec, key=None, turns=None, same=False):
    """PR06 (sections against the adaptation level), as studies/information/PR06/fl.py reads it: each refrain's height above the level the song has set, in semitones.
    A PRINT, NOT A FLOOR: it sees a lowered refrain (6 of 6 ours; 0.80 of CoCoPops pairs, control unmoved), but only 47% of real Billboard choruses clear +1 (judging research, 11 Dec)."""
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "studies", "information", "PR06", "fl.py")
    sp = importlib.util.spec_from_file_location("fl", f); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
    return [(x[0], x[4]) for x in m.felt(rec, key, turns, 20.0, same=same) if x[1] and x[4] is not None]


if __name__ == "__main__":
    a = sys.argv[1:]; key = None; turns = {}; design = {}
    if "--key" in a: key = a[a.index("--key") + 1]
    if "--design" in a: design = json.load(open(a[a.index("--design") + 1]))
    for i, x in enumerate(a):
        if x == "--turn": b, k = a[i + 1].split("="); turns[int(b)] = k
    out = read(json.load(open(a[0])), key, turns or None)
    for k in FLOOR + NET:
        v = out[k]; d = design.get(k)
        flag = "" if d is None or v is None else ("   BELOW ITS DESIGN" if v < d - 1e-9 else "")
        print(f"{k:14s} {'-' if v is None else format(v, '.3f')}  {'floor' if k in FLOOR else 'net (higher is not better)'}"
              + (f"  design {d:.3f}" if d is not None else "") + flag)
        if k == "PROSODY_FIT" and out.get("FIT_NO_PITCH") is not None: print(f"FIT_NO_PITCH   {out['FIT_NO_PITCH']:.3f}  print only: the same fit with the pitch term left out (mended 15 Dec; PROSODY_FIT's pitch term pays a syllable for sitting high; passed B2 on 15 Dec)")
        if k == "PROSODY_FIT" and out.get("FIT_ACCENT") is not None: print(f"FIT_ACCENT     {out['FIT_ACCENT']:.3f}  print only: the same fit with pitch read as the residual from the line's trend (PR03's author's form, FIT3; passed B2 on 15 Dec)")
    try:
        print("LIFT_SAME      " + "  ".join(f"{n} {v:+.1f}" for n, v in felt_lift(json.load(open(a[0])), key, turns or None, same=True)) + "   print only: the refrain's mean height above the level the song has set, both taken on all sung notes (mended 15 Dec; passed B2 on 15 Dec; not a floor)")
        print("FELT_LIFT      " + "  ".join(f"{n} {v:+.1f}" for n, v in felt_lift(json.load(open(a[0])), key, turns or None)) + "   AS FIRST WRITTEN: it mixes in where the stresses sit (test songs' check, 15 Dec); do not read as lift")
    except Exception as e: print("FELT_LIFT      -  (" + str(e)[:60] + ")")
