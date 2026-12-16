"""pc.py: FRAMEWORK prediction P-c, where returns vary (reports/research_vectors/rules/Pc_RULE.md on research-vectors at ce607348),
as Pc/PREDICTION.md maps it clause by clause. CoCoPops, the bench's 77 records, through pab.py's loader and lines (read-only).

    python3 pc.py --selftest     the return reader on made-up lines
    python3 pc.py --dry          counts only: songs, lines, returns, qualifying songs; no D, A, share or correlation
    python3 pc.py --run          the reading; refuses unless pc.py and PREDICTION.md are committed, unmodified and pushed"""
import os, sys, re, json, collections
import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__)); FWP = os.path.dirname(HERE); JR = os.path.dirname(os.path.dirname(FWP))
sys.path[:0] = [FWP, os.path.join(JR, "run12", "experiments")]
LINE_OPTS = dict(sung="lead_or_syl", graces="keep", line_def="lyric", boundary="instance", sublabels="section", pickup="merge")
TOL = 1e-6


def words(notes, text_of):
    s = ""
    for n in notes:
        t = text_of(n)
        if not t: continue
        s += (t if t.startswith("-") else " " + t)
    s = s.replace("-", "").lower()
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9 ]", "", s)).strip()


def shape(notes):
    iv = [b["midi"] - a["midi"] for a, b in zip(notes, notes[1:])]
    dr = [b["dur"] / a["dur"] for a, b in zip(notes, notes[1:])]
    return iv, dr


def changed_positions(src, ret):
    """positions 1..n-1 (the note's index in the line) where the interval into the note or its duration ratio differs; equal counts only"""
    i1, d1 = shape(src); i2, d2 = shape(ret)
    return [k + 1 for k in range(len(i1)) if i1[k] != i2[k] or abs(d1[k] - d2[k]) > TOL]


def returns(lines):
    """lines: list of (words, notes) in sung order. Returns a list of returns with h, source, exact, adjacent, equal, changed, varied_end."""
    first = {}; last_idx = {}; count = collections.Counter(); out = []
    for idx, (w, ns) in enumerate(lines):
        if not w: continue
        count[w] += 1
        if w not in first: first[w] = idx; last_idx[w] = idx; continue
        src = lines[first[w]][1]; equal = len(src) == len(ns)
        ch = changed_positions(src, ns) if equal else None
        exact = bool(equal and not ch)
        adj = last_idx[w] == idx - 1
        n = len(ns); tail = {n - 2, n - 1} & set(range(1, n))
        vend = None if not equal else bool(set(ch) & tail)
        out.append(dict(words=w, h=count[w], idx=idx, exact=exact, adjacent=adj, equal=equal, n=n,
                        changed=None if ch is None else len(ch), changed_pos=ch, varied_end=vend))
        last_idx[w] = idx
    return out


def read_i(R):
    ex = [r["h"] for r in R if r["exact"]]; va = [r["h"] for r in R if not r["exact"]]
    if len(ex) < 2 or len(va) < 2: return None
    return float(np.mean(va) - np.mean(ex))


def read_iia(R):
    E = [r for r in R if r["equal"]]
    byh = collections.defaultdict(lambda: ([], []))
    for r in E: byh[r["h"]][0 if r["adjacent"] else 1].append(r)
    num = den = 0.0; na = nn = 0
    for h, (a, b) in byh.items():
        if not a or not b: continue
        w = min(len(a), len(b)); d = np.mean([r["varied_end"] for r in a]) - np.mean([r["varied_end"] for r in b])
        num += w * d; den += w; na += len(a); nn += len(b)
    if na < 2 or nn < 2: return None
    return float(num / den)


def sign_test(xs):
    nz = [x for x in xs if abs(x) > 1e-12]; pos = sum(1 for x in nz if x > 0)
    p = float(stats.binomtest(pos, len(nz), 0.5, alternative="greater").pvalue) if nz else 1.0
    return dict(n=len(xs), zeros=len(xs) - len(nz), positive=pos, negative=len(nz) - pos, median=float(np.median(xs)) if xs else None, p=p)


def verdict(t):
    if t["n"] < 20: return "under power (no pass)" + ("; kill" if t["median"] is not None and t["median"] <= 0 else "")
    if t["median"] <= 0: return "kill"
    if t["p"] < 0.05: return "pass"
    return "unsettled"


def selftest():
    def L(ms, ds, w): return (w, [dict(midi=m, dur=d) for m, d in zip(ms, ds)])
    a = L([60, 62, 64, 65], [1, 1, 1, 2], "a b c d"); a2 = L([60, 62, 64, 67], [1, 1, 1, 2], "a b c d")
    a3 = L([61, 63, 65, 66], [2, 2, 2, 4], "a b c d"); a4 = L([60, 62, 64, 65, 65], [1, 1, 1, 1, 1], "a b c d")
    b = L([67, 65], [1, 1], "x y")
    R = returns([a, b, a3, a2, a2, a4])
    want = [(2, True, False, True, 0, False), (3, False, True, True, 1, True), (4, False, True, True, 1, True), (5, False, True, False, None, None)]
    got = [(r["h"], r["exact"], r["adjacent"], r["equal"], r["changed"], r["varied_end"]) for r in R]
    f = int(got != want)
    if f: print("FAIL", got, want)
    f += int(words([dict(syl="Lov-"), dict(syl="-ing,"), dict(syl="You'll")], lambda n: n["syl"]) != "loving youll")
    print(f"selftest: 2 checks, {f} failures"); return f


