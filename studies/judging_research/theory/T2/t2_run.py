"""t2_run.py: T2a to T2c as PREDICTION.md (this folder) fixes them, run once, in order, stopping at the first kill.

  python3 -I t2_run.py core   /home/claude/corp/mtc /home/claude/corp/t2/core_out.jsonl.gz
  python3 -I t2_run.py tests  /home/claude/corp/t2/core_out.jsonl.gz  RESULT_raw.json

Both steps refuse unless PREDICTION.md and this file are committed, unmodified and pushed on origin/judging-research,
and core.py (taken from origin/main) has the pinned blob.
"""
import gzip, hashlib, json, math, os, subprocess, sys
import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
CORE_BLOB = "2f9d9fb08c71aa73c5a4866595b84a67530bc931"
CORE, LOOSE = 0.8, 0.4
REPS = 999
BOOT, BOOT_SEED = 1000, 20261212


def git(*a):
    return subprocess.run(["git", "-C", REPO] + list(a), capture_output=True, text=True).stdout.strip()


def pushed_clean(path):
    rel = os.path.relpath(path, REPO)
    if git("status", "--porcelain", "--", rel):
        return False
    head = git("rev-parse", "HEAD:" + rel)
    remote = git("rev-parse", "origin/judging-research:" + rel)
    return bool(head) and head == remote


def guard():
    git("fetch", "origin", "judging-research")
    for p in ("PREDICTION.md", "t2_run.py"):
        if not pushed_clean(os.path.join(HERE, p)):
            raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed: nothing read")


def core_py(scratch):
    git("fetch", "origin", "main")
    blob = git("rev-parse", "origin/main:studies/t2_core/core.py")
    if blob != CORE_BLOB:
        raise SystemExit("REFUSED: core.py on main is not the pinned blob " + CORE_BLOB)
    os.makedirs(scratch, exist_ok=True)
    fp = os.path.join(scratch, "core.py")
    open(fp, "w").write(subprocess.run(["git", "-C", REPO, "cat-file", "blob", blob], capture_output=True, text=True).stdout)
    if subprocess.run(["git", "hash-object", fp], capture_output=True, text=True).stdout.strip() != CORE_BLOB:
        raise SystemExit("REFUSED: extracted core.py does not hash to the pin")
    return fp


def S_of(C):
    C = np.asarray(C)
    return float(((C >= CORE).sum() + (C <= LOOSE).sum()) / C.size)


def t2a(fams):
    out = []
    for f in fams:
        mats = [np.asarray(d["c"], dtype=np.int8) for d in f["draws"]]
        real = float(np.mean([S_of(m.mean(axis=0)) for m in mats]))
        rng = np.random.default_rng(int(hashlib.md5(("T2a:" + f["family"]).encode()).hexdigest()[:8], 16))
        null = np.empty(REPS)
        for r in range(REPS):
            s = 0.0
            for m in mats:
                pm = rng.permuted(m, axis=1)          # each row (version) scattered independently over the sites
                s += S_of(pm.mean(axis=0))
            null[r] = s / len(mats)
        p95 = float(np.percentile(null, 95))
        out.append(dict(family=f["family"], size=f["size"], S=real, S_core_py=f["S"], kappa=f["kappa"], lam=f["lambda"],
                        mu=f["mu"], null_median=float(np.median(null)), null_p95=p95, sharper=bool(real > p95),
                        p=float((1 + (null >= real).sum()) / (REPS + 1)), len=f["medoid_len_median"]))
    share = float(np.mean([o["sharper"] for o in out]))
    verdict = "predicted" if share >= 0.70 else ("KILLED" if share < 0.60 else "short of prediction, not killed")
    med = lambda k: float(np.median([o[k] for o in out]))
    return dict(N=len(out), share_sharper=share, verdict=verdict,
                medians=dict(S=med("S"), kappa=med("kappa"), lam=med("lam"), mu=med("mu"), null_S=med("null_median")),
                families=out)


