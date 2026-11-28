"""Song shapes test 3 (PREDICTION_essen.md): counts each title's melodies and collections for the first time, joins them to
essen_shapes.json, prints power, runs the deciding test and the logistic reading, and writes result_essen.json and
RESULT_essen.md from the figures it prints. python3 -I run_essen.py"""
import os, sys, json, math, collections, datetime, subprocess
import numpy as np
from scipy import stats
import statsmodels.api as sm
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import measures_essen as M
RHO = 0.05; ALPHA = 0.05

def pool(vals, min_n=20):
    c = collections.Counter(vals); return [v if c[v] >= min_n else "other" for v in vals]

def X_of(rows):
    x = np.array([r["arched"] for r in rows], float); z = (x - x.mean()) / x.std()
    cols = [z, np.array([r["ln_notes"] for r in rows]), np.array([r["repetition"] for r in rows])]
    for f in ("metre", "collection"):
        v = pool([r[f] for r in rows])
        for l in sorted(set(v))[1:]: cols.append(np.array([1.0 if q == l else 0.0 for q in v]))
    return sm.add_constant(np.column_stack(cols)), len(cols) - 1

def ols(rows):
    X, k = X_of(rows); y = np.log(np.array([r["n_versions"] for r in rows], float)); f = sm.OLS(y, X).fit(cov_type="HC3"); t = f.params[1] / f.bse[1]
    return dict(b=float(f.params[1]), se=float(f.bse[1]), p=float(stats.t.sf(t, f.df_resid)), p_other=float(stats.t.sf(-t, f.df_resid)), n=len(rows), k=k)

def logit(rows):
    X, k = X_of(rows); y = np.array([1.0 if r["n_collections"] >= 2 else 0.0 for r in rows])
    try: f = sm.Logit(y, X).fit(disp=0, cov_type="HC1")
    except Exception: return None
    return dict(b=float(f.params[1]), p=float(stats.norm.sf(f.params[1] / f.bse[1])), events=int(y.sum()))

def power(nt, nc, k):
    z = math.atanh(RHO); a = 1 - stats.norm.cdf(stats.norm.ppf(1 - ALPHA) - z * math.sqrt(max(nt - k - 3, 1)))
    c = 1 - stats.norm.cdf(stats.norm.ppf(0.95) - z * math.sqrt(max(nc - k - 3, 1))); return float(a * c)

def main():
    nv = collections.Counter(); nc = collections.defaultdict(set)
    for stem in M.GERMAN:
        for t in M.tunes(os.path.join(M.CORPUS, stem + ".abc")):
            if not t["T"] or t["M"] in ("", "none"): continue
            ks = M.keysig(t["K"]); ph = [q for q in (M.phrase_pitches(l, ks) for l in t["body"]) if q]
            if sum(len(q) for q in ph) < 16 or len(ph) < 2: continue
            k = M.title_key(t["T"][0])
            if len(k) < 4: continue
            nv[k] += 1; nc[k].add(M.collection_of(stem))
    S = json.load(open(os.path.join(HERE, "essen_shapes.json")))["shapes"]
    rows = [dict(r, n_versions=nv[k], n_collections=len(nc[k])) for k, r in S.items()]
    T = [r for r in rows if r["half"] == 0]; C = [r for r in rows if r["half"] == 1]
    L = []; P = lambda s="": (print(s), L.append(s))
    commit = subprocess.run(["git", "-C", HERE, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    P("# Song shapes, test 3 (German folk songs): result"); P()
    P("Printed by `python3 -I studies/song_shapes/run_essen.py` at %s (code at %s), which wrote this file and `result_essen.json`. The rule: `PREDICTION_essen.md`." % (datetime.datetime.now().isoformat(timespec="seconds"), commit)); P()
    v = np.array([r["n_versions"] for r in rows]); c2 = sum(1 for r in rows if r["n_collections"] >= 2)
    P("Titles %d (test half %d, confirm half %d). Versions per title: %d with one, %d with two or more, most %d. In two or more collections: %d." % (len(rows), len(T), len(C), int((v == 1).sum()), int((v >= 2).sum()), int(v.max()), c2))
    P("(The rule's own pre-join counts, 4,441 and 710, mixed counts made before and after the 16-note filter; these are the true ones.)"); P()
    t = ols(T); c = ols(C); pw = power(len(T), len(C), t["k"])
    verdict = "estimate" if pw < 0.5 else "held" if (t["p"] < ALPHA and c["p"] < 0.05) else "missed, the other way" if t["p_other"] < ALPHA else "missed"
    P("## The deciding test: arched phrases"); P()
    P("| Half | Size (log versions per SD) | p, one-sided | n |"); P("|---|---|---|---|")
    P("| Test | %+.4f | %.4f | %d |" % (t["b"], t["p"], t["n"])); P("| Confirm | %+.4f | %.4f | %d |" % (c["b"], c["p"], c["n"])); P()
    P("Power for a partial correlation of %.2f: %.2f. **Verdict: %s.**" % (RHO, pw, verdict)); P()
    a = logit(T); b = logit(C)
    P("## Reported, deciding nothing"); P()
    P("Found in two or more collections (logistic), arched phrases: test half %s; confirm half %s." % (
        ("%+.4f, p %.4f, %d titles" % (a["b"], a["p"], a["events"])) if a else "did not fit", ("%+.4f, p %.4f, %d titles" % (b["b"], b["p"], b["events"])) if b else "did not fit"))
    json.dump(dict(test_half=t, confirm_half=c, power=pw, verdict=verdict, logistic=dict(test_half=a, confirm_half=b)), open(os.path.join(HERE, "result_essen.json"), "w"), indent=1)
    open(os.path.join(HERE, "RESULT_essen.md"), "w").write("\n".join(L) + "\n")

if __name__ == "__main__":
    main()
