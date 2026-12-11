"""pr05b.py: PR05b, learning progress as instantaneous predictive information, as the bench reads it (pr05b/PREDICTION.md, committed first).

The principle's own code, research vectors' `reports/research_vectors/code/pr05b_pir.py` (blob 2e2c60ca, at 3e64ee1c), is read unchanged
from a copy outside the repository (/home/claude/rv/pr05b_pir.py); this module refuses if the copy's blob differs.
analyse(rec, R) -> per-event IPI with its bar; song_cost / place_cost per channel (LP, LATE). W is the memory floor w_inf (0.3 of record)."""
import os, sys, re, subprocess
import numpy as np

RV = os.environ.get("PR05B_CODE", "/home/claude/rv/pr05b_pir.py"); RV_BLOB = "2e2c60caafc04f57cf76f683cd8f314ee4f656f0"
_b = subprocess.run(["git", "hash-object", RV], capture_output=True, text=True).stdout.strip()
if _b != RV_BLOB: raise SystemExit(f"REFUSED: {RV} blob {_b} is not {RV_BLOB}")
sys.path.insert(0, os.path.dirname(RV)); import pr05b_pir as PIR

W = 0.3
CHANNELS = ("LP", "LATE"); OF_RECORD = "LP"
B2 = [dict(channel="LATE", breaks=[("probe", "P05_repeat", 1), ("probe", "P05_repeat", 2)], control=("probe", "P05_tempo_ctrl", 1), tol=0.01),
      dict(channel="LP", breaks=[("probe", "P05_shuffle", 1), ("probe", "P05_shuffle", 2)], control=("probe", "P05_tempo_ctrl", 1), tol=0.01)]
B3_SIGN = None          # the page makes no claim on arousal


def _compound(metre):
    m = re.match(r"(\d+)/(\d+)", str(metre or "4/4"))
    return bool(m) and m.group(2) == "8" and int(m.group(1)) % 3 == 0


def tempo_map(rec):
    """[(from_tick, seconds per tick)], ticks at 12 a quarter (rule file)"""
    if rec.get("qbpm"): return [(0, 60.0 / rec["qbpm"] / 12)]
    if rec.get("bpm"): return [(0, 60.0 / rec["bpm"] / (18 if _compound(rec.get("metre")) else 12))]
    if isinstance(rec.get("tempo"), list):
        starts = {}; t = 0; bar = rec.get("bar", 36)
        for f in rec.get("form", []): starts.setdefault(f[0], t); t += bar * f[2]
        out = []
        for x in rec["tempo"]:
            fr = x.get("from"); tick = 0 if fr == "start" else starts.get((fr or {}).get("section")) if isinstance(fr, dict) else None
            if tick is None: continue
            spt = 60.0 / x["quarter"] / 12 if x.get("quarter") else 60.0 / x["dotted_quarter"] / 18
            out.append((tick, spt))
        if out: return sorted(out)
    return [(0, 60.0 / 120 / 12)]


def seconds(ticks, tm):
    out = []
    for t in ticks:
        s = 0.0
        for i, (a, spt) in enumerate(tm):
            b = tm[i + 1][0] if i + 1 < len(tm) else None
            if t <= a: break
            s += ((min(t, b) if b is not None else t) - a) * spt
        out.append(s)
    return out


def analyse(rec, R):
    ns = R.notes
    ticks = [n["on"] for n in ns]; secs = seconds(ticks, tempo_map(rec))
    notes = list(zip(secs, [n["midi"] for n in ns]))
    if len(notes) < 5: return dict(ev=[], total=None)
    seq = PIR.symbols(notes)                       # seq[j] is note j + 2
    ser = PIR.ipi_series(seq, W)                   # one value for t = 1 .. len(seq) - 2: note t + 2
    ev = [dict(t=s, ipi=v, bar=R.bar_of(ticks[j + 3])) for j, (s, v) in enumerate(ser)]
    return dict(ev=ev, total=notes[-1][0])


def song_cost(A, ch):
    if not A["ev"]: return None
    if ch == "LP": return -float(np.mean([e["ipi"] for e in A["ev"]]))
    late = [e["ipi"] for e in A["ev"] if e["t"] >= 0.7 * A["total"]]
    return -float(np.mean(late)) if late else None


def place_cost(A, bars0, ch):
    if ch != "LP": return None                     # LATE is a whole-song reading
    v = [e["ipi"] for e in A["ev"] if e["bar"] in bars0]
    return -float(np.mean(v)) if v else None
