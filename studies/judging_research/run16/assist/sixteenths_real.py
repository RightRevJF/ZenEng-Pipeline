"""Notes only, for 749.285: how many sung notes are sixteenths in real hit sections, by metre (Hooktheory clips; beat unit from meters).
s16 = share of notes whose time to the next onset is a sixteenth or less (u/16 beats for beat unit u; the last note uses its length);
off8 = share of onsets that fall off the eighth-note grid. Usage: python3 sixteenths_real.py -> sixteenths_real.json"""
import os, json, gzip, collections
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
P = json.load(gzip.open("/home/claude/dl/hooktheory/Hooktheory.json.gz")); by = collections.defaultdict(lambda: ([], []))
for k, r in P.items():
    a = r["annotations"]; m = (a.get("meters") or [{"beats_per_bar": 4, "beat_unit": 4}])[0]; bpb = m.get("beats_per_bar") or 4; u = m.get("beat_unit") or 4
    ns = sorted([(float(n["onset"]), float(n["offset"] - n["onset"])) for n in (a.get("melody") or []) if n.get("pitch_class") is not None and n["offset"] > n["onset"]])
    if len(ns) < 8: continue
    six = u / 16.0; e8 = u / 8.0; on = np.array([x[0] for x in ns]); ioi = np.r_[np.diff(on), ns[-1][1]]
    s16 = float(np.mean(ioi <= six + 1e-6)); off8 = float(np.mean(np.abs(on / e8 - np.round(on / e8)) > 1e-3))
    key = f"{bpb}/{u}"; by[key][0].append(s16); by[key][1].append(off8)
q = lambda v: {f"p{x}": round(float(np.percentile(v, x)), 3) for x in (10, 25, 50, 75, 90)} | {"mean": round(float(np.mean(v)), 3), "n": len(v)}
out = {k: dict(sixteenth_share=q(v[0]), off_eighth_grid=q(v[1])) for k, v in by.items() if len(v[0]) >= 50}
json.dump(out, open(os.path.join(HERE, "sixteenths_real.json"), "w"), indent=1)
for k, v in sorted(out.items(), key=lambda t: -t[1]["sixteenth_share"]["n"]): print(k, v)
