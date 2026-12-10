"""build_checks.py: the checks that told a song from its damaged copy away from home (10 Dec 2026). PRINTS ONLY.

Nothing in the engine imports this file; no song's bytes change. It reads a finished record and prints the checks beside
the design's own prediction, for the songwriting session and the design route (fix 968: rule file first; fix 971).

Evidence (judging research, coord/judging_research.md, 10 Dec 02:25 and 10:32; test songs' T1 copies):
  LINE_END_HOLD  0.89 ours, 0.93 Hooktheory, 0.89 CoCoPops   passes away from home twice
  RETURN_KEPT    0.86 ours, 0.86 CoCoPops                    passes away from home
  STRESS_BEAT    1.00 ours, 0.79 CoCoPops                    passes away from home
  PART_MOTION    0.86 ours, 0.96 Lakh                        passes away from home (reads motion, not support)
  SUPPORT        k8a 14/14 ours, 0.98 Lakh                   passes away from home (near its ceiling on real records)
  DOWNBEAT_FIT, HELD_FIT: a net for a broken build only. HIGHER IS NOT BETTER (real songs about 72% on the downbeat, fix 432).
None of these orders our rated songs (test 3). They are a floor, never a judge, and never a ranking (Window 90).

    python3 lib/luthier/build_checks.py record.song.json [--key Dm] [--turn 55=D] [--design design_reading.json]
"""
import sys, os, json, importlib.util

_P = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "studies", "framework", "order_harmony", "oh_measures.py")
FLOOR = ["LINE_END_HOLD", "RETURN_KEPT", "STRESS_BEAT", "PART_MOTION", "SUPPORT"]
NET = ["DOWNBEAT_FIT", "HELD_FIT"]


def _oh():
    s = importlib.util.spec_from_file_location("oh_measures", _P); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    return m


def read(rec, key=None, turns=None):
    O = _oh(); R = O.Rec(rec, key, turns)
    f = dict(LINE_END_HOLD=O.line_end_hold, RETURN_KEPT=O.return_kept, STRESS_BEAT=O.stress_beat, PART_MOTION=O.part_motion,
             SUPPORT=O.support, DOWNBEAT_FIT=O.downbeat_fit, HELD_FIT=O.held_fit)
    return {k: f[k](R) for k in FLOOR + NET}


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
