"""pd.py: FRAMEWORK's margin law as a bench count, Pd (reports/research_vectors/rules/Pd_RULE.md on research-vectors at c3aa43cf),
as Pd/PREDICTION.md maps it clause by clause. CoCoPops, the bench's 77 records, through pab.py's loader and lines (read-only).

    python3 pd.py --selftest     the tune matcher and the exact stratified test on made-up tables
    python3 pd.py --dry          counts only: songs, k, classes, kept chorus lines, strata; no line's tune is compared with another's
    python3 pd.py --run          the reading; refuses unless pd.py and PREDICTION.md are committed, unmodified and pushed"""
import os, sys, json, collections, itertools
import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__)); FWP = os.path.dirname(HERE); JR = os.path.dirname(os.path.dirname(FWP))
sys.path[:0] = [FWP, os.path.join(JR, "run12", "experiments")]
LINE_OPTS = dict(sung="lead_or_syl", graces="keep", line_def="lyric", boundary="instance", sublabels="section", pickup="merge")
TOL = 1e-6
MIN_NOTES = 3; MIN_LINES = 3


def is_chorus(name):
    return name.startswith("chorus") or name.startswith("refrain")


def same_tune(a, b, mode="ratio"):
    """ratio (of record): equal counts, every interval and every duration ratio equal. abs (beside, 'under transposition only'):
    equal counts, every interval and every duration equal."""
    if len(a) != len(b): return False
    if any((y["midi"] - x["midi"]) != (w["midi"] - v["midi"]) for x, y, v, w in zip(a, a[1:], b, b[1:])): return False
    if mode == "ratio":
        return all(abs(y["dur"] / x["dur"] - w["dur"] / v["dur"]) <= TOL for x, y, v, w in zip(a, a[1:], b, b[1:]))
    return all(abs(x["dur"] - v["dur"]) <= TOL for x, v in zip(a, b))


def inner_rep(lines, mode="ratio"):
    return any(same_tune(a, b, mode) for a, b in itertools.combinations(lines, 2))


def song_facts(S):
    import pab
    lines, sung, info = pab.build_lines(S, LINE_OPTS)
    names = info["names"]
    sung_secs = sorted({n["_sec"] for n in sung})
    ch = [s for s in sung_secs if is_chorus(names[s])]
    k = len(ch)
    bars = len(S["bars"])
    if not ch: return dict(k=0, kept=None, lines=None, bars=bars)
    first = ch[0]
    kept = [L["notes"] for L in lines if L["sec"] == first and len(L["notes"]) >= MIN_NOTES]
    adj = sum(1 for a, b in zip(ch, ch[1:]) if b == a + 1)
    return dict(k=k, kept=len(kept), lines=kept, bars=bars, adjacent_chorus_instances=adj)


def klass(k):
    return "TWICE" if k == 2 else "OFTEN" if k >= 4 else "K3" if k == 3 else "K1" if k == 1 else "NONE"


def tables(rows):
    """rows: (stratum, class, yes). Returns {stratum: [[a, b], [c, d]]} for strata holding both classes; a = OFTEN yes, b = OFTEN no,
    c = TWICE yes, d = TWICE no."""
    T = collections.defaultdict(lambda: [[0, 0], [0, 0]])
    for s, c, y in rows:
        if c not in ("OFTEN", "TWICE"): continue
        T[s][0 if c == "OFTEN" else 1][0 if y else 1] += 1
    return {s: t for s, t in T.items() if sum(t[0]) and sum(t[1])}


def mh_or(T):
    num = sum(t[0][0] * t[1][1] / (sum(t[0]) + sum(t[1])) for t in T.values())
    den = sum(t[0][1] * t[1][0] / (sum(t[0]) + sum(t[1])) for t in T.values())
    if den == 0: return float("inf") if num > 0 else float("nan")
    return num / den


