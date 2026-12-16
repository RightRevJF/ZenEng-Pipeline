"""p12b.py: test songs' P12b (MARGIN2's floors, with the floor marks and the mended controls) on B2, as p12b/PREDICTION.md
reads it (committed and pushed before --run).

    python3 p12b.py --selftest   made-up record only
    python3 p12b.py --dry        provenance of every copy and coverage only: no MARGIN2, MARGIN or floor value is computed
    python3 p12b.py --run        the reading; refuses unless this file and PREDICTION.md are committed, unmodified and pushed

Read-only inputs, each checked at its stated commit before anything is read:
  PROBES   /home/claude/lvp   origin/main at 9e83dfe4 (P12 breaks as at aa9042d3, P12b controls, FLOOR_MARKS.json; records of 52, 54, 55, 76)
  LV8      /home/claude/lv8m  origin/luthier-v8-stage1 at 4f515671 (the marks' commit: lib/luthier/build_checks.py; the Gardeners' records)
  RV2      /home/claude/rv2   origin/research-vectors at d4275e35 (margin2_quantity.py, MARGIN2_RULE.md)
  RV       /home/claude/rvw   origin/research-vectors at 80b9cec4 (margin_quantity.py, the old reader, printed beside on the controls only)"""
import os, sys, json, gzip, subprocess, importlib.util, collections
from scipy.stats import binom

HERE = os.path.dirname(os.path.abspath(__file__))
JR = os.path.join(os.path.dirname(os.path.dirname(HERE)), "judging_research")
sys.path[:0] = [os.path.join(JR, "run12", "experiments")]
ROOTS = dict(PROBES=("/home/claude/lvp", "9e83dfe4"), LV8=("/home/claude/lv8m", "4f515671"),
             RV2=("/home/claude/rv2", "d4275e35"), RV=("/home/claude/rvw", "80b9cec4"))