def load():
    import pab
    songs, skipped = pab.load_corpus(); out = []
    for S in songs:
        if not S["bench"]: continue
        lines, sung, info = pab.build_lines(S, LINE_OPTS)
        Ls = [(words(L["notes"], pab._text), L["notes"]) for L in lines]
        out.append((os.path.basename(S["path"]).replace(".varms.hum", ""), Ls))
    return out, skipped


def main():
    a = sys.argv[1:]
    if "--selftest" in a: sys.exit(selftest())
    songs, skipped = load()
    allR = {s: returns(Ls) for s, Ls in songs}
    if "--dry" in a:
        r = dict(songs=len(songs), skipped=skipped, lines=sum(len(Ls) for _, Ls in songs), returns=sum(len(R) for R in allR.values()),
                 returns_unequal_count=sum(1 for R in allR.values() for x in R if not x["equal"]),
                 qualify_i=sum(1 for R in allR.values() if sum(x["exact"] for x in R) >= 2 and sum(not x["exact"] for x in R) >= 2),
                 qualify_iia=sum(1 for R in allR.values() if _iia_qual(R)),
                 varied_equal_for_iic=sum(1 for R in allR.values() for x in R if x["equal"] and not x["exact"]))
        json.dump(r, open(os.path.join(HERE, "dry.json"), "w"), indent=1); print(json.dumps(r, indent=1)); return
    if "--run" in a:
        import common12 as C12
        for p in (os.path.abspath(__file__), os.path.join(HERE, "PREDICTION.md")):
            if not C12._pushed_clean(p): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed")
        Di = {s: read_i(R) for s, R in allR.items()}; Di = {s: v for s, v in Di.items() if v is not None}
        Ai = {s: read_iia(R) for s, R in allR.items()}; Ai = {s: v for s, v in Ai.items() if v is not None}
        ti = sign_test(list(Di.values())); tia = sign_test(list(Ai.values()))
        V = [x for R in allR.values() for x in R if x["equal"] and not x["exact"]]
        rho, prho = stats.spearmanr([x["changed"] / x["n"] for x in V], [x["n"] for x in V]) if len(V) > 2 else (None, None)
        meanh = {}
        for s, R in allR.items():
            ad = [x["h"] for x in R if x["adjacent"]]; na = [x["h"] for x in R if not x["adjacent"]]
            if s in Ai: meanh[s] = dict(adjacent=float(np.mean(ad)) if ad else None, nonadjacent=float(np.mean(na)) if na else None)
        # beside: (ii-b) the last hearing differs most; where the routes part
        lastmost = []; part = []
        for s, R in allR.items():
            byw = collections.defaultdict(list)
            for x in R:
                if x["equal"]: byw[x["words"]].append(x)
            for w, xs in byw.items():
                if len(xs) >= 2:
                    mx = max(x["changed"] for x in xs)
                    if mx > 0: lastmost.append(xs[-1]["changed"] == mx)
            n = len(R)
            for k, x in enumerate(R):
                if k >= 2 * n / 3 and x["equal"] and not x["exact"]:
                    part.append(min(x["changed_pos"]) <= x["n"] / 2)
        res = dict(rule="Pc_RULE.md at ce607348",
                   i=dict(test=ti, verdict=verdict(ti), D=Di),
                   iia=dict(test=tia, verdict=verdict(tia), A=Ai, mean_h_beside=meanh),
                   iic=dict(n=len(V), rho=None if rho is None else float(rho), p_two_sided=None if prho is None else float(prho),
                            verdict="kill" if rho is not None and rho >= 0 else "not killed"),
                   beside=dict(returns=sum(len(R) for R in allR.values()), exact=sum(x["exact"] for R in allR.values() for x in R),
                               unequal_count=sum(1 for R in allR.values() for x in R if not x["equal"]),
                               iib_last_differs_most=f"{sum(lastmost)} of {len(lastmost)}",
                               routes_part_share_reaching_first_half=f"{sum(part)} of {len(part)}"))
        json.dump(res, open(os.path.join(HERE, "result.json"), "w"), indent=1)
        print(json.dumps({k: ({kk: vv for kk, vv in v.items() if kk not in ("D", "A", "mean_h_beside")} if isinstance(v, dict) else v) for k, v in res.items()}, indent=1))


def _iia_qual(R):
    E = [r for r in R if r["equal"]]; byh = collections.defaultdict(lambda: [0, 0])
    for r in E: byh[r["h"]][0 if r["adjacent"] else 1] += 1
    na = sum(a for a, b in byh.values() if a and b); nn = sum(b for a, b in byh.values() if a and b)
    return na >= 2 and nn >= 2


if __name__ == "__main__":
    main()