def exact_lower(T):
    """exact conditional test of a common odds ratio of 1 against below 1: P(sum of a <= observed), margins fixed in every stratum"""
    dist = {0: 1.0}; obs = 0
    for t in T.values():
        r1 = sum(t[0]); r2 = sum(t[1]); c1 = t[0][0] + t[1][0]; N = r1 + r2; obs += t[0][0]
        lo = max(0, c1 - r2); hi = min(r1, c1)
        pm = {a: float(stats.hypergeom.pmf(a, N, c1, r1)) for a in range(lo, hi + 1)}
        nd = collections.defaultdict(float)
        for x, px in dist.items():
            for a, pa in pm.items(): nd[x + a] += px * pa
        dist = nd
    return float(sum(p for x, p in dist.items() if x <= obs + 1e-9)), obs


def cmh_asymptotic(T):
    """the Cochran-Mantel-Haenszel statistic without continuity correction, one-sided lower, beside only"""
    A = E = V = 0.0
    for t in T.values():
        r1 = sum(t[0]); r2 = sum(t[1]); c1 = t[0][0] + t[1][0]; c2 = t[0][1] + t[1][1]; N = r1 + r2
        A += t[0][0]; E += r1 * c1 / N
        if N > 1: V += r1 * r2 * c1 * c2 / (N * N * (N - 1))
    if V == 0: return None
    z = (A - E) / np.sqrt(V); return dict(z=float(z), p_lower=float(stats.norm.cdf(z)))


def verdict(T, n_often, n_twice):
    OR = mh_or(T); p, obs = exact_lower(T) if T else (1.0, 0)
    under = n_often < 10 or n_twice < 10
    if not np.isnan(OR) and OR >= 1: v = "kill"
    elif under: v = "under power (no pass)"
    elif OR < 1 and p < 0.05: v = "pass"
    else: v = "unsettled"
    return dict(common_OR_MH=OR, p_exact_lower=p, often_yes_observed=obs, OFTEN=n_often, TWICE=n_twice, verdict=v)


def selftest():
    f = 0
    def N(ms, ds): return [dict(midi=m, dur=d) for m, d in zip(ms, ds)]
    a = N([60, 62, 64], [1, 1, 2]); b = N([65, 67, 69], [2, 2, 4]); c = N([60, 62, 65], [1, 1, 2]); d = N([65, 67, 69], [1, 1, 2])
    f += int(not same_tune(a, b)); f += int(same_tune(a, c)); f += int(same_tune(a, b, "abs")); f += int(not same_tune(a, d, "abs"))
    f += int(not inner_rep([a, c, b])); f += int(inner_rep([a, c]))
    # exact test: one stratum, all OFTEN no, all TWICE yes -> p = 1 / C(N, c1)
    T = {4: [[0, 3], [3, 0]]}; p, _ = exact_lower(T)
    f += int(abs(p - 1 / 20) > 1e-12)
    f += int(abs(p - stats.fisher_exact([[0, 3], [3, 0]], alternative="less")[1]) > 1e-12)
    T2 = {3: [[1, 4], [3, 2]], 4: [[0, 2], [2, 1]]}
    p2, _ = exact_lower(T2)
    # brute force over both strata
    def pm(t):
        r1 = sum(t[0]); r2 = sum(t[1]); c1 = t[0][0] + t[1][0]
        return {x: stats.hypergeom.pmf(x, r1 + r2, c1, r1) for x in range(max(0, c1 - r2), min(r1, c1) + 1)}
    P1, P2 = pm(T2[3]), pm(T2[4]); bf = sum(P1[x] * P2[y] for x in P1 for y in P2 if x + y <= 1)
    f += int(abs(p2 - bf) > 1e-12)
    f += int(abs(mh_or({1: [[2, 3], [1, 4]]}) - (2 * 4) / (3 * 1)) > 1e-12)
    print(f"selftest: 10 checks, {f} failures"); return f


def load():
    import pab
    songs, skipped = pab.load_corpus(); out = {}
    for S in songs:
        if not S["bench"]: continue
        out[os.path.basename(S["path"]).replace(".varms.hum", "")] = song_facts(S)
    return out, skipped


