"""J3 (PREDICTION.md, 41cfbb69): the counted tests and the estimate on Lakh (voice and accompaniment apart), then the reading on our songs.
Notes side first (Skeptic's correlations, realised N, power); the outcome is joined only with --join, through join_y(), which refuses
unless PREDICTION.md, this file, measures_j3.py and build_lakh_j3.py are committed, unmodified and pushed."""
import os, sys, json, itertools, pickle
import numpy as np
from scipy.stats import spearmanr
HERE = os.path.dirname(os.path.abspath(__file__)); FW = os.path.dirname(HERE); JR = os.path.dirname(FW)
sys.path[:0] = [HERE, FW, os.path.join(JR, "run15", "experiments"), os.path.join(JR, "run12", "experiments")]
import measures_j3 as M, common_fw as R
import common15 as C15, common12 as C12
LV8 = "/home/claude/lv8"
TESTS = [("OFF_VOICE", +0.03, True), ("TEXTURE_CHANGE", +0.03, True), ("ACC_REGISTER_CHANGE", +0.03, True), ("VOICE_REGISTER_CHANGE", +0.03, True), ("MOVE", 0.0, False)]
K = 4; ALPHA = 0.05 / K

def join_y(rows):
    for p in ["PREDICTION.md", "run.py", "measures_j3.py", "build_lakh_j3.py"]:
        if not C12._pushed_clean(os.path.join(HERE, p)): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed: outcome NOT joined")
    T = {s["key"]: s for s in json.load(open(os.path.join(JR, "data", "lakh_songs_discogs_run07.json")))["songs"]}
    for r in rows:
        o = T.get(r["key"]); r["y"] = np.nan if (o is None or o.get("y_foreign") is None) else float(o["y_foreign"])

def verdict(t, pred, counted):
    m = t["main"]; sg = np.sign(pred); cl = t["cond_logit"]; lo, hi = t["range"]
    if pred == 0: return "estimate"
    cl_ok = not (cl.get("converged") and np.sign(cl.get("beta", 0)) != sg)
    passed = counted and m["p"] < ALPHA and np.sign(m["beta"]) == sg and all(np.sign(h["beta"]) == sg for h in t["halves"]) and cl_ok
    return "passed (a lead on seen songs)" if passed else ("killed" if counted and not (lo <= pred <= hi) else ("unsettled" if counted else "estimate"))

def our_parts(path, rec):
    """voice = the sung lead; accompaniment = every part but drums, plus harmony voices; times in beats (12 ticks a quarter)."""
    S = R.read(rec, name=path, tonic=0)
    voice = [(n["on"] / 12.0, n["dur"] / 12.0, n["midi"]) for n in S.notes]; acc = []
    for name, evs in (rec.get("parts") or {}).items():
        if "drum" in name.lower(): continue
        t = []
        for e in evs:
            ps = e.get("p"); ps = ps if isinstance(ps, list) else [ps]
            t += [(e["on"] / 12.0, e["dur"] / 12.0, int(p)) for p in ps if p is not None]
        if t: acc.append(t)
    h = [(n["on"] / 12.0, n["dur"] / 12.0, n["midi"]) for n in rec.get("harm_hi", []) + rec.get("harm_lo", [])]
    if h: acc.append(h)
    bpb = S.bar // 12 if S.bar % 12 == 0 else S.bar / 12.0
    return voice, acc, bpb

