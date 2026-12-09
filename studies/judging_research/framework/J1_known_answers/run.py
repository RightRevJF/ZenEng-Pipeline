"""J1, the known-answers table (PREDICTION.md, f5e2ec74). Reads every measure that exists today on each row's whole record, section by
section, and scores each column against the marks by the rule written first. Notes only. Writes result.json and table.md.
Usage: python3 run.py  (expects /home/claude/lv8 = origin/luthier-v8-stage1 and the rebuilt records under /home/claude/p62, p64, p65)."""
import os, sys, json, math, itertools, statistics
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); FW = os.path.dirname(HERE); JR = os.path.dirname(FW)
sys.path[:0] = [FW, "/home/claude/lv8/lib/luthier", "/home/claude/lv8/lib/carol", "/home/claude/lv8/lib/pop",
                os.path.join(JR, "run13", "experiments"), os.path.join(JR, "run16", "assist", "r16_7_self_cloze")]
import common_fw as R
import old_composite as OC
from measures import beta_pitch, s_spectral, cmp_score, m_horizon, PPM, ic_profile, feature_vec
import design_judge as DJ
import self_cloze as SC
import features13 as F13
LV8 = "/home/claude/lv8"

# ---------- rows (PREDICTION.md) ----------
ROWS = [("S52", "/home/claude/p62/song_record.pkl", 9.0, None), ("S54", "/home/claude/p64/song_record.pkl", 9.0, None),
        ("S55", "/home/claude/p65/song_record.pkl", 9.0, None), ("S70", f"{LV8}/songs/p80/lyric70.run.song.json", 6.6, None),
        ("S76", f"{LV8}/songs/p86/lyric76.run.song.json", 6.4, None), ("V3", f"{LV8}/studies/production/song32/fourteenth_reading.song.json", 5.5, 5),
        ("V4", f"{LV8}/songs/p32/v4/i_took_him_for_the_gardener_v4.song.json", None, 5)]

# ---------- 1-2: the composite, native (the code itself) and ungated terms ----------
C = OC.C
def terms(V, H, bar, tonic):
    q = lambda ns: [(o / 12.0, d / 12.0, p) for o, d, p in ns]; qv, qh = q(V), q(H); bpb = bar / 12.0
    off = qv[-1][0] + 2 * bpb - qh[0][0]; tune = qv + [(o + off, d, p) for o, d, p in qh]
    beta = beta_pitch(tune); death = None
    if beta is None or not (C["beta"]["p05"] <= beta <= C["beta"]["p95"]): death = death or "spectral"
    S_sp = s_spectral(beta, C["beta"]["p25"], C["beta"]["p75"]) if beta is not None else 0.0
    cmp_, _ = cmp_score(qh, bpb, tonic)
    if cmp_ < C["cmp"]["p05"]: death = death or "cmp"
    mh, _, _ = m_horizon(qh, qv)
    if mh < C["mh"]["p05"]: death = death or "memory"
    bits = OC.PPMM.bits(PPM.symbols(tune, tonic))[len(V):]; hp = [p for _, _, p in H]
    ic, _ = ic_profile(bits, hp.index(max(hp)))
    if ic < C["ic"]["p05"]: death = death or "surprisal"
    fv = (feature_vec(qh, tonic, bpb) - OC.MU) / OC.SD; dist = np.sort(np.sqrt(((OC.ZREF - fv) ** 2).sum(1)))[:10].mean()
    real = sum(1 for x in OC.REAL_KNN if x >= dist) / len(OC.REAL_KNN)
    if real < C["realness"]["p05"]: death = death or "realness"
    lift = float(np.median(hp) - np.median([p for _, _, p in V])); u = 2 * bar
    fit_items = [OC.contour(H, u) in ("arch", "ascending", "wave", "descending"), 1.0 if lift >= 4 else (0.5 if lift >= 2 else 0.0), OC.contour(V, u) in ("flat", "wave", "arch"), True]
    fitv = float(np.mean([float(x) for x in fit_items]))
    comp = (0.15 * S_sp + 0.15 * min(1.0, cmp_ / 0.6) + 0.10 * min(1, mh) + 0.15 * fitv + 0.15 * ic + 0.25 * min(1.0, real / C["realness"]["p50"]) + 0.05 * 0.5)
    return dict(composite_ungated=float(comp), composite=0.0 if death else float(comp), death=death, spectral=float(S_sp), CMP=float(cmp_), memory=float(mh),
                surprise=float(ic), realness=float(real), fit=fitv)

