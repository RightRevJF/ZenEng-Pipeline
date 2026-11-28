"""info_band (PREDICTION.md). Guarded: python3 test.py run"""
import os, sys, json
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); EXP = os.path.dirname(HERE); sys.path.insert(0, EXP)
import common15 as C, features15 as F
K = 6; ALPHA = 0.05 / K; PRED = 0.10
N = json.load(open("/home/claude/dl/run15/notes15.json"))
def T60(notes):
    w = sorted([tuple(n) for n in notes if n[1] > 0], key=lambda x: (x[0], x[2]))[:60]
    if len(w) < 60: return np.nan
    jt = [(p % 12, int(round(d * 12))) for _, d, p in w]; import collections
    c = np.array(list(collections.Counter(jt).values()), float); q = c / c.sum(); return float(-(q * np.log2(q)).sum()) * F.strip_len(jt)
R = C.tables()
for r in R:
    v = N["hook"].get(r["vid"]) if r["src"] == "H" else N["lakh"].get(r["key"]); r["T60"] = T60(v["notes"]) if v else np.nan
x = np.array([-abs(np.log(r["T60"] / 100.0)) if np.isfinite(r["T60"]) else np.nan for r in R])
n0 = C.n_within(R, x); pw, se_a = C.power(PRED, n0, ALPHA)
print("rows with T60", int(np.isfinite(x).sum()), "within", n0, "power", round(pw, 3), "se", round(se_a, 4), "median T60 H", np.nanmedian([r["T60"] for r in R if r["src"] == "H"]), "L", np.nanmedian([r["T60"] for r in R if r["src"] == "L"]))
if sys.argv[1:] != ["run"]: sys.exit(0)
info = C.load_outcomes(R, HERE, [os.path.join(HERE, "test.py"), os.path.join(EXP, "features15.py"), os.path.join(EXP, "notes15.py")])
out = dict(outcome_info=info, alpha=ALPHA, power_before_join=pw, se_assumed=se_a, test=C.full_test(R, x, PRED, ALPHA, pw >= 0.2))
lt = np.log([r["T60"] if np.isfinite(r["T60"]) else np.nan for r in R]); z1 = C.zsrc(R, lt)
# inverted U reading: y on z(lnT) and z(lnT)^2 (both sources pooled), peak in bits
# joint fit
mm, Rj, Xj = C.pooled(R, z1, "y"); pos = {id(r): i for i, r in enumerate(R)}; idx = [pos[id(r)] for r in Rj]; sq0 = (z1[idx]) ** 2; sq = (sq0 - sq0.mean()) / sq0.std()
Xq = np.column_stack([Xj[:, :1], sq, Xj[:, 1:]]); y = C.zsrc(Rj, [r["y"] for r in Rj]); m = C.C5.lpm(Xq, y, [r["src"] + ":" + r["artist"] for r in Rj])
b1, b2 = float(m["b"][0]), float(m["b"][1])
zs = -b1 * sq0.std() / (2 * b2) if b2 != 0 else np.nan; lH = lt[[i for i, r in enumerate(R) if r['src'] == 'H' and np.isfinite(lt[i])]]
out["inverted_U"] = dict(b_lin=b1, se_lin=float(m["se"][0]), b_sq=b2, se_sq=float(m["se"][1]), p_sq=float(m["p"][1]), peak_z=float(zs), peak_bits_on_hooktheory_scale=float(np.exp(lH.mean() + zs * lH.std())), bends_down=bool(b2 < 0))
out["fit_reading"] = C.pooled([r for r in R if r["src"] == "H"], x[[i for i, r in enumerate(R) if r["src"] == "H"]], "FIT")[0]
out["median_T60"] = dict(H=float(np.nanmedian([r["T60"] for r in R if r["src"] == "H"])), L=float(np.nanmedian([r["T60"] for r in R if r["src"] == "L"])))
json.dump(out, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float); print(json.dumps(out, indent=1, default=float))
