"""J2 (PREDICTION.md, b4ffdf8e): the four counted tests and the estimates on Lakh whole songs, then the reading on J1's rows.
Notes side first (Skeptic's correlations, realised N and power); the outcome is joined only through join_y(), which refuses unless this
file, measures_j2.py, build_lakh_j2.py and PREDICTION.md are committed, unmodified and pushed."""
import os, sys, json, math, itertools, collections
import numpy as np
from scipy.stats import spearmanr, norm
HERE = os.path.dirname(os.path.abspath(__file__)); FW = os.path.dirname(HERE); JR = os.path.dirname(FW)
sys.path[:0] = [HERE, FW, os.path.join(JR, "run15", "experiments"), os.path.join(JR, "run12", "experiments")]
import measures_j2 as M, common_fw as R
import common15 as C15, common12 as C12
LV8 = "/home/claude/lv8"
TESTS = [("CONTRAST_REG", +0.03, True), ("CONTRAST_DEN", +0.03, True), ("RETURN", +0.03, True), ("SAME_BAR", -0.03, True),
         ("SPECTRAL_native", +0.03, False), ("SPECTRAL_whole", +0.03, False), ("MEMORY_native", +0.03, False), ("MEMORY_whole", +0.03, False)]
K = sum(1 for t in TESTS if t[2]); ALPHA = 0.05 / K

def join_y(rows):
    for p in ["PREDICTION.md", "run.py", "measures_j2.py", "build_lakh_j2.py"]:
        if not C12._pushed_clean(os.path.join(HERE, p)): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed: outcome NOT joined")
    T = {s["key"]: s for s in json.load(open(os.path.join(JR, "data", "lakh_songs_discogs_run07.json")))["songs"]}
    for r in rows:
        o = T.get(r["key"]); r["y"] = np.nan if (o is None or o.get("y_foreign") is None) else float(o["y_foreign"])

