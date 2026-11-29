"""PREDICTION_263_cause.md.  python3 studies/other_metres/count_263_cause.py -> RESULT_263_cause.json"""
import os, sys, json, random, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "lib", "luthier")]
import chord_writer as C
def measure(bars):
    b = [tuple(x) if isinstance(x, (list, tuple)) else (x,) for x in bars]; seq = [c for x in b for c in x]; ch = sum(1 for a_, b_ in zip(seq, seq[1:]) if a_ != b_) / len(b)
    u = [tuple(b[i:i + 2]) for i in range(0, 8, 2)]; return dict(changes_a_bar=ch, one=len(set(u)) == 1, two=len(set(c for x in b[:8] for c in x)) <= 2)
W = C.Writer("major"); out = {}; rng = random.Random(749263)
for k in ("verse", "chorus"):
    out[k] = {}
    for n in (8, 12, 16, 24):
        v = []
        for _ in range(400):
            try: v.append(measure(W.section(rng, k, n)))
            except Exception: pass
        out[k][f"{n} bars"] = dict(drafts=len(v), changes_a_bar_median=round(float(np.median([m["changes_a_bar"] for m in v])), 3), one_unit_throughout_in_100=round(100 * float(np.mean([m["one"] for m in v])), 1), two_chords_or_fewer_in_100=round(100 * float(np.mean([m["two"] for m in v])), 1))
    L = collections.Counter(len(t) for t in W.tmpl[k]); out[k]["kept sections by length"] = {str(n): L[n] for n in sorted(L) if n <= 32}; out[k]["kept sections of 20 bars or more"] = sum(c for n, c in L.items() if n >= 20); out[k]["kept sections in all"] = sum(L.values())
json.dump(out, open(os.path.join(HERE, "RESULT_263_cause.json"), "w"), indent=1); print(json.dumps(out, indent=1))
