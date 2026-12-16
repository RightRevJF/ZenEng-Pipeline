"""p12_13.py: test songs' probes P12 (MARGIN's movable terms) and P13 (GIVEN_BACK's floor) on B2, as p12_p13/PREDICTION.md
reads them (committed and pushed before --run).

    python3 p12_13.py --selftest  made-up record only
    python3 p12_13.py --dry     provenance of every copy and coverage only: no MARGIN, GIVEN_BACK or floor value is computed
    python3 p12_13.py --run     the reading; refuses unless this file and PREDICTION.md are committed, unmodified and pushed

Read-only inputs, each checked at its stated commit or blob before anything is read:
  PROBES   /home/claude/lvp13  origin/main at aa9042d3 (P12 and P13 copies and manifests; records of 52, 54, 55, 76)
  LV8      /home/claude/lv8h   origin/luthier-v8-stage1 at 215bbc3b (the Gardeners' records; lib/luthier/build_checks.py)
  RV       /home/claude/rvw    origin/research-vectors at 80b9cec4 (margin_quantity.py with notes_from_record)
  FO       /home/claude/fow    origin/formulas at 29f1ad45 (identity_quantity.py, the commit test songs checked)"""
import os, sys, json, gzip, subprocess, importlib.util, collections
from scipy.stats import binom

HERE = os.path.dirname(os.path.abspath(__file__))
JR = os.path.join(os.path.dirname(os.path.dirname(HERE)), "judging_research")
sys.path[:0] = [os.path.join(JR, "run12", "experiments")]
ROOTS = dict(PROBES=("/home/claude/lvp13", "aa9042d3"), LV8=("/home/claude/lv8h", "215bbc3b"),
             RV=("/home/claude/rvw", "80b9cec4"), FO=("/home/claude/fow", "29f1ad45"))