def main():
    J = json.load(open("/home/claude/dl/j3/lakh_j3.json")); rows = []
    for r in C12.lakh_rows():
        s = J["songs"].get(r["key"])
        if s is None: continue
        if not all(r.get(c) is not None and np.isfinite(r[c]) for c in C12.LAKH_BASE + C12.LAKH_SKEPTIC + ["ch_rep"]): continue
        row = dict(src="L", key=r["key"], artist=r["artist"], r=r, _c12=None, ch_rep=r["ch_rep"], ln_notes=r.get("LNEV"), by_name=s["by_name"], files=s["files"])
        row["half15"] = C15.md5i(r["artist"] + "J3") % 2
        for n, _, _ in TESTS: row[n] = np.nan if s.get(n) is None else float(s[n])
        rows.append(row)
    res = dict(rule="PREDICTION.md (41cfbb69)", n_rows=len(rows), how=J["how"], files=J["files"], K=K, alpha=ALPHA, notes_side={}, tests={})
    res["songs_with_a_named_voice_file"] = int(sum(1 for r in rows if r["by_name"] > 0))
    for n, pred, counted in TESTS:
        x = np.array([r[n] for r in rows], float); ok = np.isfinite(x); sk = {}
        for c in ("ln_bars", "LNEV", "NPB", "ACT", "ch_rep"):
            v = np.array([(r["ch_rep"] if c == "ch_rep" else r["r"][c]) for r in rows], float); m = ok & np.isfinite(v); sk[c] = float(spearmanr(x[m], v[m])[0])
        nw = C15.n_within(rows, x); pw, se = C15.power(pred if pred else 0.03, nw, ALPHA)
        res["notes_side"][n] = dict(n=int(ok.sum()), n_within=nw, median=float(np.nanmedian(x)), p10=float(np.nanpercentile(x, 10)), p90=float(np.nanpercentile(x, 90)),
                                    skeptic_spearman=sk, flagged=[c for c, v in sk.items() if abs(v) >= 0.7], power=pw, counted=bool(counted and pw >= 0.2))
    json.dump(res, open(os.path.join(HERE, "notes_side.json"), "w"), indent=1)
    for n, v in res["notes_side"].items(): print(n, v["n_within"], round(v["median"], 3), round(v["p10"], 3), round(v["p90"], 3), {k: round(x, 2) for k, x in v["skeptic_spearman"].items()}, v["flagged"], round(v["power"], 2), v["counted"])
    print("how:", res["how"], "rows:", len(rows), "songs with a named voice:", res["songs_with_a_named_voice_file"])
    if "--join" not in sys.argv: return
    join_y(rows)
    for n, pred, _ in TESTS:
        x = np.array([r[n] for r in rows], float); c = res["notes_side"][n]["counted"]
        t = C15.full_test(rows, x, pred if pred else 0.03, ALPHA, c); t["verdict_common15"] = t["verdict"]; t["verdict"] = verdict(t, pred, c); t["prediction"] = pred
        res["tests"][n] = t
        print(n, "pred", pred, "beta %.4f se %.4f p %.4g n %d" % (t["main"]["beta"], t["main"]["se"], t["main"]["p"], t["main"]["n"]), "halves", [round(h["beta"], 4) for h in t["halves"]], "cl", t["cond_logit"], "->", t["verdict"])
    rowsJ1 = [("S52", "/home/claude/p62/song_record.pkl", 9.0), ("S54", "/home/claude/p64/song_record.pkl", 9.0), ("S55", "/home/claude/p65/song_record.pkl", 9.0),
              ("S70", f"{LV8}/songs/p80/lyric70.run.song.json", 6.6), ("S76", f"{LV8}/songs/p86/lyric76.run.song.json", 6.4),
              ("V3", f"{LV8}/studies/production/song32/fourteenth_reading.song.json", 5.5), ("V4", f"{LV8}/songs/p32/v4/i_took_him_for_the_gardener_v4.song.json", None),
              ("G32", f"{LV8}/studies/framework/gardener_original.song.json", None)]
    J1 = {}
    for nm, path, mark in rowsJ1:
        rec = pickle.load(open(path, "rb")) if path.endswith(".pkl") else json.load(open(path))
        voice, acc, bpb = our_parts(path, rec); m = M.all_measures(voice, acc, bpb) or {}; m["mark"] = mark
        for n, _, _ in TESTS:
            x = np.array([r[n] for r in rows], float); x = x[np.isfinite(x)]
            m[n + "_lakh_pct"] = float((x < m[n]).mean() * 100) if m.get(n) is not None and m[n] == m[n] else None
        J1[nm] = m
    rated = {k: v for k, v in J1.items() if v.get("mark") is not None}
    pairs = [(a, b) for a, b in itertools.permutations(rated, 2) if rated[a]["mark"] - rated[b]["mark"] >= 0.5]
    ver = {}
    for n, pred, _ in TESTS:
        if not pred: continue
        right = sum(1 for a, b in pairs if np.sign(pred) * (rated[a][n] - rated[b][n]) > 0)
        ver[n] = dict(right=right, of=len(pairs), verdict="orders as the marks do" if right == len(pairs) else ("mostly" if right >= 0.8 * len(pairs) else "does not"))
    res["J1_rows"] = J1; res["J1_verdicts"] = ver
    json.dump(res, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float)
    for k, v in J1.items(): print(k, {n: (round(v[n], 3) if isinstance(v.get(n), float) else v.get(n)) for n in ["mark"] + [t[0] for t in TESTS]}, {n: round(v[n + "_lakh_pct"]) for n, _, _ in TESTS if v.get(n + "_lakh_pct") is not None})
    print(json.dumps(ver))

if __name__ == "__main__":
    main()