TERMS = ["spectral", "CMP", "memory", "surprise", "realness", "fit"]

def composite_cols(S):
    secs = S.sections; out = {}
    v1 = next((s for s, k in secs if k == "verse"), None); h1 = next((s for s, k in secs if k == "chorus"), None)
    if v1 and h1:
        V, H = S.onp(S.sec_notes(v1)), S.onp(S.sec_notes(h1))
        death, rd = OC.score(V, H, S.bar, S.tonic)
        t = terms(V, H, S.bar, S.tonic)
        out["composite_native"] = 0.0 if death else rd["composite"]; out["composite_native_death"] = death[0] if death else None
        out["_native_check"] = (death is None) == (t["death"] is None) and (death is not None or abs(rd["composite"] - t["composite"]) < 1e-3)
        for k in TERMS: out[f"{k}_native"] = t[k]
        out["coverage_native"] = (len(V) + len(H)) / len(S.notes)
    else:
        out["composite_native"] = None
        for k in TERMS: out[f"{k}_native"] = None
        out["coverage_native"] = 0.0
    pairs = [(a, b) for (a, _), (b, _) in zip(secs, secs[1:])]
    ts = []
    for a, b in pairs:
        V, H = S.onp(S.sec_notes(a)), S.onp(S.sec_notes(b))
        if len(V) < 4 or len(H) < 4: continue
        t = terms(V, H, S.bar, S.tonic); t["pair"] = f"{a} > {b}"; ts.append(t)
    out["composite_whole"] = float(np.mean([t["composite"] for t in ts])); out["composite_whole_death_share"] = float(np.mean([t["death"] is not None for t in ts]))
    for k in TERMS: out[f"{k}_whole"] = float(np.mean([t[k] for t in ts]))
    out["_pairs"] = [{k: (round(v, 4) if isinstance(v, float) else v) for k, v in t.items()} for t in ts]
    return out

# ---------- 3: Module 0.4's bands ----------
def band_cols(line_lists, secs_lines):
    rd, _ = DJ.invariants({i: [{"p": p} for p in l] for i, l in enumerate(line_lists)}); out = {}
    for b, (lo, hi) in DJ.BANDS.items():
        x = rd[b]; out[f"band_{b}"] = x; out[f"band_{b}_outside"] = max(0.0, lo - x, x - hi)
    out["bands_inside"] = sum(1 for b, (lo, hi) in DJ.BANDS.items() if lo <= rd[b] <= hi)
    if secs_lines is not None:
        ins = []
        for ll in secs_lines:
            r2, ok = DJ.invariants({i: [{"p": p} for p in l] for i, l in enumerate(ll)}); ins.append(all(ok.values()))
        out["sections_inside_all_four"] = float(np.mean(ins))
    return out

