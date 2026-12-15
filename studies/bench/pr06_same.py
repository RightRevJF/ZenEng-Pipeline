"""pr06_same.py: PR06's second form, LIFT_SAME, as the bench reads it (pr06_same/PREDICTION.md, committed before this file).

The maintainer's reader `studies/information/PR06/fl.py` as mended 15 Dec (luthier-v8-stage1 at c5d3a653, blob 41c9eba6, checked below),
read unchanged from a second read-only worktree, /home/claude/lv8new: felt(rec, key, turns, tau, same=True) and cost(F, delta).
The records, probes and places are the bench's, at its pin 803a4bb6 (/home/claude/lv8); the probes read here are byte for byte
the same at both commits. Everything else is pr06.py's, unchanged: TAU 20 s, DELTA 1 semitone, refrain costs, place and song costs."""
import os, subprocess, importlib.util

NEW = os.environ.get("ZENENG_NEW", "/home/claude/lv8new")
FL_PATH = os.path.join(NEW, "studies", "information", "PR06", "fl.py"); FL_BLOB = "41c9eba6ad6b3a3e98d30ffcded6086be5c69741"
_b = subprocess.run(["git", "hash-object", FL_PATH], capture_output=True, text=True).stdout.strip()
if _b != FL_BLOB: raise SystemExit(f"REFUSED: {FL_PATH} blob {_b} is not {FL_BLOB}")
_spec = importlib.util.spec_from_file_location("pr06_fl_same", FL_PATH); F = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(F)

TAU = 20.0; DELTA = 1.0
CHANNELS = ("LIFT_SAME",); OF_RECORD = "LIFT_SAME"
B2 = [dict(channel="LIFT_SAME", breaks=[("probe", "P06_refrain_low", 1)], control=("probe", "P02_ctrl_transpose", 1), tol=0.01)]
B3_SIGN = None          # B3 not read in this pass (the rule file says why)


def _kt(rec):
    return ("Dm", {55: "D"}) if ("lead" not in rec and "key" not in rec) else (None, None)


def refrain_costs(Fl, delta):
    out = []; prev = None
    for s, ref, h, al, fl in Fl:
        if not ref or fl is None: continue
        c = max(0.0, delta - fl)
        if prev is not None: c += max(0.0, (prev - delta) - fl)
        prev = fl; out.append((s, c))
    return out


def analyse(rec, R):
    k, t = _kt(rec); Fl = F.felt(rec, k, t, TAU, same=True)
    bars = {}
    for n in R.notes: bars.setdefault(n["sec"], set()).add(R.bar_of(n["on"]))
    rc = refrain_costs(Fl, DELTA)
    assert abs(sum(c for _, c in rc) - F.cost(Fl, DELTA)) < 1e-9
    return dict(F=Fl, rc=rc, bars=bars)


def song_cost(A, ch):
    return float(sum(c for _, c in A["rc"]))


def place_cost(A, bars0, ch):
    hit = [c for s, c in A["rc"] if A["bars"].get(s, set()) & set(bars0)]
    return float(sum(hit)) if hit else None