for k, (d, c) in ROOTS.items():
    h = subprocess.run(["git", "-C", d, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    if not h.startswith(c): raise SystemExit(f"REFUSED: {d} is at {h[:8]}, not {c}")
PR, LV8, RV, FO = (ROOTS[k][0] for k in ("PROBES", "LV8", "RV", "FO"))


def _mod(name, path):
    s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


MQ = _mod("margin_quantity", os.path.join(RV, "reports/research_vectors/code/margin_quantity.py"))
IQ = _mod("identity_quantity", os.path.join(FO, "reports/formulas/code/identity_quantity.py"))

SONGS = collections.OrderedDict([
    ("song52", (os.path.join(PR, "studies/production/rated_records/song52_the_room_next_door.record.json"), None, None)),
    ("song54", (os.path.join(PR, "studies/production/rated_records/song54_the_man_mama_prayed_id_be.record.json"), None, None)),
    ("song55", (os.path.join(PR, "studies/production/rated_records/song55_your_yard_man.record.json"), None, None)),
    ("song76", (os.path.join(PR, "songs/p86/lyric76.run.song.json"), None, None)),
    ("gardener_V3", (os.path.join(LV8, "studies/production/song32/fourteenth_reading.song.json"), "Dm", {55: "D"})),
    ("gardener_original", (os.path.join(LV8, "studies/framework/gardener_original.song.json"), "Dm", {55: "D"}))])

# (test, quantity, break probe, control probe, control tolerance); K for each quantity (P12: MARGIN; P13: GIVEN_BACK) counts its B2 tests that can be read (N >= 2)
TESTS = [("P12 count", "MARGIN", "P12_count_split", "P12_count_ctrl", 0.01),
         ("P12 span", "MARGIN", "P12_span_short", "P12_span_ctrl", 0.01),
         ("P12 vary", "MARGIN", "P12_vary_early", "P12_vary_ctrl", 0.01),
         ("P13 hook", "GIVEN_BACK", "P13_hook_plain", "P12_vary_ctrl", 0.015),
         ("P13 count", "GIVEN_BACK", "P12_count_split", "P12_count_ctrl", 0.015)]
EPS = 1e-12


def load(p):
    return json.load(gzip.open(p)) if p.endswith(".gz") else json.load(open(p))


def manifest():
    m = []
    for f in ("P12_MANIFEST.json", "P13_MANIFEST.json"):
        m += [e for e in json.load(open(os.path.join(PR, "studies/framework/probes", f))) if e.get("song") and e.get("probe")]
    return m


def copy_path(M, song, probe):
    e = next((e for e in M if e["song"] == song and e["probe"] == probe and e.get("made") and e.get("file")), None)
    return None if e is None else os.path.join(PR, e["file"])


def notes_of(rec):
    return rec["lead"] if "lead" in rec else rec["melody"]["notes"]


def provenance(orig, cp):
    """which note fields differ (equal note count required), and whether anything outside the sung line and its harmony differs"""
    a, b = notes_of(orig), notes_of(cp)
    if len(a) != len(b): return dict(equal_count=False)
    fields = collections.Counter(k for x, y in zip(a, b) for k in set(x) | set(y) if x.get(k) != y.get(k))
    changed = sum(1 for x, y in zip(a, b) if x != y)
    skip = {"lead", "melody", "harm", "harm_hi", "harm_lo"}
    other = sorted(k for k in set(orig) | set(cp) if k not in skip and orig.get(k) != cp.get(k))
    if "melody" in orig:
        other += sorted("melody." + k for k in set(orig["melody"]) | set(cp["melody"]) if k != "notes" and orig["melody"].get(k) != cp["melody"].get(k))
    return dict(equal_count=True, notes_changed=changed, fields=dict(fields), other_keys_differ=other)


def lines_of(rec):
    """GIVEN_BACK's input: the sung line cut by the record's own (section, line) marks, in time order; group = chorus or other"""
    by = collections.OrderedDict()
    for n in sorted(notes_of(rec), key=lambda n: n["on"]):
        by.setdefault((n.get("sec"), n.get("line")), []).append(n)
    L = sorted(by.items(), key=lambda kv: kv[1][0]["on"])
    lines = [[(n["on"] / 12, n["dur"] / 12, n["midi"]) for n in ns] for _, ns in L]
    groups = ["chorus" if str(k[0]).lower().startswith(("chorus", "refrain")) else "other" for k, _ in L]
    return lines, groups


def margin(rec):
    nts, bpb, bpm, said = MQ.notes_from_record(rec)
    out = MQ.margin(nts, bpb, bpm)
    return {s: out[s]["MARGIN"] for s in MQ.m2r.m1.SETS}, {s: out[s]["CARRY_NEAR_2bar"] for s in MQ.m2r.m1.SETS}, said


def given_back(rec):
    lines, groups = lines_of(rec); g = IQ.given_back(lines, groups)
    return ({f"{p}_n{n}": g[p][f"GIVEN_BACK_n{n}"] for p in ("SELF", "SIZE") for n in IQ.N_HEARINGS},
            {f"{p}_n{n}": g[p][f"RATE_n{n}"] for p in ("SELF", "SIZE") for n in IQ.N_HEARINGS})


def floors(rec, key, turns):
    BC = _mod("build_checks", os.path.join(LV8, "lib/luthier/build_checks.py"))
    r = BC.read(rec, key, turns)
    return {k: r.get(k) for k in BC.FLOOR + ["FIT_NO_PITCH", "FIT_ACCENT"]}


def pair_sign(orig, cp):
    """+1 when the copy is lower at every reading, -1 when higher at every one, 0 when every reading ties, None when they disagree"""
    s = {0 if abs(cp[k] - orig[k]) <= EPS else (1 if cp[k] < orig[k] else -1) for k in orig}
    return s.pop() if len(s) == 1 else None


def b2(rights, alpha):
    N = len(rights); tells = sum(rights); share = tells / N if N else 0.0
    kc = next((k for k in range(N + 1) if binom.sf(k - 1, N, 0.5) <= alpha), None)
    power = float(binom.sf(kc - 1, N, 0.8)) if kc is not None else 0.0; pv = float(binom.sf(tells - 1, N, 0.5)) if N else 1.0
    if power >= 0.2 and pv < alpha and share >= 0.75: v = "passes"
    elif share < 0.60 or tells <= N / 2: v = "out"
    else: v = "unsettled"
    return dict(N=N, right=tells, share=round(share, 3), k_crit=kc, power=round(power, 3), p=pv, verdict=v)


def selftest():
    f = 0
    tune = [60, 62, 64, 62, 60, 67, 65, 64]
    lead = []
    for k, sec in enumerate(["Verse 1", "Chorus 1", "Verse 2", "Chorus 2", "Chorus 3"]):
        for ln in range(2):
            for i, m in enumerate(tune if sec.startswith("Chorus") else [x + ln + k for x in tune]):
                lead.append(dict(on=(k * 8 + ln * 4) * 48 + i * 24, dur=24, midi=m, sec=sec, line=ln))
    rec = dict(lead=lead, bars=[dict(len=48)] * 40, qbpm=100)
    L, G = lines_of(rec); f += int(len(L) != 10 or G.count("chorus") != 6)
    mg, near, said = margin(rec); gb, rate = given_back(rec)
    f += int(set(mg) != set(MQ.m2r.m1.SETS)) + int(len(gb) != 4)
    f += int(pair_sign({"a": 1, "b": 2}, {"a": 0.5, "b": 1}) != 1) + int(pair_sign({"a": 1, "b": 2}, {"a": 0.5, "b": 3}) is not None)
    f += int(pair_sign({"a": 1}, {"a": 1}) != 0)
    B = b2([True] * 5, 0.05); f += int(B["verdict"] != "passes" or B["k_crit"] != 5)
    B = b2([True] * 5, 0.05 / 3); f += int(B["power"] != 0.0 or B["verdict"] != "unsettled")
    print(f"selftest: 8 checks, {f} failures"); return f


def main():
    a = sys.argv[1:]
    if "--selftest" in a: sys.exit(selftest())
    M = manifest(); DRY = "--dry" in a
    if not DRY:
        import common12 as C12
        for p in (os.path.abspath(__file__), os.path.join(HERE, "PREDICTION.md")):
            if not C12._pushed_clean(p): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed")
    probes = sorted({t[2] for t in TESTS} | {t[3] for t in TESTS})
    cov = {}; prov = {}
    for s, (p, key, turns) in SONGS.items():
        R = load(p)
        for pr in probes:
            f = copy_path(M, s, pr)
            cov[f"{s} {pr}"] = bool(f)
            if f: prov[f"{s} {pr}"] = provenance(R, load(f))
    readable = {t[0]: sum(1 for s in SONGS if cov[f"{s} {t[2]}"]) for t in TESTS}
    K = {q: sum(1 for t in TESTS if t[1] == q and readable[t[0]] >= 2) for q in ("MARGIN", "GIVEN_BACK")}      # each rule file its own K
    ALPHA = {q: 0.05 / k for q, k in K.items() if k}
    res = dict(K=K, alpha=ALPHA, pairs_by_test=readable, controls_by_test={t[0]: sum(1 for s in SONGS if cov[f"{s} {t[3]}"]) for t in TESTS},
               provenance=prov, roots={k: v[1] for k, v in ROOTS.items()})
    if DRY:
        json.dump(res, open(os.path.join(HERE, "dry.json"), "w"), indent=1); print(json.dumps(res, indent=1)); return
    vals = {}
    for s, (p, key, turns) in SONGS.items():
        R = load(p); vals[(s, None)] = R
        for pr in probes:
            f = copy_path(M, s, pr)
            if f: vals[(s, pr)] = load(f)
    Q = {}
    for (s, pr), R in vals.items():
        mg, near, said = margin(R); gb, rate = given_back(R); key, turns = SONGS[s][1], SONGS[s][2]
        Q[(s, pr)] = dict(MARGIN=mg, CARRY_NEAR_2bar=near, said=said, GIVEN_BACK=gb, RATE=rate, floors=floors(R, key, turns))
    out = {}
    for name, qty, brk, ctl, tol in TESTS:
        pairs = {}; rights = []; disagree = []
        for s in SONGS:
            if (s, brk) not in Q: continue
            o, c = Q[(s, None)][qty], Q[(s, brk)][qty]; sg = pair_sign(o, c)
            fo, fc = Q[(s, None)]["floors"], Q[(s, brk)]["floors"]
            fell = [k for k in fo if fo[k] is not None and fc[k] is not None and fc[k] < fo[k] - 1e-9]
            pairs[s] = dict(song=o, copy=c, sign=sg, floors_lower_on_copy=fell)
            if qty == "GIVEN_BACK" and sg is None: disagree.append(s); continue          # P13: read only where all four agree
            rights.append(sg == 1)
        ctrls = {}
        for s in SONGS:
            if (s, ctl) not in Q: continue
            o, c = Q[(s, None)][qty], Q[(s, ctl)][qty]
            rel = {k: (abs(c[k] - o[k]) / abs(o[k]) if abs(o[k]) > EPS else (0.0 if abs(c[k]) <= EPS else float("inf"))) for k in o}
            ctrls[s] = dict(rel_move=rel, moved=any(v > tol for v in rel.values()))
        B = b2(rights, ALPHA[qty]) if len(rights) >= 2 else dict(N=len(rights), verdict="no reading (fewer than 2 pairs)")
        moved = sum(c["moved"] for c in ctrls.values()); csh = moved / len(ctrls) if ctrls else None
        final = B["verdict"]
        if csh is not None and csh > 0.25: final = (final + " (and moves on its control)") if final.startswith("out") else "out (moves on its control)"
        beside_05 = b2(rights, 0.05) if len(rights) >= 2 else None
        nofloor = [pairs[s]["sign"] == 1 for s in pairs if not pairs[s]["floors_lower_on_copy"] and s not in disagree]
        out[name] = dict(quantity=qty, break_=brk, control=ctl, tol=tol, B2=B, verdict=final, control_moved=f"{moved} of {len(ctrls)}",
                         disagree_not_read=disagree, pairs=pairs, controls=ctrls, beside_at_alpha_05=beside_05,
                         beside_pairs_with_no_floor_lower=dict(n=len(nofloor), right=sum(nofloor)))
    res["tests"] = out
    res["values"] = {f"{s} {pr or 'SONG'}": {k: v for k, v in q.items()} for (s, pr), q in Q.items()}
    json.dump(res, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=str)
    for n, t in out.items():
        print(n, t["verdict"], json.dumps(t["B2"]), "control", t["control_moved"], "disagree", t["disagree_not_read"],
              "no-floor-lower", t["beside_pairs_with_no_floor_lower"], "alpha.05", (t["beside_at_alpha_05"] or {}).get("verdict"))
        for s, p in t["pairs"].items(): print("   ", s, p["sign"], "floors lower:", p["floors_lower_on_copy"])
        for s, c in t["controls"].items(): print("    ctrl", s, {k: round(v, 4) for k, v in c["rel_move"].items()})


if __name__ == "__main__":
    main()
