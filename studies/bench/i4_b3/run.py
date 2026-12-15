"""I4 on B3: the bench's B3 (BENCH.md; bench2.py's B3 block, copied unchanged) on test songs' adapter (bar_values, unchanged).
Rule: PREDICTION.md beside this file (judging research, 15 Dec 2026).   python3 run.py [--dry]"""
import os, sys, json, glob, math, random, subprocess, importlib.util
import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__)); BENCH = os.path.dirname(HERE); JR = os.path.join(os.path.dirname(BENCH), "judging_research")
sys.path[:0] = [os.path.join(JR, "run12", "experiments")]
import common12 as C12
DRY = "--dry" in sys.argv
MAINRO = "/home/claude/mainro"
BLOBS = {"studies/invariance/i4_b3/i4_b3.py": "67f114e598b7dc04bf08af3967c2f2a279f383e1",
         "studies/invariance/i4_lead.py": "74d064cc11bd45ce7a7c9b367758beb81e478737"}
for p, b in BLOBS.items():
    got = subprocess.run(["git", "hash-object", os.path.join(MAINRO, p)], capture_output=True, text=True).stdout.strip()
    if got != b: raise SystemExit(f"REFUSED: {p} blob {got} is not {b}")
if not DRY:
    for p in (os.path.join(HERE, "PREDICTION.md"), os.path.join(HERE, "run.py")):
        if not C12._pushed_clean(p): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed: no rating read")
CORP = "/home/claude/corp/CoCoPops/Billboard/Data"
_spec = importlib.util.spec_from_file_location("j6run", os.path.join(JR, "framework", "J6_moments", "run.py"))
J6 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(J6)
sys.path.insert(0, os.path.join(MAINRO, "studies", "invariance", "i4_b3"))
import i4_b3 as AD
B3_SIGN = +1; K = 1; ALPHA = 0.05 / K; DEFF = 3.0; EFFECT = 0.05


def main():
    rng = random.Random(20261210); songs = []
    for f in sorted(glob.glob(os.path.join(CORP, "*.varms.hum"))):
        S = J6.parse(f, rng)
        if len(S["notes"]) < 2: continue
        J6.words_and_stress(S); J6.features(S)
        vals, _ = AD.bar_values(S)
        songs.append((S, vals))
    per_rater = {}
    for r in ("mean", 0, 1, 2, 3):
        rows3 = []
        for S, x in songs:
            resp = J6.responses(S)[("A", r)]; bs = [b for b in sorted(x) if b in resp]
            if len(bs) < 3: continue
            xv = np.array([x[b] for b in bs], float); sd = xv.std()
            if sd <= 0: continue
            zz = (xv - xv.mean()) / sd; rows3 += [(S["name"], resp[b], q) for b, q in zip(bs, zz)]
        fr = J6.fit(rows3, [])
        if r == "mean":
            n = len(rows3); se0 = math.sqrt(DEFF / n) if n else float("inf"); power = float(stats.norm.cdf(EFFECT / se0 - stats.norm.ppf(1 - ALPHA)))
            p1 = float(stats.t.sf(B3_SIGN * fr["t"], fr["df"])) if fr else None
            per_rater["mean"] = dict(fr or {}, rows=n, songs=len({x[0] for x in rows3}), power=round(power, 3), p_one_sided=p1)
        else: per_rater[r] = None if fr is None else round(fr["beta"], 4)
    m = per_rater["mean"]; same = sum(1 for r in (0, 1, 2, 3) if per_rater[r] is not None and np.sign(per_rater[r]) == B3_SIGN)
    if DRY: verdict = "dry (noise ratings)"
    elif m.get("power", 0) < 0.2: verdict = "below power (a reading)"
    elif m.get("beta") is None: verdict = "unreadable"
    elif np.sign(m["beta"]) != B3_SIGN: verdict = "killed"
    elif m["p_one_sided"] < ALPHA and same >= 3: verdict = "holds"
    else: verdict = "unsettled"
    res = dict(rule="PREDICTION.md", dry=DRY, K=K, alpha=ALPHA, mainro=subprocess.run(["git", "-C", MAINRO, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip(),
               B3=dict(mean=m, raters=[per_rater[r] for r in (0, 1, 2, 3)], raters_same_sign=same, verdict=verdict,
                       songs_read=len(songs), bars_valued=sum(len(x) for _, x in songs)))
    if DRY: res["B3"]["mean"] = {k: v for k, v in m.items() if k in ("rows", "songs", "power")}; res["B3"]["raters"] = "dry"
    json.dump(res, open(os.path.join(HERE, "result_dry.json" if DRY else "result.json"), "w"), indent=1, default=float)
    print(json.dumps(res, default=float))


if __name__ == "__main__":
    main()
