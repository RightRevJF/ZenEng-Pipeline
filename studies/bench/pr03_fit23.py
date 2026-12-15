"""pr03_fit23.py: PR03's second and third forms, FIT_NO_PITCH (FIT2) and FIT3, as the bench reads them (pr03_fit23/PREDICTION.md,
committed before this file).

The maintainer's `studies/bench/pr03.py` as mended 15 Dec (luthier-v8-stage1 at c5d3a653, blob 2ed263c9, checked below), read
unchanged from the read-only worktree /home/claude/lv8new: analyse, place_cost and song_cost with channels "FIT2" and "FIT3".
The records, T1's copies and the probes are the bench's, at its pin 803a4bb6 (/home/claude/lv8)."""
import os, subprocess, importlib.util

NEW = os.environ.get("ZENENG_NEW", "/home/claude/lv8new")
P_PATH = os.path.join(NEW, "studies", "bench", "pr03.py"); P_BLOB = "2ed263c9494abaa308b75821b8fb2a905de6b306"
_b = subprocess.run(["git", "hash-object", P_PATH], capture_output=True, text=True).stdout.strip()
if _b != P_BLOB: raise SystemExit(f"REFUSED: {P_PATH} blob {_b} is not {P_BLOB}")
_spec = importlib.util.spec_from_file_location("pr03_new", P_PATH); P = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(P)

CHANNELS = ("FIT2", "FIT3"); OF_RECORD = "FIT3"
B2 = [dict(channel=c, breaks=[("t1", "k5_even_rhythm", 1), ("t1", "k5_even_rhythm", 2)], control=("probe", "P03_ctrl", 1), tol=1e-9)
      for c in CHANNELS]
B3_SIGN = None          # B3 not read in this pass (the rule file says why)
analyse = P.analyse; place_cost = P.place_cost; song_cost = P.song_cost