def mh(strata, feat):
    num = den = 0.0
    for sites, C in strata:
        x = np.array([bool(s[feat]) for s in sites]); y = np.asarray(C) >= CORE
        n = len(x)
        if y.all() or (~y).all():
            continue
        a = (y & x).sum(); b = (y & ~x).sum(); c = (~y & x).sum(); d = (~y & ~x).sum()
        num += a * d / n; den += b * c / n
    return num / den if den else (float("inf") if num else float("nan"))


def t2b(fams):
    by_fam = [[(d["sites"], d["C"]) for d in f["draws"]] for f in fams]
    allst = [s for fs in by_fam for s in fs]
    res = {}
    rng = np.random.default_rng(BOOT_SEED)
    boots = {k: [] for k in ("phrase_final", "downbeat", "first_after_pickup")}
    for _ in range(BOOT):
        idx = rng.integers(0, len(by_fam), len(by_fam))
        st = [s for i in idx for s in by_fam[i]]
        for k in boots:
            boots[k].append(mh(st, k))
    for k in boots:
        b = np.asarray(boots[k]); b = b[~np.isnan(b)]
        res[k] = dict(OR=mh(allst, k), ci95=[float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))])
    pf, db = res["phrase_final"]["OR"], res["downbeat"]["OR"]
    verdict = "predicted" if (pf >= 1.5 and db >= 1.5) else ("KILLED" if (pf < 1.2 and db < 1.2) else "short of prediction, not killed")
    return dict(strata=len(allst), odds=res, verdict=verdict)


def t2c(a_rows):
    S = stats.rankdata([o["S"] for o in a_rows]); Z = stats.rankdata([o["size"] for o in a_rows])
    L = stats.rankdata([o["len"] for o in a_rows])
    X = np.column_stack([np.ones_like(L), L])
    res = lambda y: y - X @ np.linalg.lstsq(X, y, rcond=None)[0]
    r = float(np.corrcoef(res(S), res(Z))[0, 1]); n = len(a_rows)
    t = r * math.sqrt((n - 3) / (1 - r * r)); p = float(2 * stats.t.sf(abs(t), n - 3))
    se = 0.011 * math.sqrt(9588 / n)
    power = float(stats.norm.sf(stats.norm.isf(0.005) - 0.15 / se) + stats.norm.cdf(-stats.norm.isf(0.005) - 0.15 / se))
    verdict = "predicted" if (r >= 0.15 and p < .01) else ("KILLED" if (r < 0.10 or p >= .01) else "short of prediction, not killed")
    return dict(N=n, r_partial=r, p=p, alpha=0.05 / 3, se_run15=se, power_at_015=power, verdict=verdict)


def main():
    guard()
    if sys.argv[1] == "core":
        fp = core_py("/home/claude/corp/t2/scratch")
        os.makedirs(os.path.dirname(sys.argv[3]), exist_ok=True)
        subprocess.run([sys.executable, "-I", fp, "run", sys.argv[2], sys.argv[3]], check=True)
        return
    fams = [json.loads(l) for l in gzip.open(sys.argv[2], "rt")]
    out = dict(rule="studies/judging_research/theory/T2/PREDICTION.md", core_blob=CORE_BLOB, run_of="t2_run.py@" + git("rev-parse", "HEAD"))
    a = t2a(fams)
    out["T2a"] = {k: v for k, v in a.items() if k != "families"}
    out["T2a_families"] = [{k: (round(v, 4) if isinstance(v, float) else v) for k, v in o.items()} for o in a["families"]]
    print("T2a", json.dumps(out["T2a"]))
    if a["verdict"] != "KILLED":
        b = t2b(fams); out["T2b"] = b; print("T2b", json.dumps(b))
        if b["verdict"] != "KILLED":
            c = t2c(a["families"]); out["T2c"] = c; print("T2c", json.dumps(c))
    json.dump(out, open(sys.argv[3], "w"), indent=1)


if __name__ == "__main__":
    main()
