"""FIT_NO_PITCH (FIT2) on B3: the bench's B3 (BENCH.md; bench2.py's B3 block, copied, made two-sided as PREDICTION.md says).
Bar value: each read line's FIT2 (and, reported beside, FIT, the first form), placed at the line's nucleus bar exactly as pr03.b3_values
places NUCLEUS_PEAK (pr03.py at c5d3a653, blob 2ed263c9, read unchanged; only the value taken from read_line differs).
Rule: PREDICTION.md beside this file (judging research, 15 Dec 2026).   python3 run.py [--dry]"""
import os, sys, json, glob, math, random, subprocess, importlib.util, collections
import numpy as np
from scipy import stats
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); BENCH = os.path.dirname(HERE); JR = os.path.join(os.path.dirname(BENCH), "judging_research")
sys.path[:0] = [os.path.join(JR, "run12", "experiments")]
import common12 as C12
DRY = "--dry" in sys.argv
P_PATH = "/home/claude/lv8new/studies/bench/pr03.py"; P_BLOB = "2ed263c9494abaa308b75821b8fb2a905de6b306"
if subprocess.run(["git", "hash-object", P_PATH], capture_output=True, text=True).stdout.strip() != P_BLOB: raise SystemExit("REFUSED: pr03.py blob")
if not DRY:
    for p in (os.path.join(HERE, "PREDICTION.md"), os.path.join(HERE, "run.py")):
        if not C12._pushed_clean(p): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed: no rating read")
_s = importlib.util.spec_from_file_location("pr03_new", P_PATH); P = importlib.util.module_from_spec(_s); _s.loader.exec_module(P)
CORP = "/home/claude/corp/CoCoPops/Billboard/Data"
_spec = importlib.util.spec_from_file_location("j6run", os.path.join(JR, "framework", "J6_moments", "run.py"))
J6 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(J6)
K = 1; ALPHA = 0.05 / K; DEFF = 3.0; EFFECT = 0.05


def values(S, key):
    """pr03.b3_values, line for line, with read_line's `key` in place of 'peak'"""
    bars = S["bars"]; vals = collections.defaultdict(list)
    for line in S["lines"]:
        L = []
        for n in line:
            if n.get("syl") == "_":
                if L: L[-1]["dur"] += n["dur"] * 12
                continue
            if not n.get("syl") or n.get("stress") is None: continue
            b = bars[n["bar"]]; num, den = b["meter"]
            pos = int(round((n["on"] - b["start"]) * 12)); Lb = int(round((b["end"] - b["start"]) * 12))
            L.append(dict(on=n["on"], dur=n["dur"] * 12, midi=n["midi"], stress=bool(n["stress"]), content=bool(n["content"]),
                          word=None, wtext=n["word"], bar=n["bar"], text=n["syl"], w=P.weight(pos, Lb, den == 8 and num % 3 == 0)))
        if not L: continue
        wid = -1
        for x, n in zip(L, [n for n in line if n.get("syl") and n.get("syl") != "_" and n.get("stress") is not None]):
            if n.get("wpos", 0) == 0: wid += 1
            x["word"] = wid
        lastc = max((x["word"] for x in L if x["content"] and x["stress"]), default=None)
        if lastc is None: continue
        for x in L: x["s"] = 0 if not x["stress"] else (2 if x["content"] else 1)
        nuc = next(x for x in L if x["word"] == lastc and x["stress"]); nuc["s"] = 3
        r = P.read_line(L, question=any("?" in x["text"] for x in L))
        if r is None or r.get(key) is None: continue
        vals[nuc["bar"]].append(r[key])
    return {b: float(np.mean(v)) for b, v in vals.items()}


def b3(songs, ch):
    per = {}
    for r in ("mean", 0, 1, 2, 3):
        rows3 = []
        for S, X in songs:
            x = X[ch]; resp = J6.responses(S)[("A", r)]; bs = [b for b in sorted(x) if b in resp]
            if len(bs) < 3: continue
            xv = np.array([x[b] for b in bs], float); sd = xv.std()
            if sd <= 0: continue
            zz = (xv - xv.mean()) / sd; rows3 += [(S["name"], resp[b], q) for b, q in zip(bs, zz)]
        fr = J6.fit(rows3, [])
        if r == "mean":
            n = len(rows3); se0 = math.sqrt(DEFF / n) if n else float("inf"); zc = stats.norm.ppf(1 - ALPHA / 2)
            power = float(stats.norm.cdf(EFFECT / se0 - zc) + stats.norm.cdf(-EFFECT / se0 - zc))
            p2 = float(2 * stats.t.sf(abs(fr["t"]), fr["df"])) if fr else None
            per["mean"] = dict(fr or {}, rows=n, songs=len({x[0] for x in rows3}), power=round(power, 3), p_two_sided=p2)
        else: per[r] = None if fr is None else round(fr["beta"], 4)
    m = per["mean"]; sg = np.sign(m.get("beta", 0) or 0); same = sum(1 for r in (0, 1, 2, 3) if per[r] is not None and np.sign(per[r]) == sg)
    if DRY: v = "dry (noise ratings)"
    elif m.get("power", 0) < 0.2: v = "below power (a reading)"
    elif m["p_two_sided"] < ALPHA and same >= 3: v = "a sign: the prediction of none is broken"
    else: v = "no sign, as derived"
    out = dict(mean=m, raters=[per[r] for r in (0, 1, 2, 3)], raters_same_sign_as_mean=same, verdict=v)
    if DRY: out = dict(rows=m.get("rows"), songs=m.get("songs"), power=m.get("power"), verdict=v)
    return out


def main():
    rng = random.Random(20261210); songs = []
    for f in sorted(glob.glob(os.path.join(CORP, "*.varms.hum"))):
        S = J6.parse(f, rng)
        if len(S["notes"]) < 2: continue
        J6.words_and_stress(S); J6.features(S)
        songs.append((S, {"FIT2": values(S, "fit2"), "FIT": values(S, "fit")}))
    res = dict(rule="PREDICTION.md", dry=DRY, K=K, alpha=ALPHA, pr03_blob=P_BLOB, FIT2=b3(songs, "FIT2"), FIT_reported=b3(songs, "FIT"),
               songs_read=len(songs))
    json.dump(res, open(os.path.join(HERE, "result_dry.json" if DRY else "result.json"), "w"), indent=1, default=float)
    print(json.dumps(res, default=float))


if __name__ == "__main__":
    main()
