"""p1_split/count.py: the count (PREDICTION.md). Refuses unless PREDICTION.md, split.py, split.json and this file are committed,
unmodified and pushed. Joins the fixed split with the readings of record (../pr03_fit23/result.json: FIT2 = FIT_NO_PITCH,
FIT3 = FIT_ACCENT, B1 rows at the bench's pin) and, for damaged/sound pairs only, names which side is damaged."""
import os, sys, json, collections
from scipy.stats import binom
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); BENCH = os.path.dirname(HERE)
sys.path[:0] = [HERE, os.path.join(os.path.dirname(BENCH), "judging_research", "run12", "experiments")]
import common12 as C12
for f in ("PREDICTION.md", "split.py", "split.json", "count.py"):
    if not C12._pushed_clean(os.path.join(HERE, f)): raise SystemExit(f"REFUSED: {f} not committed, unmodified and pushed")
import split as SP
S = json.load(open(os.path.join(HERE, "split.json"))); R = json.load(open(os.path.join(BENCH, "pr03_fit23", "result.json")))["B1"]
PL = json.load(open(os.path.join(SP.P1, "PLACES.json"))); W6 = {"1", "2", "8", "16", "17", "19"}
out = dict(classes={}, damaged_side={}, verdicts={})
for cls in ("damaged/sound", "sound/sound", "damaged/damaged"):
    ids = [p for p in S if S[p]["cls"] == cls]
    out["classes"][cls] = {ch: dict(pairs=ids, right=sum(R[ch]["pairs"][p]["right"] for p in ids), n=len(ids),
                                    writer6=f"{sum(R[ch]['pairs'][p]['right'] for p in ids if p in W6)} of {sum(p in W6 for p in ids)}",
                                    p_coin_one_sided=float(binom.sf(sum(R[ch]['pairs'][p]['right'] for p in ids) - 1, len(ids), 0.5)) if ids else None)
                           for ch in ("FIT2", "FIT3")}
for p in S:
    if S[p]["cls"] != "damaged/sound": continue
    fl = {}
    for s, bk in (("set_aside", "bars_set_aside"), ("kept", "bars_kept")):
        bars0 = set()
        for ln in PL[p]["lines"]:
            b = ln.get(bk)
            if b: bars0 |= set(range(b[0] - 1, b[1]))
        fl[s] = SP.side_flags(SP.ref_path(PL[p][s]), bars0)
    out["damaged_side"][p] = "set aside (the writer kept the sound side)" if fl["set_aside"]["damaged"] else "kept (the writer kept the damaged side)"
ss = out["classes"]["sound/sound"]["FIT2"]
out["verdicts"]["sound/sound, FIT2"] = ("no reading (fewer than 5 pairs: no count can differ from a coin at .05)" if ss["n"] < 5 else
                                        ("the coin is broken: test songs' reason is not the reason" if ss["p_coin_one_sided"] < 0.05 else "a coin, as derived"))
json.dump(out, open(os.path.join(HERE, "result.json"), "w"), indent=1)
print(json.dumps(out, indent=1))
