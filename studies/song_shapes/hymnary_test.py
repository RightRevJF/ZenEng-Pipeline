"""Song shapes test 2 (PREDICTION_hymnary.md): arched openings against Hymnary Total Instances. Reads the CSV the writer exported
from hymnary.org/tunes (outside the repository), prints counts and power, runs the deciding test and the readings that decide
nothing, and writes result_hymnary.json and RESULT_hymnary.md from the figures it prints.
python3 -I hymnary_test.py <path to the exported CSV>"""
import sys, os, csv, re, math, hashlib, collections, datetime, subprocess, json
import numpy as np
from scipy import stats
import statsmodels.api as sm
HERE = os.path.dirname(os.path.abspath(__file__)); RHO = 0.05; ALPHA = 0.05
MAJ = [0, 2, 4, 5, 7, 9, 11]; MIN = [0, 2, 3, 5, 7, 8, 10]
NEED = ["id", "incipit", "meter", "tune key", "total instances", "tune is public domain"]

def col(header, name):
    for i, h in enumerate(header):
        if h.strip().lower() == name: return i
    return None

def pitches(incipit, minor):
    degs = [int(m.group(1)) for m in re.finditer(r"[#b]?([1-7])", incipit or "")]
    if not degs: return []
    scale = MIN if minor else MAJ; out = []; prev = None
    for d in degs:
        if prev is None: q = d - 1
        else: q = min((d - 1 + 7 * o for o in (-2, -1, 0, 1, 2)), key=lambda x: (abs(x - prev), x))
        prev = q; out.append(12 * (q // 7) + scale[q % 7])
    return out

def arched(p):
    x = np.interp(np.linspace(0, len(p) - 1, 50), np.arange(len(p)), np.array(p, float)); n = np.arange(50)
    return -float(np.sum(x * np.cos(np.pi * (n + 0.5) * 2 / 50))) / 50

def others(p):
    p = np.array(p); i = int(np.argmax(p)); pos = i / (len(p) - 1); iv = np.abs(np.diff(p))
    return dict(late_peak=1.0 if 0.5 <= pos <= 0.85 else 0.0, peak_pos=pos, range=float(p.max() - p.min()), leaps=float((iv > 4).mean()))

def pool(vals, top=None, min_n=None):
    c = collections.Counter(vals)
    keep = set(v for v, _ in c.most_common(top)) if top else set(v for v, n in c.items() if n >= min_n)
    return [v if v in keep else "other" for v in vals]

def X_of(rows, key):
    x = np.array([r[key] for r in rows], float); z = (x - x.mean()) / x.std()
    cols = [z, np.array([r["n"] for r in rows], float)]
    for f, top in (("meter", 30), ("mode", None), ("pd", None)):
        v = pool([r[f] for r in rows], top=top) if top else [r[f] for r in rows]
        for l in sorted(set(v))[1:]: cols.append(np.array([1.0 if q == l else 0.0 for q in v]))
    return sm.add_constant(np.column_stack(cols)), len(cols) - 1

def ols(rows, key, sign=1):
    X, k = X_of(rows, key); y = np.log(np.array([r["inst"] for r in rows], float))
    f = sm.OLS(y, X).fit(cov_type="HC3"); t = f.params[1] / f.bse[1]
    r2c = sm.OLS(y, X[:, [0] + list(range(2, X.shape[1]))]).fit().rsquared
    return dict(b=float(f.params[1]), p=float(stats.t.sf(sign * t, f.df_resid)), p_other=float(stats.t.sf(-sign * t, f.df_resid)), n=len(rows), k=k, dr2=float(f.rsquared - r2c))

def logit(rows, key):
    X, k = X_of(rows, key); y = np.array([1.0 if r["inst"] >= 2 else 0.0 for r in rows])
    try: f = sm.Logit(y, X).fit(disp=0, cov_type="HC1")
    except Exception: return None
    return dict(b=float(f.params[1]), p=float(stats.norm.sf(f.params[1] / f.bse[1])))

def power(nt, nc, k):
    z = math.atanh(RHO); a = 1 - stats.norm.cdf(stats.norm.ppf(1 - ALPHA) - z * math.sqrt(max(nt - k - 3, 1)))
    c = 1 - stats.norm.cdf(stats.norm.ppf(0.95) - z * math.sqrt(max(nc - k - 3, 1))); return float(a * c)

def main(path):
    with open(path, newline="", encoding="utf-8-sig") as fh:
        rd = csv.reader(fh); header = next(rd); idx = {n: col(header, n) for n in NEED}
        missing = [n for n, i in idx.items() if i is None]
        if missing: sys.exit("missing columns: %s (header: %s)" % (missing, header))
        rows = []; read = 0
        for r in rd:
            read += 1
            try: inst = int(float((r[idx["total instances"]] or "0").replace(",", "")))
            except ValueError: continue
            key = (r[idx["tune key"]] or "").lower(); minor = "minor" in key
            p = pitches(r[idx["incipit"]], minor)
            if len(p) < 10 or inst < 1: continue
            d = dict(id=r[idx["id"]], inst=inst, n=len(p), meter=(r[idx["meter"]] or "unknown").strip(), mode=("minor" if minor else "major" if "major" in key else "other"),
                     pd=(r[idx["tune is public domain"]] or "unknown").strip().lower(), arched=arched(p), half=int(hashlib.md5(r[idx["id"]].encode()).hexdigest(), 16) % 2)
            d.update(others(p)); rows.append(d)
    L = []; P = lambda s="": (print(s), L.append(s))
    commit = subprocess.run(["git", "-C", HERE, "rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    T = [r for r in rows if r["half"] == 0]; C = [r for r in rows if r["half"] == 1]
    P("# Song shapes, test 2 (Hymnary): result"); P()
    P("Printed by `python3 -I studies/song_shapes/hymnary_test.py <CSV>` at %s (code at %s), which wrote this file and `result_hymnary.json`. The rule: `PREDICTION_hymnary.md`." % (datetime.datetime.now().isoformat(timespec="seconds"), commit)); P()
    inst = np.array([r["inst"] for r in rows]); P("Rows read %d; tunes used %d (test half %d, confirm half %d). Total Instances: median %.0f, mean %.1f, most %d; %d with 1." % (read, len(rows), len(T), len(C), np.median(inst), inst.mean(), inst.max(), int((inst == 1).sum()))); P()
    t = ols(T, "arched"); c = ols(C, "arched"); pw = power(len(T), len(C), t["k"])
    v = "estimate" if pw < 0.5 else "held" if (t["p"] < ALPHA and c["p"] < 0.05) else "missed, the other way" if t["p_other"] < ALPHA else "missed"
    P("## The deciding test: arched opening"); P()
    P("| Half | Size (log instances per SD) | p, one-sided | Incremental R² | n |"); P("|---|---|---|---|---|")
    P("| Test | %+.4f | %.4f | %.4f | %d |" % (t["b"], t["p"], t["dr2"], t["n"])); P("| Confirm | %+.4f | %.4f | %.4f | %d |" % (c["b"], c["p"], c["dr2"], c["n"])); P()
    P("Power for a partial correlation of %.2f: %.2f. **Verdict: %s.**" % (RHO, pw, v)); P()
    res = dict(deciding=dict(test_half=t, confirm_half=c, power=pw, verdict=v), others={}, logistic={})
    P("## Reported, deciding nothing"); P()
    P("| Measure | Test half: size, p (positive direction) | Confirm half: size, p |"); P("|---|---|---|")
    for key in ("late_peak", "peak_pos", "range", "leaps"):
        a = ols(T, key); b = ols(C, key); res["others"][key] = dict(test_half=a, confirm_half=b)
        P("| %s | %+.4f, %.4f | %+.4f, %.4f |" % (key, a["b"], a["p"], b["b"], b["p"]))
    P(); a = logit(T, "arched"); b = logit(C, "arched"); res["logistic"] = dict(test_half=a, confirm_half=b)
    P("Taken up more than once (logistic), arched opening: test half %s; confirm half %s." % (("%+.4f, p %.4f" % (a["b"], a["p"])) if a else "did not fit", ("%+.4f, p %.4f" % (b["b"], b["p"])) if b else "did not fit"))
    json.dump(res, open(os.path.join(HERE, "result_hymnary.json"), "w"), indent=1)
    open(os.path.join(HERE, "RESULT_hymnary.md"), "w").write("\n".join(L) + "\n")

if __name__ == "__main__":
    main(sys.argv[1])
