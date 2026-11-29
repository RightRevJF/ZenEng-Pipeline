"""law3b (first_principles.md section 5A; written after run 17's results, notes only, no outcome; a reading): Law 3 with bits a note
from pitch intervals only (key-free: entropy of the 59 successive intervals, clipped at +-12) and, beside it as a control, from note
lengths only (entropy of durations in twelfths of a beat). Same songs, beat_sec 0.4-0.9 s, reliability correction (Spearman-Brown on
the first and second halves), engine builds 150-299. Prediction: hits pitch-only -1 +- 0.3 (killed above -0.7); engine above -0.6."""
import os, json, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open("/home/claude/dl/run17/notes17.json"))
def H(xs):
    c = np.array(list(collections.Counter(xs).values()), float); q = c / c.sum(); return float(-(q * np.log2(q)).sum())
def row(ns, bs, kind):
    if bs is None or not (0.4 <= bs <= 0.9) or len(ns) < 60: return None
    ns = ns[:60]; span = (ns[59][0] - ns[0][0]) * bs
    if span <= 0: return None
    sym = [int(np.clip(ns[i + 1][2] - ns[i][2], -12, 12)) for i in range(59)] if kind == "pitch" else [int(round(d * 12)) for _, d, _ in ns]
    h = len(sym) // 2; b, b1, b2 = H(sym), H(sym[:h]), H(sym[h:])
    if min(b, b1, b2) <= 0: return None
    return np.log(59 / span), np.log(b), np.log(b1), np.log(b2)
def slope(rows):
    rows = np.array([r for r in rows if r is not None])
    b = float(np.polyfit(rows[:, 1], rows[:, 0], 1)[0]); rh = float(np.corrcoef(rows[:, 2], rows[:, 3])[0, 1]); rel = 2 * rh / (1 + rh)
    return dict(n=len(rows), slope_raw=b, reliability=rel, slope_corrected=b / rel)
eng = [(sorted(b), e["beat_sec"]) for e in D["engine"].values() for b in e["builds"]]
res = {kind: dict(hook=slope([row(s["notes"], s["beat_sec"], kind) for s in D["hook"].values()]), lakh=slope([row(s["notes"], s["beat_sec"], kind) for s in D["lakh"].values()]),
                  engine=slope([row(b, bs, kind) for b, bs in eng])) for kind in ("pitch", "duration")}
p = res["pitch"]["hook"]["slope_corrected"]
res["verdict"] = dict(pitch_only_hits=("held" if -1.3 <= p <= -0.7 else ("killed (rate not conserved)" if p > -0.7 else "outside, below -1.3")), engine_above_minus_0_6=bool(res["pitch"]["engine"]["slope_corrected"] > -0.6))
json.dump(res, open(os.path.join(HERE, "law3b_result.json"), "w"), indent=1); print(json.dumps(res, indent=1))
