"""Song shapes test 1: the join and the tests (PREDICTION.md). Counts each family's size from the MTC file for the first time,
joins it to shapes.json, prints power, runs the six tests on the test half and their confirmations, the readings that decide
nothing, and writes result.json and RESULT.md from the figures it prints. One command:
python3 -I run.py /home/claude/dl/mtc/MTC-FS-INST-2.0_sequences-1.1.jsonl.gz"""
import sys, os, json, gzip, math, collections, datetime, subprocess
import numpy as np
from scipy import stats
import statsmodels.api as sm
HERE = os.path.dirname(os.path.abspath(__file__))
TESTS = ["S1", "S2", "S3", "S4", "S5", "S6"]
SIGN = dict(S1=-1, S2=1, S3=-1, S4=1, S5=1, S6=1)          # S3: the squared term
NAMES = dict(S1="Arrival dip (calmer arrivals)", S2="The tune teaches itself", S3="Moderate culture surprise (inverted U)",
             S4="A late peak", S5="Arched phrases", S6="Surprise sits in the journey")
K = len(TESTS); ALPHA = 0.05 / K; RHO = 0.10

def pool(vals, min_n=20, other="other"):
    c = collections.Counter(vals); return [v if c[v] >= min_n else other for v in vals]

def design(rows, key, squared=False):
    x = np.array([r[key] for r in rows], float); z = (x - x.mean()) / x.std()
    cols = [z] + ([z ** 2] if squared else [])
    cols += [np.array([r["ln_notes"] for r in rows]), np.array([r["repetition"] for r in rows])]
    ncat = 0
    for f in ("metre", "mode", "decade"):
        v = pool([str(r[f]) for r in rows]); lv = sorted(set(v))
        for l in lv[1:]: cols.append(np.array([1.0 if q == l else 0.0 for q in v])); ncat += 1
    return sm.add_constant(np.column_stack(cols)), 2 + ncat

def fit(rows, key, logistic=False):
    sq = key == "S3"; X, k = design(rows, key, sq); j = 2 if sq else 1
    if logistic:
        y = np.array([1.0 if r["size"] >= 2 else 0.0 for r in rows])
        try: f = sm.Logit(y, X).fit(disp=0, cov_type="HC1"); df = None
        except Exception: return None
    else:
        y = np.log(np.array([r["size"] for r in rows], float)); f = sm.OLS(y, X).fit(cov_type="HC3"); df = f.df_resid
    b, se = float(f.params[j]), float(f.bse[j]); t = b / se; s = SIGN[key]
    p = float(stats.t.sf(s * t, df)) if df else float(stats.norm.sf(s * t)); po = float(stats.t.sf(-s * t, df)) if df else float(stats.norm.sf(-s * t))
    return dict(b=b, se=se, p=p, p_other=po, n=len(rows), k=k + (1 if sq else 0))

def power(n_t, n_c, k_t, k_c):
    z = math.atanh(RHO)
    a = 1 - stats.norm.cdf(stats.norm.ppf(1 - ALPHA) - z * math.sqrt(max(n_t - k_t - 3, 1)))
    c = 1 - stats.norm.cdf(stats.norm.ppf(0.95) - z * math.sqrt(max(n_c - k_c - 3, 1)))
    return float(a * c)

def verdict(pw, t, c):
    if pw < 0.5: return "estimate"
    if t["p"] < ALPHA and c["p"] < 0.05: return "held"
    if t["p_other"] < ALPHA: return "missed, the other way"
    return "missed"

def continuum(rows, seed=20261128, nsur=200):
    from sklearn.cluster import KMeans
    from sklearn.metrics import silhouette_score
    X = np.array([r["dct"] for r in rows if r["dct"]], float); X = (X - X.mean(0)) / X.std(0)
    def best(Z):
        return max(silhouette_score(Z, KMeans(k, n_init=4, random_state=0).fit_predict(Z)) for k in range(2, 7))
    real = best(X); rng = np.random.default_rng(seed); cov = np.cov(X.T)
    sur = [best(rng.multivariate_normal(np.zeros(X.shape[1]), cov, size=len(X))) for _ in range(nsur)]
    return dict(n=len(X), real=float(real), sur95=float(np.percentile(sur, 95)), sur_median=float(np.median(sur)), types=bool(real > np.percentile(sur, 95)))