for k, (d, c) in ROOTS.items():
    h = subprocess.run(["git", "-C", d, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    if not h.startswith(c): raise SystemExit(f"REFUSED: {d} is at {h[:8]}, not {c}")
PR, LV8, RV2, RV = (ROOTS[k][0] for k in ("PROBES", "LV8", "RV2", "RV"))


def _mod(name, path):
    s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


M2 = _mod("margin2_quantity", os.path.join(RV2, "reports/research_vectors/code/margin2_quantity.py"))
MQ = _mod("margin_quantity", os.path.join(RV, "reports/research_vectors/code/margin_quantity.py"))
BC = _mod("build_checks", os.path.join(LV8, "lib/luthier/build_checks.py"))
SETS = list(M2.m1.SETS)
MARKS = json.load(open(os.path.join(PR, "studies/framework/probes/floor_marks/FLOOR_MARKS.json")))["marks"]
FLOORS = ["LINE_END_HOLD", "STRESS_BEAT", "RETURN_KEPT", "PART_MOTION", "SUPPORT", "FIT_NO_PITCH", "FIT_ACCENT"]

SONGS = collections.OrderedDict([
    ("song52", (os.path.join(PR, "studies/production/rated_records/song52_the_room_next_door.record.json"), None, None)),
    ("song54", (os.path.join(PR, "studies/production/rated_records/song54_the_man_mama_prayed_id_be.record.json"), None, None)),
    ("song55", (os.path.join(PR, "studies/production/rated_records/song55_your_yard_man.record.json"), None, None)),
    ("song76", (os.path.join(PR, "songs/p86/lyric76.run.song.json"), None, None)),
    ("gardener_V3", (os.path.join(LV8, "studies/production/song32/fourteenth_reading.song.json"), "Dm", {55: "D"})),
    ("gardener_original", (os.path.join(LV8, "studies/framework/gardener_original.song.json"), "Dm", {55: "D"}))])

# (test, break probe, control probe, control tolerance: None = exactly equal at both sets)
TESTS = [("P12b count", "P12_count_split", "P12b_pad", None),
         ("P12b span", "P12_span_short", "P12b_pad", None),
         ("P12b vary", "P12_vary_early", "P12b_once", 0.01)]
EPS = 1e-12


def load(p):
    return json.load(gzip.open(p)) if p.endswith(".gz") else json.load(open(p))


def manifest():
    m = []
    for f in ("P12_MANIFEST.json", "P12b_MANIFEST.json"):
        m += [e for e in json.load(open(os.path.join(PR, "studies/framework/probes", f))) if e.get("song") and e.get("probe")]
    return m


def copy_path(M, song, probe):
    e = next((e for e in M if e["song"] == song and e["probe"] == probe and e.get("made") and e.get("file")), None)
    return None if e is None else os.path.join(PR, e["file"])


def notes_of(rec):
    return rec["lead"] if "lead" in rec else rec["melody"]["notes"]


def provenance(orig, cp):
    a, b = notes_of(orig), notes_of(cp)
    if len(a) != len(b): return dict(equal_count=False)
    fields = collections.Counter(k for x, y in zip(a, b) for k in set(x) | set(y) if x.get(k) != y.get(k))
    changed = sum(1 for x, y in zip(a, b) if x != y)
    skip = {"lead", "melody", "harm", "harm_hi", "harm_lo"}
    other = sorted(k for k in set(orig) | set(cp) if k not in skip and orig.get(k) != cp.get(k))
    if "melody" in orig:
        other += sorted("melody." + k for k in set(orig["melody"]) | set(cp["melody"]) if k != "notes" and orig["melody"].get(k) != cp["melody"].get(k))
    on_shift = sorted({y["on"] - x["on"] for x, y in zip(a, b)})
    return dict(equal_count=True, notes_changed=changed, fields=dict(fields), other_keys_differ=other,
                onset_shifts=on_shift[:3] + (["..."] if len(on_shift) > 3 else []))


def margin2(rec):
    nts, bpb, bpm, said = M2.notes_from_record(rec)
    out = M2.margin2(nts, bpb, bpm)
    return {s: out[s]["MARGIN2"] for s in SETS}, {s: out[s]["CARRY2_NEAR_2bar"] for s in SETS}, said


def margin_old(rec):
    nts, bpb, bpm, said = MQ.notes_from_record(rec)
    out = MQ.margin(nts, bpb, bpm)
    return {s: out[s]["MARGIN"] for s in SETS}


def floors(rec, key, turns):
    r = BC.read(rec, key, turns)
    return {k: r.get(k) for k in FLOORS}


def sound(fl):
    """PREDICTION_P12b section 3: below a mark on any floor (strictly) is not sound; a floor with no reading is listed"""
    below = [k for k in FLOORS if fl.get(k) is not None and fl[k] < MARKS[k] - 1e-12]
    none = [k for k in FLOORS if fl.get(k) is None]
    return dict(sound=not below, below=below, no_reading=none)


def pair_sign(orig, cp):
    s = {0 if abs(cp[k] - orig[k]) <= EPS else (1 if cp[k] < orig[k] else -1) for k in orig}
    return s.pop() if len(s) == 1 else None


def ctrl_move(o, c, tol):
    rel = {k: (abs(c[k] - o[k]) / abs(o[k]) if abs(o[k]) > EPS else (0.0 if abs(c[k]) <= EPS else float("inf"))) for k in o}
    moved = any(c[k] != o[k] for k in o) if tol is None else any(v > tol for v in rel.values())
    return dict(rel_move=rel, abs_diff={k: c[k] - o[k] for k in o}, moved=moved)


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
    pad = dict(rec, lead=[dict(n, on=n["on"] + 48) for n in lead])
    a, _, _ = margin2(rec); b, _, _ = margin2(pad)
    f += int(set(a) != set(SETS)) + int(ctrl_move(a, b, None)["moved"])                       # a bar of silence: no move
    brk = dict(rec, lead=[dict(n, midi=n["midi"] + (1 + n["on"] // 48) % 3) if n["sec"] == "Chorus 3" and n["line"] == 1 and n["on"] % 192 == 168 else n for n in lead])
    c, _, _ = margin2(brk); f += int(pair_sign(a, c) != 1)                                     # a broken return lowers it
    f += int(sound({k: MARKS[k] for k in FLOORS})["sound"] is not True)                         # at the mark is sound
    f += int(sound(dict({k: MARKS[k] for k in FLOORS}, RETURN_KEPT=MARKS["RETURN_KEPT"] - 0.01))["below"] != ["RETURN_KEPT"])
    f += int(ctrl_move({"x": 1.0}, {"x": 1.0 + 1e-15}, None)["moved"] is not True)             # tolerance 0 is exact
    B = b2([True] * 5, 0.05 / 3); f += int(B["power"] != 0.0 or B["verdict"] != "unsettled")
    B = b2([True] * 6, 0.05 / 3); f += int(B["k_crit"] != 6 or B["verdict"] != "passes")
    print(f"selftest: 8 checks, {f} failures"); return f


def main():
    a = sys.argv[1:]
    if "--selftest" in a: sys.exit(selftest())
    M = manifest(); DRY = "--dry" in a
    if not DRY:
        import common12 as C12
        for p in (os.path.abspath(__file__), os.path.join(HERE, "PREDICTION.md")):
            if not C12._pushed_clean(p): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed")
    probes = sorted({t[1] for t in TESTS} | {t[2] for t in TESTS})
    cov = {}; prov = {}
    for s, (p, key, turns) in SONGS.items():
        R = load(p)
        for pr in probes:
            f = copy_path(M, s, pr); cov[f"{s} {pr}"] = bool(f)
            if f: prov[f"{s} {pr}"] = provenance(R, load(f))
    K = 3; ALPHA = 0.05 / K
    res = dict(K=K, alpha=ALPHA, marks=MARKS, pairs_by_test={t[0]: sum(cov[f"{s} {t[1]}"] for s in SONGS) for t in TESTS},
               controls_by_test={t[0]: sum(cov[f"{s} {t[2]}"] for s in SONGS) for t in TESTS}, provenance=prov,
               roots={k: v[1] for k, v in ROOTS.items()})
    if DRY:
        json.dump(res, open(os.path.join(HERE, "dry.json"), "w"), indent=1); print(json.dumps(res, indent=1)); return
    Q = {}
    for s, (p, key, turns) in SONGS.items():
        for pr in [None] + probes:
            f = p if pr is None else copy_path(M, s, pr)
            if not f: continue
            R = load(f); mg, near, said = margin2(R); fl = floors(R, key, turns)
            Q[(s, pr)] = dict(MARGIN2=mg, CARRY2_NEAR_2bar=near, said=said, floors=fl, soundness=sound(fl),
                              MARGIN_old=margin_old(R) if (pr is None or pr.startswith("P12b")) else None)
    out = {}
    for name, brk, ctl, tol in TESTS:
        pairs = {}; rights = []
        for s in SONGS:
            if (s, brk) not in Q: continue
            o, c = Q[(s, None)], Q[(s, brk)]; sg = pair_sign(o["MARGIN2"], c["MARGIN2"])
            if not o["soundness"]["sound"]: status = "no reading: the song is below a mark"
            elif not c["soundness"]["sound"]: status = "no reading: the copy is not sound"
            else: status = "read"; rights.append(sg == 1)
            pairs[s] = dict(status=status, song=o["MARGIN2"], copy=c["MARGIN2"], sign=sg,
                            rel={k: c["MARGIN2"][k] / o["MARGIN2"][k] - 1 for k in SETS},
                            copy_below=c["soundness"]["below"], song_below=o["soundness"]["below"])
        ctrls = {}
        for s in SONGS:
            if (s, ctl) not in Q: continue
            o, c = Q[(s, None)], Q[(s, ctl)]; mv = ctrl_move(o["MARGIN2"], c["MARGIN2"], tol)
            of_record = o["soundness"]["sound"] and c["soundness"]["sound"]
            old = ctrl_move(o["MARGIN_old"], c["MARGIN_old"], tol) if o["MARGIN_old"] and c["MARGIN_old"] else None
            ctrls[s] = dict(of_record=of_record, moved=mv["moved"], rel_move=mv["rel_move"], abs_diff=mv["abs_diff"],
                            copy_below=c["soundness"]["below"], old_reader_beside=old)
        B = b2(rights, ALPHA) if len(rights) >= 2 else dict(N=len(rights), right=sum(rights), verdict="no reading (fewer than 2 pairs)")
        rec_c = [c for c in ctrls.values() if c["of_record"]]; moved = sum(c["moved"] for c in rec_c)
        final = B["verdict"]
        if rec_c and moved / len(rec_c) > 0.25: final = (final + " (and moves on its control)") if final.startswith("out") else "out (moves on its control)"
        brk_all = [p["sign"] == 1 for p in pairs.values()]
        out[name] = dict(break_=brk, control=ctl, tol=("exact" if tol is None else tol), B2=B, verdict=final,
                         control_moved_of_record=f"{moved} of {len(rec_c)}",
                         control_moved_every_copy_beside=f"{sum(c['moved'] for c in ctrls.values())} of {len(ctrls)}",
                         beside_every_pair_read_regardless_of_floors=dict(n=len(brk_all), right=sum(brk_all)),
                         beside_at_alpha_05=b2(rights, 0.05) if len(rights) >= 2 else None, pairs=pairs, controls=ctrls)
    res["tests"] = out
    res["values"] = {f"{s} {pr or 'SONG'}": q for (s, pr), q in Q.items()}
    json.dump(res, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=str)
    for s in SONGS: print("SONG", s, Q[(s, None)]["soundness"], {k: round(v, 5) for k, v in Q[(s, None)]["MARGIN2"].items()})
    for n, t in out.items():
        print(n, t["verdict"], json.dumps(t["B2"]), "control(of record)", t["control_moved_of_record"], "every copy", t["control_moved_every_copy_beside"],
              "regardless of floors", t["beside_every_pair_read_regardless_of_floors"])
        for s, p in t["pairs"].items(): print("   ", s, p["status"], p["sign"], {k: round(v, 4) for k, v in p["rel"].items()}, "below:", p["copy_below"])
        for s, c in t["controls"].items():
            print("    ctrl", s, "of record" if c["of_record"] else "beside", c["moved"], {k: f"{v:.3g}" for k, v in c["abs_diff"].items()},
                  "old:", None if not c["old_reader_beside"] else {k: round(v, 4) for k, v in c["old_reader_beside"]["rel_move"].items()})


if __name__ == "__main__":
    main()
