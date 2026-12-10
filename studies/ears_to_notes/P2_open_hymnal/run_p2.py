"""run_p2.py <openhymnal Complete dir> <printings.json>: PREDICTION.md's rule."""
import sys, os, re, json, glob, statistics, collections, math
import numpy as np
from scipy.stats import rankdata, pearsonr
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "tables", "metre_atlas"))
import hymn_parse as HP, pronouncing
FUNCTION = set("a an the and but or nor for so yet of to in on at by with from up as is are was were be been am do does did has have had will shall would should may might can could must not no i me my mine we us our ours you your yours thou thee thy thine ye he him his she her hers it its they them their theirs this that these those who whom whose which what o oh if than then there where when while all each".split())


def stresses(sylls):
    """sylls: list of dicts with syl, joins. Returns 1/0/None a syllable, word by word."""
    out = []; word = []
    def flush():
        if not word: return
        w = re.sub(r"[^a-z']", "", "".join(word).lower()).strip("'"); n = len(word); st = None
        if n == 1: st = [0 if w in FUNCTION else 1]
        else:
            for pr in pronouncing.phones_for_word(w):
                s = [int(c) for c in pronouncing.stresses(pr)]
                if len(s) == n: st = [1 if x == 1 else 0 for x in s]; break
        out.extend(st if st else [None] * n); word.clear()
    for x in sylls:
        word.append(x["syl"])
        if not x["joins"]: flush()
    flush(); return out


def read(path):
    h = HP.parse(path); s = h["stanzas"].get(1, []); bl = h["barlen"]
    if len(s) < 16 or not bl: return None
    st = stresses(s); lines = [[]]
    for i, (x, t) in enumerate(zip(s, st)):
        if i and re.match(r"[\"'(]*[A-Z]", x["syl"]) and not s[i - 1]["joins"] and len(lines[-1]) >= 4: lines.append([])
        lines[-1].append(dict(x, st=t))
    lines = [L for L in lines if len(L) >= 4]
    if len(lines) < 2: return None
    khh = []; kh = []; kd = []
    for L in lines:
        ks = [n for n in L if n["st"] == 1]
        if not ks: continue
        k = ks[-1]; med = statistics.median(n["dur"] for n in L); top = max(n["p"] for n in L)
        held = k["dur"] >= 1.5 * med; high = k["p"] >= top - 2; khh.append(held and high); kh.append(high); kd.append(held)
    bass = sorted(h["voices"].get("S2V2", []), key=lambda n: n["on"]); bass = [n for n in bass if n["p"] is not None]
    def bass_pc(t):
        c = [n for n in bass if n["on"] <= t < n["on"] + n["dur"]]; return c[-1]["p"] % 12 if c else None
    goes = []; under = []; beat = 12 if bl % 12 == 0 and h["metre"] not in ("6/8", "9/8") else 18
    for L in lines:
        i = 0
        while i < len(L):
            j = i
            while j + 1 < len(L) and L[j + 1]["p"] == L[i]["p"]: j += 1
            if j - i + 1 >= 3:
                if j + 1 < len(L): nx = L[j + 1]; goes.append(nx["st"] == 1 and nx["on"] % beat == 0)
                else: goes.append(False)
                pcs = {bass_pc(n["on"]) for n in L[i:j + 1]} - {None}; 
                if pcs: under.append(len(pcs) > 1)
            i = j + 1
    m = lambda v: (sum(v) / len(v)) if v else None
    return dict(KEY_HELD_HIGH=m(khh), KEY_HIGH=m(kh), KEY_HELD=m(kd), RUN_GOES=m(goes), RUN_MOVES_UNDER=m(under), lines=len(lines), barlen=bl, runs=len(goes))


def main(D, PJ):
    P = json.load(open(PJ)); rows = {}
    for f in sorted(glob.glob(os.path.join(D, "*", "*.abc"))):
        t = open(f, errors="ignore").read(); m = re.search(r"\nC:\s*Music:\s*'([^']+)'\s*([^\n]*)", t)
        if not m: continue
        nm = re.sub(r"\s*\(.*?\)", "", m.group(1)).strip().upper(); y = re.search(r"(1[0-9]{3})", m.group(2)); pr = P.get(nm)
        if nm in rows or not y or not isinstance(pr, list) or not pr: continue
        ex = [r["n"] for r in pr if r["title"].strip().upper() == nm] or [r["n"] for r in pr if re.sub(r"\s*[\[(].*", "", r["title"]).strip().upper() == nm]
        if not ex or max(ex) < 1: continue
        try: d = read(f)
        except Exception: d = None
        if d: rows[nm] = dict(d, year=int(y.group(1)), n=max(ex))
    R = list(rows.values()); print("tunes read with a year and printings:", len(R), "| median printings", statistics.median(r["n"] for r in R))
    yr = np.array([r["year"] for r in R], float); ln = np.array([math.log(r["n"]) for r in R]); print("year against printings (Spearman):", round(float(pearsonr(rankdata(yr), rankdata(ln))[0]), 3))
    out = {}
    print("| reading | tunes | rho, year and bar held | p | mean |"); print("|---|---|---|---|---|")
    for k in ("KEY_HELD_HIGH", "KEY_HIGH", "KEY_HELD", "RUN_GOES", "RUN_MOVES_UNDER"):
        ok = [i for i, r in enumerate(R) if r[k] is not None]; x = rankdata([R[i][k] for i in ok]); yv = rankdata(ln[ok])
        C = np.c_[np.ones(len(ok)), rankdata(yr[ok]), rankdata([R[i]["barlen"] for i in ok])]; res = lambda u: u - C @ np.linalg.lstsq(C, u, rcond=None)[0]
        r, p = pearsonr(res(x), res(yv)); out[k] = dict(n=len(ok), rho=round(float(r), 3), p=round(float(p), 4), mean=round(float(np.mean([R[i][k] for i in ok])), 3))
        print(f"| {k} | {len(ok)} | {r:+.3f} | {p:.3g} | {out[k]['mean']} |")
    json.dump(dict(tunes=len(R), readings=out), open(os.path.join(HERE, "result.json"), "w"), indent=1)


if __name__ == "__main__": main(sys.argv[1], sys.argv[2])
