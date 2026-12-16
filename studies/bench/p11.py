"""p11.py: test songs' probe P11 (the stress swap, PREDICTION_P11.md at 8a1c5506) as the bench reads it (p11/PREDICTION.md,
committed before this file is run).

Channels: STRESS_BEAT (of record; oh_measures.stress_beat at the pin, unchanged; cost = 1 - STRESS_BEAT, higher worse) and FIT2
(FIT_NO_PITCH, the maintainer's studies/bench/pr03.py at c5d3a653, blob 2ed263c9, reported).
The P11 copies are read from /home/claude/lv8p11 (origin/luthier-v8-stage1 at 8a1c5506); records, T1 and P1 stay at the pin 803a4bb6."""
import os, copy, subprocess, importlib.util

P11_ROOT = os.environ.get("ZENENG_P11", "/home/claude/lv8p11"); P11_COMMIT = "8a1c5506"
_h = subprocess.run(["git", "-C", P11_ROOT, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
if not _h.startswith(P11_COMMIT): raise SystemExit(f"REFUSED: {P11_ROOT} is at {_h[:8]}, not {P11_COMMIT}")
PROBE_MANIFESTS = [(P11_ROOT, "studies/framework/probes/P11_MANIFEST.json")]

NEW = os.environ.get("ZENENG_NEW", "/home/claude/lv8new")
P_PATH = os.path.join(NEW, "studies", "bench", "pr03.py"); P_BLOB = "2ed263c9494abaa308b75821b8fb2a905de6b306"
_b = subprocess.run(["git", "hash-object", P_PATH], capture_output=True, text=True).stdout.strip()
if _b != P_BLOB: raise SystemExit(f"REFUSED: {P_PATH} blob {_b} is not {P_BLOB}")
_spec = importlib.util.spec_from_file_location("pr03_new", P_PATH); P = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(P)

CHANNELS = ("STRESS_BEAT", "FIT2"); OF_RECORD = "STRESS_BEAT"
B2 = [dict(channel="STRESS_BEAT", breaks=[("probe", "P11_stress_swap", 1)], control=("probe", "P11_ctrl", 1), tol=0.0),
      dict(channel="FIT2", breaks=[("probe", "P11_stress_swap", 1)], control=("probe", "P11_ctrl", 1), tol=1e-9)]
B3_SIGN = None


def _sb(R):
    import oh_measures as O            # on the path by bench2 (the pin's order_harmony)
    v = O.stress_beat(R)
    return None if v is None else 1.0 - v


def analyse(rec, R):
    return dict(R=R, fit=P.analyse(rec, R))


def place_cost(A, bars0, ch):
    if ch == "FIT2": return P.place_cost(A["fit"], bars0, "FIT2")
    R = A["R"]; Rp = copy.copy(R); Rp.notes = [n for n in R.notes if R.bar_of(n["on"]) in bars0]
    return _sb(Rp)


def song_cost(A, ch):
    if ch == "FIT2": return P.song_cost(A["fit"], "FIT2")
    return _sb(A["R"])