def main(path):
    sizes = collections.Counter()
    with gzip.open(path, "rt") as fh:
        for line in fh:
            d = json.loads(line)
            if d["type"] == "vocal" and not d["freemeter"] and d["tunefamily"] and len(d["features"]["midipitch"]) >= 16: sizes[d["tunefamily"]] += 1
    S = json.load(open(os.path.join(HERE, "shapes.json")))["shapes"]
    rows = []
    for f, r in S.items():
        r = dict(r); r["size"] = sizes[f]; r["family"] = f; rows.append(r)
    T = [r for r in rows if r["half"] == 0]; C = [r for r in rows if r["half"] == 1]
    L = []; P = lambda s="": (print(s), L.append(s))
    commit = subprocess.run(["git", "-C", HERE, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    P("# Song shapes, test 1: result"); P()
    P("Printed by `python3 -I studies/song_shapes/run.py <MTC file>` at %s (code at %s), which wrote this file and `result.json`. The rule: `PREDICTION.md`." % (datetime.datetime.now().isoformat(timespec="seconds"), commit)); P()
    sz = np.array([r["size"] for r in rows]); P("Families %d (test half %d, confirm half %d). Family size: median %.0f, mean %.2f, most %d; %d of size 1." % (len(rows), len(T), len(C), np.median(sz), sz.mean(), sz.max(), int((sz == 1).sum()))); P()
    res = dict(k=K, alpha=ALPHA, rho_for_power=RHO, n_test=len(T), n_confirm=len(C), tests=[], logistic=[], earliest=[])
    P("K = %d; pass level .05 / %d = %.5f one-sided. Power for a partial correlation of %.2f (test half at the pass level, times the confirm half at .05)." % (K, K, ALPHA, RHO)); P()
    P("## The six tests (deciding)"); P()
    P("| Test | Predicted | Test half: size, p | Confirm half: size, p | Power | Verdict |"); P("|---|---|---|---|---|---|")
    for key in TESTS:
        t = fit(T, key); c = fit(C, key); pw = power(len(T), len(C), t["k"], c["k"]); v = verdict(pw, t, c)
        res["tests"].append(dict(test=key, name=NAMES[key], sign=SIGN[key], test_half=t, confirm_half=c, power=pw, verdict=v))
        P("| %s | %s | %+.4f, %.4f | %+.4f, %.4f | %.2f | %s |" % (NAMES[key], "higher" if SIGN[key] > 0 else ("negative squared term" if key == "S3" else "lower"), t["b"], t["p"], c["b"], c["p"], pw, v))
    P(); vc = collections.Counter(x["verdict"] for x in res["tests"]); P("Verdicts: " + ", ".join("%s %d" % kv for kv in sorted(vc.items()))); P()
    P("Size is the change in log(family size) per standard deviation of the measure (for S3, the squared term), with length, repetition, metre, mode and decade held. p is one-sided in the predicted direction."); P()
    P("## Reported, deciding nothing"); P()
    P("**Collected more than once** (logistic, size 2 or more against 1), same controls:"); P()
    P("| Test | Test half: size, p | Confirm half: size, p |"); P("|---|---|---|")
    for key in TESTS:
        t = fit(T, key, True); c = fit(C, key, True); res["logistic"].append(dict(test=key, test_half=t, confirm_half=c))
        P("| %s | %s | %s |" % (NAMES[key], ("%+.4f, %.4f" % (t["b"], t["p"])) if t else "did not fit", ("%+.4f, %.4f" % (c["b"], c["p"])) if c else "did not fit"))
    P(); P("**The earliest-collected melody instead of the md5 pick** (OLS as above):"); P()
    P("| Test | Test half: size, p | Confirm half: size, p |"); P("|---|---|---|")
    def swap(rr):
        out = []
        for r in rr:
            e = r["earliest"]
            if e: e = dict(e); e["size"] = r["size"]; e["half"] = r["half"]; out.append(e)
            else: out.append(r)
        return out
    TE, CE = swap(T), swap(C)
    for key in TESTS:
        t = fit(TE, key); c = fit(CE, key); res["earliest"].append(dict(test=key, test_half=t, confirm_half=c))
        P("| %s | %+.4f, %.4f | %+.4f, %.4f |" % (NAMES[key], t["b"], t["p"], c["b"], c["p"]))
    P(); cont = continuum(rows); res["continuum"] = cont
    P("**Continuum or types?** Best k-means silhouette (k = 2 to 6) on phrase DCT coefficients 1 to 4, %d melodies: real %.3f, Gaussian surrogates median %.3f, 95th percentile %.3f. %s" % (cont["n"], cont["real"], cont["sur_median"], cont["sur95"], "The real data beat the surrogates: possible types." if cont["types"] else "No sign of types: shape here is a continuum."))
    json.dump(res, open(os.path.join(HERE, "result.json"), "w"), indent=1)
    open(os.path.join(HERE, "RESULT.md"), "w").write("\n".join(L) + "\n")

if __name__ == "__main__":
    main(sys.argv[1])
