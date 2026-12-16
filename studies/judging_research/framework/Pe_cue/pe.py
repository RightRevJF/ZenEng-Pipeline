"""pe.py: research vectors' Pe, the cue route (reports/research_vectors/rules/Pe_CUE_RULE.md at research-vectors fcea7496,
unchanged at 41de2c42), as Pe_cue/PREDICTION.md maps it, clause by clause, on the Open Hymnal Project's tunes.

    python3 pe.py --selftest   made-up ABC hymns only
    python3 pe.py --dry        refrain hymns found, H, shared-tune counts and power at the realised N; no leap and no stress is read
    python3 pe.py --run        the reading; refuses unless this file and PREDICTION.md are committed, unmodified and pushed

Inputs outside the repository, read-only: /home/claude/corp/openhymnal (github.com/mzealey/openhymnal at d35811b2; public domain by
each score's own header, as range_law recorded). Code read at its commit: tables/metre_atlas/hymn_parse.py and hymn_atlas.py (main
9e83dfe4, the format and stress rule Pe names); research vectors' m1_spacing_optimum.py (41de2c42) for the power statement only.
Nothing from the hymnal is written here beyond file names, counts and shares."""
import os, sys, re, json, subprocess, importlib.util, collections
import numpy as np
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__)); FW = os.path.dirname(HERE); JR = os.path.dirname(FW); REPO = os.path.dirname(os.path.dirname(JR))
sys.path[:0] = [os.path.join(JR, "run12", "experiments"), os.path.join(JR, "run10", "experiments"), os.path.join(FW, "FW_predictions")]
ROOTS = dict(MAIN=("/home/claude/lvp", "9e83dfe4"), RV=("/home/claude/rvpe", "41de2c42"), OH=("/home/claude/corp/openhymnal", "d35811b2"))
for k, (d, c) in ROOTS.items():
    h = subprocess.run(["git", "-C", d, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    if not h.startswith(c): raise SystemExit(f"REFUSED: {d} is at {h[:8]}, not {c}")


def _mod(name, path):
    s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); sys.modules[name] = m; s.loader.exec_module(m); return m


HP = _mod("hymn_parse", "/home/claude/lvp/tables/metre_atlas/hymn_parse.py")
sys.path.insert(0, "/home/claude/lvp/tables/metre_atlas")
HA = _mod("hymn_atlas", "/home/claude/lvp/tables/metre_atlas/hymn_atlas.py")
RL = _mod("range_law", os.path.join(FW, "range_law", "range_law.py"))
LEAP = 5; MIN_NOTES = 4; ALPHA = 0.05; MIN_HYMNS = 20; FULL_POWER = 40


def parse_lines(path):
    """hymn_parse.parse's own loop, keeping each soprano line apart: per soprano line, its notes (parse_voice with the soprano's
    running state, so onsets and ties run on) and its w: lines in order. Returns list of dict(notes, w=[...])."""
    txt = open(path, errors="ignore").read()
    head = lambda f: (re.search(rf"\n{f}:\s*([^\n%]*)", "\n" + txt) or [None, ""])[1].strip()
    unitf = head("L") or "1/8"; a, b = unitf.split("/"); unit = 48 * int(a) / int(b); ks = HP.keysig(head("K"))
    states = collections.defaultdict(lambda: dict(t=0, acc={}, tied=False)); cur = None; sop = []
    body = txt.split("\nK:", 1)[1].split("\n", 1)[1] if "\nK:" in txt else ""
    for line in body.split("\n"):
        line = line.split("%")[0].rstrip() if not line.startswith("w:") else line
        if not line.strip(): continue
        mv = re.match(r"\[V:\s*(\S+?)\]\s*(.*)", line)
        if mv:
            cur, rest = mv.group(1), mv.group(2)
            ns = HP.parse_voice(rest, unit, ks, states[cur])
            if cur == "S1V1": sop.append(dict(notes=ns, w=[], raw_has_repeat=bool(re.search(r"\|:|:\||::", rest))))
            continue
        if line.startswith("w:") and cur == "S1V1" and sop: sop[-1]["w"].append(line[2:])
    return dict(metre=head("M"), lines=sop)


def align(notes, w):
    """hymn_parse.parse's alignment of one w: line to one soprano line's notes: returns {id(note): syllable dict} and the syllables in order"""
    toks = HP.lyric_tokens(w); out = {}; al = []; ti = 0
    for n in [n for n in notes if n["p"] is not None]:
        if n["tied"]: continue
        if ti >= len(toks): break
        tk = toks[ti]
        if tk in ("_", "*"): ti += 1; continue
        s = dict(syl=tk.rstrip("-"), joins=tk.endswith("-") or (ti + 1 < len(toks) and toks[ti + 1] == "-"))
        out[id(n)] = s; al.append(s); ti += 1
        while ti < len(toks) and toks[ti] == "-": ti += 1
    return out, al


def refrain_of(h):
    """Pe's refrain: soprano lines with exactly one w: line, in a hymn whose other worded soprano lines carry two or more.
    Returns None, or dict(H, line indices, sung notes, intervals, syllable map)"""
    L = h["lines"]; worded = [i for i, l in enumerate(L) if l["w"]]
    ref = [i for i in worded if len(L[i]["w"]) == 1]; oth = [i for i in worded if len(L[i]["w"]) >= 2]
    if not ref or not oth: return None
    H = max(len(L[i]["w"]) for i in oth)
    syl = {}; al = []
    for i in ref:
        m, a = align(L[i]["notes"], L[i]["w"][0]); syl.update(m); al += a
    words = HA.stanza_words(al); stress = {}
    for wd in words:
        st = HA.word_stresses("".join(x["syl"] for x in wd), len(wd))
        for j, x in enumerate(wd): stress[id(x)] = None if st is None else st[j]
    seq = [(i, n) for i, l in enumerate(L) for n in l["notes"] if n["p"] is not None and not n["tied"]]     # the soprano's sung notes in order
    rnotes = [n for i, n in seq if i in ref]
    if len(rnotes) < MIN_NOTES: return None
    refset = set(ref)
    pairs = [(a, b) for (ia, a), (ib, b) in zip(seq, seq[1:]) if ia in refset and ib in refset]
    intervals = tuple(b["p"] - a["p"] for a, b in zip(rnotes, rnotes[1:]))
    return dict(H=H, ref_lines=ref, n_sung=len(rnotes), pairs=pairs, syl=syl, stress=stress, intervals=intervals,
                repeat_in_refrain=any(L[i]["raw_has_repeat"] for i in ref))


def leaps(r):
    """MISFIT, FIT and left-out counts: leaps of 5 semitones or more between consecutive sung refrain notes, scored on the landing note"""
    mis = fit = out = 0
    for a, b in r["pairs"]:
        if abs(b["p"] - a["p"]) < LEAP: continue
        s = r["syl"].get(id(b)); st = None if s is None else r["stress"].get(id(s))
        if st is None: out += 1
        elif st == 0: mis += 1
        else: fit += 1
    d = r["n_sung"] - 1
    return dict(misfit=mis, fit=fit, left_out=out, MISFIT=mis / d, FIT=fit / d)


def bench():
    files = [e["file"] for e in RL.classes() if e["why"] == "in"]
    rows = []
    for f in files:
        h = parse_lines(os.path.join(RL.OH, f)); r = refrain_of(h)
        if r is None or r["H"] < 2: continue
        rows.append(dict(file=f, metre=h["metre"], r=r))
    groups = collections.defaultdict(list)
    for x in rows: groups[x["r"]["intervals"]].append(x)
    record = [x for x in rows if len(groups[x["r"]["intervals"]]) == 1]
    once = [max(g, key=lambda x: (x["r"]["H"], -rows.index(x))) for g in groups.values()]
    once.sort(key=lambda x: rows.index(x))
    return files, rows, record, once


def power(N, ks=(0.5, 0.8), books=2000):
    """pe_power.py's simulation (H uniform 2..6, 24 notes, base 8%, both fitted sets), at the realised N"""
    m1 = _mod("m1", "/home/claude/rvpe/reports/research_vectors/code/m1_spacing_optimum.py")
    def R(H, P, stanza=30.0, refrain=15.0):
        ts = [stanza + i * (stanza + refrain) for i in range(H)]; return m1.recall(m1.activation_after(ts, ts[-1] + refrain, 7, P), P)
    rng = np.random.default_rng(20261216); out = {}
    for name, P in m1.SETS.items():
        r = {H: R(H, P) for H in range(2, 7)}
        for k in ks:
            hits = 0
            for _ in range(books):
                Hs = rng.integers(2, 7, N); p = 0.08 * (1 - k * (np.array([r[h] for h in Hs]) - r[2]) / (r[6] - r[2]))
                share = rng.binomial(24, np.clip(p, 0, 1)) / 24
                if len(set(Hs)) > 1 and np.std(share) > 0:
                    rho, pv = stats.spearmanr(Hs, share, alternative="less"); hits += int(pv < 0.05)
            out[f"{name} k{k}"] = hits / books
    return out


def stratified(H, y, strata):
    """beside: within each metre with 3 or more hymns and H varying, ranks of H and y centred; pooled Pearson; one-sided t"""
    xs, ys, g = [], [], 0
    for s in set(strata):
        ix = [i for i, t in enumerate(strata) if t == s]
        if len(ix) < 3 or len({H[i] for i in ix}) < 2: continue
        rh = stats.rankdata([H[i] for i in ix]); ry = stats.rankdata([y[i] for i in ix])
        xs += list(rh - rh.mean()); ys += list(ry - ry.mean()); g += 1
    n = len(xs)
    if n - g - 1 < 2 or np.std(ys) == 0: return dict(n=n, strata=g, rho=None)
    rho = float(np.corrcoef(xs, ys)[0, 1]); df = n - g - 1; t = rho * np.sqrt(df / max(1e-12, 1 - rho ** 2))
    return dict(n=n, strata=g, rho=rho, p_less=float(stats.t.cdf(t, df)))


def test(rows):
    H = [x["r"]["H"] for x in rows]; Lp = [leaps(x["r"]) for x in rows]
    mis = [l["MISFIT"] for l in Lp]; fit = [l["FIT"] for l in Lp]; N = len(rows)
    res = dict(N=N, H_values=sorted(collections.Counter(H).items()), leaps_misfit=sum(l["misfit"] for l in Lp), leaps_fit=sum(l["fit"] for l in Lp),
               leaps_left_out=sum(l["left_out"] for l in Lp))
    if N < MIN_HYMNS or len(set(H)) < 3:
        res["verdict"] = "no reading (under power: fewer than 20 refrain hymns or fewer than 3 values of H)"; return res
    rm, pm = stats.spearmanr(H, mis, alternative="less"); rf, pf = stats.spearmanr(H, fit, alternative="less")
    res.update(rho_MISFIT=float(rm), p_MISFIT=float(pm), rho_FIT=float(rf), p_FIT_less=float(pf),
               stratified_MISFIT=stratified(H, mis, [x["metre"] for x in rows]), stratified_FIT=stratified(H, fit, [x["metre"] for x in rows]))
    if not (rm < 0 and pm < ALPHA): v = "KILL" + (" (killed under power: fewer than 40 refrain hymns)" if N < FULL_POWER else "")
    elif pf < ALPHA: v = "unsettled (both fall: FIT falls too)"
    else: v = "PASS"
    res["verdict"] = v; return res


def selftest():
    import tempfile
    f = 0
    abc = """X:1
T:Made up
M:4/4
L:1/4
K:C
[V: S1V1] C E G c | G E C2 |
w: 1.~a-way the morn-ing comes
w: 2.~the light is on the hill
w: 3.~and all the birds a-wake
[V: S1V2] C C C C | C C C2 |
[V: S1V1] c G e c | A F C2 |
w: hal-le-lu-jah sing a-loud
"""
    d = tempfile.mkdtemp(); p = os.path.join(d, "t.abc"); open(p, "w").write(abc)
    h = parse_lines(p); r = refrain_of(h)
    f += int(r is None)
    if r is None: print("selftest: refrain not found"); return 1
    f += int(r["H"] != 3) + int(r["ref_lines"] != [1]) + int(r["n_sung"] != 7)
    # refrain c G e c A F C (7 sung notes): leaps c->G (-5) on 'le' (unstressed in hallelujah? CMU: HH AE2 L AH0 L UW1 Y AH0 -> le=0), G->e (+9) on 'lu' (1),
    # A->F (-4) no, F->C (-5) on 'loud' (monosyllable, content: stressed); pairs inside the refrain only (G2->c of line 0 is not one)
    L = leaps(r)
    f += int((L["misfit"], L["fit"], L["left_out"]) != (1, 2, 0)) + int(abs(L["MISFIT"] - 1 / 6) > 1e-12)
    f += int(len(r["pairs"]) != 6)
    T = test([dict(metre="4/4", r=dict(r, H=h_)) for h_ in (2, 3)])
    f += int(not T["verdict"].startswith("no reading"))
    print(f"selftest: 8 checks, {f} failures"); return f


def main():
    a = sys.argv[1:]
    if "--selftest" in a: sys.exit(selftest())
    DRY = "--dry" in a
    if not DRY:
        import common12 as C12
        for p in (os.path.abspath(__file__), os.path.join(HERE, "PREDICTION.md")):
            if not C12._pushed_clean(p): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed")
    files, rows, record, once = bench()
    cov = dict(files_public_domain=len(files), refrain_hymns=len(rows), of_record_one_text_tunes=len(record), beside_each_tune_once=len(once),
               H_of_record=sorted(collections.Counter(x["r"]["H"] for x in record).items()),
               H_each_tune_once=sorted(collections.Counter(x["r"]["H"] for x in once).items()),
               refrain_lines_carrying_a_repeat_sign=sum(x["r"]["repeat_in_refrain"] for x in rows),
               shared_tune_groups=sum(1 for g in collections.Counter(x["r"]["intervals"] for x in rows).values() if g > 1),
               metres_of_record=sorted(collections.Counter(x["metre"] for x in record).items()))
    if DRY:
        cov["power_at_realised_N_of_record"] = power(len(record)) if len(record) >= 3 else None
        cov["power_at_realised_N_beside"] = power(len(once)) if len(once) >= 3 else None
        json.dump(cov, open(os.path.join(HERE, "dry.json"), "w"), indent=1); print(json.dumps(cov, indent=1)); return
    res = dict(coverage=cov, of_record=test(record), beside_each_tune_once=test(once),
               files_of_record=[x["file"] for x in record])
    json.dump(res, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=str)
    print(json.dumps({k: v for k, v in res.items() if k != "files_of_record"}, indent=1, default=str))


if __name__ == "__main__":
    main()