# ---------- 5: engine-gap readings ----------
G18 = json.load(open(os.path.join(JR, "run18", "experiments", "engine_gap18", "result.json")))["per_feature"]
HEAD = ["unison_share", "top_pc_share", "rhythm_rep3", "phrase_range", "phrase_notes", "n_dur"]
def gap_cols(clips, tonic, bar):
    """clips: list of note lists (on, dur, midi) in ticks; each read whole as one clip (BPB = the bar in quarters, BARS = the clip's length)."""
    vals = {k: [] for k in HEAD}
    for ns in clips:
        if len(ns) < 12: continue
        b = [(o / 12.0, d / 12.0, p) for o, d, p in ns]; bpb = bar // 12 if bar % 12 == 0 else bar / 12.0
        nbars = int(math.ceil((max(o + d for o, d, _ in b) - math.floor(b[0][0] / bpb) * bpb) / bpb)) + 1
        oB, oN = F13.BPB, F13.BARS; F13.BPB, F13.BARS = bpb, nbars
        try: f = F13.base(b, tonic)
        finally: F13.BPB, F13.BARS = oB, oN
        if f:
            for k in HEAD: vals[k].append(f[k])
    out = {}
    for k in HEAD:
        m = float(np.nanmedian(vals[k])) if vals[k] else float("nan"); r, e = G18[k]["real_median"], G18[k]["engine_median"]
        out[f"gap_{k}"] = m; out[f"gap_{k}_dist"] = abs(m - r) / abs(r - e)
    out["gap_mean_dist"] = float(np.nanmean([out[f"gap_{k}_dist"] for k in HEAD]))
    return out

# ---------- read every row ----------
def read_row(S):
    lines = S.lines(); ll = [[n["midi"] for n in ns] for _, ns in lines]
    secs_lines = [[[n["midi"] for n in ns] for (s, _), ns in lines if s == sec] for sec, _ in S.sections]
    out = dict(n_sung=len(S.notes), sections=[f"{s} ({k})" for s, k in S.sections], tonic=S.tonic, bar=S.bar, n_parts=len(S.parts or {}))
    out.update(composite_cols(S)); out.update(band_cols(ll, secs_lines))
    out["self_consistency"] = SC.score_lines(ll)
    out["self_consistency_section_mean"] = float(np.mean([v for v in (SC.score_lines(x) for x in secs_lines) if v is not None]))
    out.update(gap_cols([S.onp(S.sec_notes(s)) for s, _ in S.sections], S.tonic, S.bar))
    return out

# ---------- columns and their declared directions ----------
COLS = [("composite_native", +1), ("composite_whole", +1), ("composite_whole_death_share", -1)] + \
       [(f"{k}_native", +1) for k in TERMS] + [(f"{k}_whole", +1) for k in TERMS] + \
       [(f"band_{b}_outside", -1) for b in DJ.BANDS] + [("bands_inside", +1), ("sections_inside_all_four", +1)] + \
       [("self_consistency", +1), ("self_consistency_section_mean", +1)] + [(f"gap_{k}_dist", -1) for k in HEAD] + [("gap_mean_dist", -1)]
LINE_COLS = [(f"band_{b}_outside", -1) for b in DJ.BANDS] + [("bands_inside", +1), ("self_consistency", +1)] + [(f"gap_{k}_dist", -1) for k in HEAD] + [("gap_mean_dist", -1)]