def main():
    J = json.load(open("/home/claude/dl/j2/lakh_j2.json"))["songs"]; rows = []
    for r in C12.lakh_rows():
        s = J.get(r["key"])
        if s is None: continue
        if not all(r.get(c) is not None and np.isfinite(r[c]) for c in C12.LAKH_BASE + C12.LAKH_SKEPTIC + ["ch_rep"]): continue
        row = dict(src="L", key=r["key"], artist=r["artist"], r=r, _c12=None, ch_rep=r["ch_rep"], ln_notes=r.get("LNEV"), REP=r.get("REP_L"))
        row["half15"] = C15.md5i(r["artist"] + "J2") % 2
        for n, _, _ in TESTS: row[n] = np.nan if s.get(n) is None else float(s[n])
        rows.append(row)
    res = dict(rule="PREDICTION.md (b4ffdf8e)", n_rows=len(rows), K=K, alpha=ALPHA, notes_side={}, tests={})
    for n, pred, counted in TESTS:
        x = np.array([r[n] for r in rows], float); ok = np.isfinite(x)
        sk = {}
        for c, get in (("ln_bars", lambda r: r["r"]["ln_bars"]), ("LNEV", lambda r: r["r"]["LNEV"]), ("REP_L", lambda r: r["r"].get("REP_L", np.nan)), ("ch_rep", lambda r: r["ch_rep"])):
            v = np.array([get(r) for r in rows], float); m = ok & np.isfinite(v); sk[c] = float(spearmanr(x[m], v[m])[0])
        nw = C15.n_within(rows, x); pw, se = C15.power(pred, nw, ALPHA)
        res["notes_side"][n] = dict(n=int(ok.sum()), n_within=nw, median=float(np.nanmedian(x)), p10=float(np.nanpercentile(x, 10)), p90=float(np.nanpercentile(x, 90)),
                                    skeptic_spearman=sk, flagged=[c for c, v in sk.items() if abs(v) >= 0.7], power=pw, se_assumed=se,
                                    counted=bool(counted and pw >= 0.2))
    json.dump(res, open(os.path.join(HERE, "notes_side.json"), "w"), indent=1)
    print(json.dumps(res["notes_side"], indent=1)[:3000])
    if "--join" not in sys.argv: return
    join_y(rows)
    for n, pred, counted in TESTS:
        x = np.array([r[n] for r in rows], float); c = res["notes_side"][n]["counted"]
        t = C15.full_test(rows, x, pred, ALPHA, c)
        # the verdict by the rule file as written (DECLARATION.md): the logit blocks a pass only when it converges with the wrong sign
        m = t["main"]; sg = np.sign(pred); cl = t["cond_logit"]; lo, hi = t["range"]
        cl_ok = not (cl.get("converged") and np.sign(cl.get("beta", 0)) != sg)
        passed = c and m["p"] < ALPHA and np.sign(m["beta"]) == sg and all(np.sign(h["beta"]) == sg for h in t["halves"]) and cl_ok
        t["verdict_common15"] = t["verdict"]
        t["verdict"] = "passed (a lead on seen songs)" if passed else ("killed" if c and not (lo <= pred <= hi) else ("unsettled" if c else "estimate"))
        res["tests"][n] = t
        print(n, "pred", pred, "beta %.4f se %.4f p %.4g n %d" % (t["main"]["beta"], t["main"]["se"], t["main"]["p"], t["main"]["n"]), "halves", [round(h["beta"], 4) for h in t["halves"]], "cl", t["cond_logit"], "->", t["verdict"])
    # ---------- J1's rows (a reading; test 3) ----------
    rowsJ1 = [("S52", "/home/claude/p62/song_record.pkl", 9.0, None), ("S54", "/home/claude/p64/song_record.pkl", 9.0, None), ("S55", "/home/claude/p65/song_record.pkl", 9.0, None),
              ("S70", f"{LV8}/songs/p80/lyric70.run.song.json", 6.6, None), ("S76", f"{LV8}/songs/p86/lyric76.run.song.json", 6.4, None),
              ("V3", f"{LV8}/studies/production/song32/fourteenth_reading.song.json", 5.5, 5), ("V4", f"{LV8}/songs/p32/v4/i_took_him_for_the_gardener_v4.song.json", None, 5),
              ("G32", f"{LV8}/studies/framework/gardener_original.song.json", None, 5)]
    J1 = {}
    for nm, path, mark, tonic in rowsJ1:
        if not os.path.exists(path): continue
        try: S = R.read(path, name=nm, tonic=tonic)
        except Exception as e: J1[nm] = dict(error=str(e)[:200]); continue
        bpb = S.bar // 12 if S.bar % 12 == 0 else S.bar / 12.0
        ns = [(n["on"] / 12.0, n["dur"] / 12.0, n["midi"]) for n in S.notes]
        m = M.all_measures(ns, bpb); m["mark"] = mark
        for n, _, _ in TESTS:
            x = np.array([r[n] for r in rows], float); x = x[np.isfinite(x)]
            m[n + "_lakh_pct"] = float((x < m[n]).mean() * 100) if m[n] == m[n] else None
        J1[nm] = m
    rated = {k: v for k, v in J1.items() if v.get("mark") is not None}
    pairs = [(a, b) for a, b in itertools.permutations(rated, 2) if rated[a]["mark"] - rated[b]["mark"] >= 0.5]
    ver = {}
    for n, pred, _ in TESTS:
        sg = np.sign(pred); right = sum(1 for a, b in pairs if sg * (rated[a][n] - rated[b][n]) > 0)
        ver[n] = dict(right=right, of=len(pairs), verdict="orders as the marks do" if right == len(pairs) else ("mostly" if right >= 0.8 * len(pairs) else "does not"))
    res["J1_rows"] = J1; res["J1_verdicts"] = ver
    json.dump(res, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float)
    print(json.dumps({k: {n: (round(v[n], 3) if isinstance(v.get(n), float) else v.get(n)) for n in ["mark"] + [t[0] for t in TESTS]} for k, v in J1.items()}, indent=0))
    print(json.dumps(ver, indent=0))

if __name__ == "__main__":
    main()