def main():
    a = sys.argv[1:]
    if "--selftest" in a: sys.exit(selftest())
    F, skipped = load()
    usable = {s: x for s, x in F.items() if x["k"] >= 1 and x["kept"] is not None and x["kept"] >= MIN_LINES}
    if "--dry" in a:
        ks = collections.Counter(klass(x["k"]) for x in F.values())
        uc = collections.Counter(klass(x["k"]) for x in usable.values())
        strata = collections.defaultdict(collections.Counter)
        for x in usable.values(): strata[x["kept"]][klass(x["k"])] += 1
        both = {s: c for s, c in strata.items() if c["OFTEN"] and c["TWICE"]}
        r = dict(songs=len(F), skipped=skipped, k=dict(sorted(collections.Counter(x["k"] for x in F.values()).items())),
                 classes_all=dict(ks), classes_usable=dict(uc),
                 dropped_under_3_kept_lines={c: sum(1 for x in F.values() if klass(x["k"]) == c and x["kept"] is not None and x["kept"] < MIN_LINES) for c in ks},
                 strata={str(s): dict(c) for s, c in sorted(strata.items())},
                 usable_strata=sorted(both), OFTEN_in_usable=sum(c["OFTEN"] for c in both.values()), TWICE_in_usable=sum(c["TWICE"] for c in both.values()),
                 songs_with_adjacent_chorus_instances=sum(1 for x in F.values() if x.get("adjacent_chorus_instances")))
        json.dump(r, open(os.path.join(HERE, "dry.json"), "w"), indent=1); print(json.dumps(r, indent=1)); return
    if "--run" in a:
        import common12 as C12
        for p in (os.path.abspath(__file__), os.path.join(HERE, "PREDICTION.md")):
            if not C12._pushed_clean(p): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed")
        rows = {s: dict(k=x["k"], cls=klass(x["k"]), kept=x["kept"], rep=inner_rep(x["lines"]), rep_abs=inner_rep(x["lines"], "abs"), bars=x["bars"])
                for s, x in usable.items()}
        T = tables([(r["kept"], r["cls"], r["rep"]) for r in rows.values()])
        n_o = sum(sum(t[0]) for t in T.values()); n_t = sum(sum(t[1]) for t in T.values())
        rec = verdict(T, n_o, n_t)
        rec["strata"] = {str(s): t for s, t in sorted(T.items())}; rec["cmh_asymptotic_beside"] = cmh_asymptotic(T)
        def shares(key):
            out = {}
            for c in ("TWICE", "K3", "OFTEN", "K1"):
                xs = [r[key] for r in rows.values() if r["cls"] == c]
                out[c] = f"{sum(xs)} of {len(xs)}"
            return out
        un = [[sum(1 for r in rows.values() if r["cls"] == c and r["rep"]), sum(1 for r in rows.values() if r["cls"] == c and not r["rep"])] for c in ("OFTEN", "TWICE")]
        T4 = {s: t for s, t in T.items() if s == 4}
        Tabs = tables([(r["kept"], r["cls"], r["rep_abs"]) for r in rows.values()])
        med = {c: dict(lines=float(np.median([r["kept"] for r in rows.values() if r["cls"] == c])) if any(r["cls"] == c for r in rows.values()) else None,
                       bars=float(np.median([r["bars"] for r in rows.values() if r["cls"] == c])) if any(r["cls"] == c for r in rows.values()) else None)
               for c in ("TWICE", "K3", "OFTEN")}
        beside = dict(unstratified_shares=shares("rep"), fisher_one_sided_less=dict(table=un, p=float(stats.fisher_exact(un, alternative="less")[1]),
                                                                                    odds_ratio=float(stats.fisher_exact(un)[0])),
                      four_line_choruses=dict(table=T4.get(4), exact=verdict(T4, sum(sum(t[0]) for t in T4.values()), sum(sum(t[1]) for t in T4.values())) if T4 else None),
                      share_at_k3=shares("rep")["K3"],
                      transposition_only_same_durations=dict(shares=shares("rep_abs"), stratified=verdict(Tabs, sum(sum(t[0]) for t in Tabs.values()), sum(sum(t[1]) for t in Tabs.values()))),
                      medians=med)
        res = dict(rule="Pd_RULE.md at c3aa43cf", of_record=rec, beside=beside, songs=rows)
        json.dump(res, open(os.path.join(HERE, "result.json"), "w"), indent=1)
        print(json.dumps(dict(of_record=rec, beside=beside), indent=1, default=str))


if __name__ == "__main__":
    main()