def main():
    res = dict(rule="PREDICTION.md (f5e2ec74)", rows={}, missing=[])
    for nm, path, mark, tonic in ROWS:
        if not os.path.exists(path): res["missing"].append(dict(row=nm, path=path, why="record not built (the rerun did not reproduce or was not finished)")); continue
        S = R.read(path, name=nm, tonic=tonic); rd = read_row(S); rd["mark"] = mark; rd["record"] = path.replace("/home/claude/lv8/", "luthier-v8-stage1:"); res["rows"][nm] = rd
    rated = {k: v for k, v in res["rows"].items() if v["mark"] is not None}
    pairs = [(a, b) for a, b in itertools.permutations(rated, 2) if rated[a]["mark"] - rated[b]["mark"] >= 0.5]
    res["counted_pairs"] = [f"{a}>{b}" for a, b in pairs]; res["chance_all_right"] = None
    verdicts = {}
    for c, sgn in COLS:
        right = 0; n = 0; detail = []
        for a, b in pairs:
            xa, xb = rated[a].get(c), rated[b].get(c)
            if xa is None or xb is None or (isinstance(xa, float) and math.isnan(xa)) or (isinstance(xb, float) and math.isnan(xb)): detail.append(f"{a}>{b}: n/a"); continue
            ok = sgn * (xa - xb) > 0; right += ok; n += 1; detail.append(f"{a}>{b}: {'right' if ok else 'WRONG'}")
        share = right / n if n else None
        v = "n/a" if not n else ("orders as the marks do" if right == n and n == len(pairs) else ("mostly" if share >= 0.8 else "does not"))
        if n and n < len(pairs) and v == "orders as the marks do": v = "mostly"
        verdicts[c] = dict(direction=sgn, right=right, counted=n, of=len(pairs), verdict=v, detail=detail)
    res["verdicts"] = verdicts
    # ---------- the construction pair: song 32's 15 exact lines against the same lines in V3 (and V4) ----------
    G = json.load(open(f"{LV8}/songs/p32/song32_notes.json")); exact = [L for L in G["lines"] if L["kind"] == "exact"]
    def same_lines(path):
        r = json.load(open(path)); by = {}
        for n in r["melody"]["notes"]: by.setdefault((n["sec"], n["line"] + 1), []).append(n)
        return by
    cons = {}
    for nm, path in (("V3", ROWS[5][1]), ("V4", ROWS[6][1])):
        by = same_lines(path); keys = [(L["section"], L["line"]) for L in exact if (L["section"], L["line"]) in by]
        o_lines = [[n["midi"] for n in L["notes"]] for L in exact if (L["section"], L["line"]) in by]
        o_clip = [(n["on"] * 6, n["dur"] * 6, n["midi"]) for L in exact if (L["section"], L["line"]) in by for n in L["notes"] if n["on"] is not None and n["dur"]]   # eighths to ticks (notes with no recorded time left out of the clip)
        x_lines = [[n["midi"] for n in by[k]] for k in keys]; x_clip = [(n["on"], n["dur"], n["midi"]) for k in keys for n in by[k]]
        o = band_cols(o_lines, None); o["self_consistency"] = SC.score_lines(o_lines); o.update(gap_cols([o_clip], 5, 36))
        x = band_cols(x_lines, None); x["self_consistency"] = SC.score_lines(x_lines); x.update(gap_cols([x_clip], 5, 36))
        cons[nm] = dict(lines=len(keys), original={c: o.get(c) for c, _ in LINE_COLS}, other={c: x.get(c) for c, _ in LINE_COLS},
                        original_better={c: (bool(s * (o[c] - x[c]) > 0) if o.get(c) is not None and x.get(c) is not None and not (isinstance(o[c], float) and math.isnan(o[c])) else None) for c, s in LINE_COLS})
    res["construction"] = cons
    for c, _ in LINE_COLS: verdicts[c]["construction_original_over_V3"] = cons["V3"]["original_better"].get(c)
    json.dump(res, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float)
    # ---------- table.md ----------
    names = list(res["rows"]); L = ["| column | dir | " + " | ".join(f"{n} ({res['rows'][n]['mark']})" for n in names) + " | pairs right | verdict | orig>V3 lines |", "|" + "---|" * (len(names) + 5)]
    for c, s in COLS:
        cells = []
        for n in names:
            x = res["rows"][n].get(c); cells.append("n/a" if x is None or (isinstance(x, float) and math.isnan(x)) else (f"{x:.3f}" if isinstance(x, float) else str(x)))
        v = verdicts[c]; L.append(f"| {c} | {'+' if s > 0 else '−'} | " + " | ".join(cells) + f" | {v['right']}/{v['counted']} | {v['verdict']} | {v.get('construction_original_over_V3', '')} |")
    open(os.path.join(HERE, "table.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L)); print("missing:", res["missing"]); print("native check:", {n: r.get("_native_check") for n, r in res["rows"].items()})

if __name__ == "__main__":
    main()
