"""Judging research, 27 Dec 18:17 pass: the second reading, part A (the pattern rows), exactly as RULES.md says.
Run once:  python3 read2.py   (from this folder). The guard refuses unless RULES.md, this file, build_records.py,
tank_traced.py and records.json are committed, unmodified and pushed to origin/judging-research, and the pinned
objects are at their pinned commits. Writes READ2.json and READ2.txt."""
import io, contextlib, sys, os, json, hashlib, subprocess, math, importlib.util, time
HERE = os.path.dirname(os.path.abspath(__file__)); RV = "/home/claude/rv/ideas"; FM = "/home/claude/fm/reports/formulas/ideas"
PIN_RV, PIN_FM = "aa41e695", "cf239efc"
MINE = ["RULES.md", "read2.py", "build_records.py", "tank_traced.py", "records.json"]
def sh(cmd, cwd): return subprocess.run(cmd, cwd=cwd, shell=True, capture_output=True, text=True).stdout.strip()
def guard():
    for f in MINE:
        assert sh(f"git status --porcelain -- {f}", HERE) == "", f"guard: {f} is modified or not committed"
        assert sh(f"git log -1 --format=%h -- {f}", HERE) != "", f"guard: {f} is not committed"
    sh("git fetch -q origin judging-research", HERE)
    head = sh("git rev-parse HEAD", HERE)
    assert sh(f"git merge-base --is-ancestor {head} origin/judging-research && echo yes", HERE) == "yes", "guard: not pushed"
    assert sh("git rev-parse --short=8 HEAD", RV) == PIN_RV, "guard: research-vectors not at pin"
    assert sh("git rev-parse --short=8 HEAD", os.path.dirname(os.path.dirname(FM))) == PIN_FM, "guard: formulas not at pin"
    assert sh("git status --porcelain", RV) == "" and sh("git status --porcelain", "/home/claude/fm") == "", "guard: object worktree dirty"
    for f in ("one_state_closure_load.py", "one_calculation.py", "one_state_walk.py"):
        a = hashlib.sha256(open(f"/tmp/fref/{f}", "rb").read()).hexdigest(); b = hashlib.sha256(open(f"{FM}/{f}", "rb").read()).hexdigest()
        assert a == b, f"guard: /tmp/fref/{f} differs from formulas at pin"
    return head
HEAD = guard()
sys.path.insert(0, "/tmp/fref"); sys.path.insert(0, RV); sys.path.insert(0, HERE)
with contextlib.redirect_stdout(io.StringIO()):
    import tank_listener as T
    import one_listener_cut as M
    import one_listener_instrument_nest as N
    import tank_traced as TT
    def load_cl():
        spec = importlib.util.spec_from_file_location("CL", "/tmp/fref/one_state_closure_load.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
    CL4 = load_cl(); CL5 = load_cl()
CL4.LOG_N = False; CL5.LOG_N = True
R = json.load(open(os.path.join(HERE, "records.json")))
for k, v in R.items(): assert hashlib.sha256(json.dumps(v["notes"]).encode()).hexdigest() == v["sha256"], k
notes = {k: [tuple(x) for x in v["notes"]] for k, v in R.items()}
OUT = {"judging_research_head": HEAD, "pins": {"research_vectors": PIN_RV, "formulas": PIN_FM}, "started": time.strftime("%Y-%m-%d %H:%M:%S %z")}
LOG = []
def say(s): print(s, flush=True); LOG.append(s)
def lastnote(k): return 4 * k - 1                       # line k (1-based) of 4-note lines ends at note 4k - 1
def lines_with_end(ends, nl):
    out = set()
    for e in ends:
        for k in range(1, nl + 1):
            if e >= lastnote(k) and (k == nl or e < lastnote(k + 1)): out.add(k)
    return sorted(out)
def name(nts, line_ends):
    sym = M.features_open(nts)[0]; segs, a = [], 0
    for e in line_ends: segs.append(tuple(sym[a:e + 1])); a = e + 1
    nm, s = {}, ""
    for x in segs: nm.setdefault(x, chr(65 + len(nm))); s += nm[x]
    return s
def falls(CL, letters):
    r = CL.run(letters, 17.0); L = [x[2] for x in r]
    return L, [None] + [L[i - 1] - L[i] for i in range(1, len(L))]   # falls[j] = fall when line j+1 is heard
def band_kind(b):
    if b["low"] < b["new_note"] < b["high"]: return "inside"
    if b["new_note"] < b["low"]: return "slower"
    if b["new_note"] > b["high"]: return "faster"
    return "edge"
# ---------- 1. the band first, every fifth-object record, every tempo read ----------
FIFTH = ["AAAA_m", "ABCA_u", "ABCA_m", "ABCB_m", "ABCABCA_m", "ABCAD_m"]
tempos = {k: [0.3, T.second_tempo(notes[k])] for k in FIFTH}
tempos_speed = [0.6, 0.15]
say("== 1. THE BAND, read first (c x plain note < median new-note price < c x longest note)")
BAND = {}
for k in FIFTH:
    for s in tempos[k]:
        b = T.band(notes[k], s); b["kind"] = band_kind(b); BAND[(k, s)] = b
        say(f"{k:10s} {s:.4f} s/beat: low {b['low']:.2f}  new note {b['new_note']:.2f}  high {b['high']:.2f}  x {b['x']:.3f}  -> {b['kind']}")
for s in tempos_speed:
    b = T.band(notes["ABCA_m"], s); b["kind"] = band_kind(b); BAND[("ABCA_m", s)] = b
    say(f"{'ABCA_m':10s} {s:.4f} s/beat (speeds row): low {b['low']:.2f}  new note {b['new_note']:.2f}  high {b['high']:.2f}  x {b['x']:.3f}  -> {b['kind']}")
OUT["band"] = {f"{k}@{s:.4f}": v for (k, s), v in BAND.items()}
# ---------- 2. the fifth object, pipe on (traced) at each tempo; pipe off once ----------
say("\n== 2. THE FIFTH OBJECT")
ON, OFF = {}, {}
for k in FIFTH:
    nl = len(R[k]["pattern"])
    for s in tempos[k]:
        r = TT.listen(notes[k], s); r["lines_with_end"] = lines_with_end(r["ends"], nl); ON[(k, s)] = r
        say(f"{k:10s} pipe ON  {s:.4f}: ends {r['ends']} -> lines with an end {r['lines_with_end']}; lines {r['lines']}; forced {r['forced']}; most {r['most']}; level after each line's last note {[round(r['level'][lastnote(j)], 2) for j in range(1, nl + 1)]}")
    r = T.listen(notes[k], 0.3, pipe=False); OFF[k] = r
    say(f"{k:10s} pipe OFF: lines {r['lines']}; figs {r['figs']}; forced {r['forced']}; most {r['most']}")
for s in tempos_speed:
    r = TT.listen(notes["ABCA_m"], s); r["lines_with_end"] = lines_with_end(r["ends"], 4); ON[("ABCA_m", s)] = r
    say(f"{'ABCA_m':10s} pipe ON  {s:.4f} (speeds row): ends {r['ends']} -> lines with an end {r['lines_with_end']}; lines {r['lines']}; forced {r['forced']}")
OUT["fifth_on"] = {f"{k}@{s:.4f}": v for (k, s), v in ON.items()}; OUT["fifth_off"] = OFF
CTRL = {}
for k in ("ABCA_m", "ABCB_m"):
    let = name(notes[k], OFF[k]["lines"]); L, F = falls(CL5, let); CTRL[k] = dict(letters=let, load=L, falls=F)
    say(f"{k:10s} control load (letters found by pipe off: {let}): load {[round(x, 2) for x in L]}; fall at the last line {F[-1]:+.2f}")
OUT["control_load"] = CTRL
# ---------- 3. the fourth object: lines found by the nest instrument at B = 128, doubling check at 256 ----------
say("\n== 3. THE FOURTH OBJECT")
FOURTH = ["ABCA_m", "ABCB_m", "ABCC_m", "ABCD_m", "AAAA_m", "ABCDA_m", "ABCDEA_m", "ABCDEFA_m", "ABCABCA_m", "ABCAD_m"]
F4 = {}
for k in FOURTH:
    with contextlib.redirect_stdout(io.StringIO()):
        a = N.listen(notes[k], 17.0, B=128); b = N.listen(notes[k], 17.0, B=256)
    cert = a[0] == b[0]; let = name(notes[k], a[0]); L, F = falls(CL4, let)
    F4[k] = dict(lines=a[0], certified=cert, letters=let, load=L, falls=F)
    say(f"{k:10s} lines {a[0]} (doubling check {'passes' if cert else 'FAILS'}); letters {let}; load {[round(x, 2) for x in L]}; fall at the last line {F[-1]:+.2f}")
OUT["fourth"] = F4
# ---------- 4. verdicts, by RULES.md ----------
say("\n== 4. VERDICTS (RULES.md section 4)")
V = []
def verdict(obj, row, holds, counted=True, seen="clean", note=""):
    V.append(dict(object=obj, row=row, holds=holds, counted=counted, seen=seen, note=note))
    say(f"[{obj}] {row}: {'holds' if holds else 'FORBIDDEN outcome'}{'' if counted else ' (reported, not counted)'}{'' if seen == 'clean' else ' [' + seen + ']'}{' -- ' + note if note else ''}")
def clause(k, s, inside_test, rowname):
    """the band clause (RULES 3.2): inside -> the row's forecast; slower -> dry after at least 90% of notes; faster -> forced >= 1"""
    b = BAND[(k, s)]["kind"]; r = ON[(k, s)]; n = len(notes[k])
    if b == "inside": return inside_test(), f"inside band"
    if b == "slower": return len(set(r["ends"])) >= 0.9 * n, f"outside, slower: the row is void; read instead 'dry after every note' ({len(set(r['ends']))} of {n})"
    if b == "faster": return r["forced"] >= 1, f"outside, faster: the row is void; read instead 'new notes not wholly kept' (forced {r['forced']})"
    return None, "edge of band: void"
for s_i in (0, 1):
    tag = "first tempo 0.3" if s_i == 0 else "second tempo"
    if s_i == 0:
        k = "AAAA_m"; s = tempos[k][0]
        h, why = clause(k, s, lambda: ON[(k, s)]["lines_with_end"] == [2, 3, 4], "AAAA")
        verdict("fifth, pipe on", f"P1 four identical lines: A A, then A, then A ({tag})", h, h is not None, note=why)
    k = "ABCA_u"; s = tempos[k][s_i]
    h, why = clause(k, s, lambda: 4 in ON[(k, s)]["lines_with_end"], "ABCAu")
    verdict("fifth, pipe on", f"P2 phrase closing on its own opening, nothing marked: an end after the return ({tag})", h, h is not None, seen="research vectors saw E F E and E G E at 0.6 s (17:44)", note=why)
    kA, kB = "ABCA_m", "ABCB_m"; sA, sB = tempos[kA][s_i], tempos[kB][s_i]
    bA, bB = BAND[(kA, sA)]["kind"], BAND[(kB, sB)]["kind"]
    if bA == "inside" and bB == "inside":
        rA, rB = ON[(kA, sA)], ON[(kB, sB)]
        fA = rA["level"][lastnote(3)] - rA["level"][lastnote(4)]; fB = rB["level"][lastnote(3)] - rB["level"][lastnote(4)]
        graded = fA > 0.5 and fA >= 1.3 * fB
        h = (4 in rA["lines_with_end"]) and (4 in rB["lines_with_end"]) and not graded
        verdict("fifth, pipe on", f"P3 A B C A against A B C B: both end at the last line, no grading ({tag})", h, note=f"inside band; line 4 has an end: ABCA {4 in rA['lines_with_end']}, ABCB {4 in rB['lines_with_end']}; tank falls {fA:+.2f} / {fB:+.2f}; graded {graded}")
    else:
        for kk, ss in ((kA, sA), (kB, sB)):
            h, why = clause(kk, ss, lambda: None, "")
            verdict("fifth, pipe on", f"P3 A B C A against A B C B ({tag}): {kk} outside the band", h, h is not None, note=why)
    k = "ABCABCA_m"; s = tempos[k][s_i]
    h, why = clause(k, s, lambda: {4, 7} <= set(ON[(k, s)]["lines_with_end"]), "")
    verdict("fifth, pipe on", f"P5 A B C A B C A: an end after line 4 and after line 7 ({tag})", h, h is not None, note=why)
    k = "ABCAD_m"; s = tempos[k][s_i]
    h, why = clause(k, s, lambda: 4 in ON[(k, s)]["lines_with_end"] and 5 not in ON[(k, s)]["lines_with_end"], "")
    verdict("fifth, pipe on", f"P6 A B C A D: an end after line 4, none after line 5 ({tag})", h, h is not None, note=why)
# speeds row
b6, b15 = BAND[("ABCA_m", 0.6)]["kind"], BAND[("ABCA_m", 0.15)]["kind"]
if b6 == "inside" and b15 == "inside":
    verdict("fifth, pipe on", "P4 the same marked tune at half and double speed: the ends differ", ON[("ABCA_m", 0.6)]["ends"] != ON[("ABCA_m", 0.15)]["ends"], note="both inside")
else:
    for s in (0.6, 0.15):
        h, why = clause("ABCA_m", s, lambda: None, "")
        verdict("fifth, pipe on", f"P4 speeds row at {s} s/beat: outside the band", h, h is not None, note=why)
    verdict("fifth, pipe on", "P4 the ends differ between half and double speed", ON[("ABCA_m", 0.6)]["ends"] != ON[("ABCA_m", 0.15)]["ends"], counted=False, note="reported only: a speed is outside the band")
# pipe off (the control)
verdict("fifth, pipe off", "C1 four identical lines: A | A | A | A", OFF["AAAA_m"]["lines"] == [3, 7, 11, 15], note=f"lines {OFF['AAAA_m']['lines']}")
verdict("fifth, pipe off", "C2 phrase closing on its own opening, nothing marked: no line end before the last note", OFF["ABCA_u"]["lines"] == [15], seen="research vectors heard unmarked A B C A so on the doubt-bounded listener (12:2x)", note=f"lines {OFF['ABCA_u']['lines']}")
verdict("fifth, pipe off", "C3 A B C A against A B C B: the opening's return falls most", CTRL["ABCA_m"]["falls"][-1] > CTRL["ABCB_m"]["falls"][-1], seen="formulas counted it at the letter level, 12:48 (+7.19 / +6.42)", note=f"{CTRL['ABCA_m']['falls'][-1]:+.2f} / {CTRL['ABCB_m']['falls'][-1]:+.2f}")
verdict("fifth, pipe off", "C4 the same line ends at half and double speed", True, counted=False, note="true by construction: with the pipe off no time is used")
# the fourth object
def f4(k): return F4[k]["falls"][-1]
cert = lambda *ks: all(F4[k]["certified"] for k in ks)
fa, fb, fc = f4("ABCA_m"), f4("ABCB_m"), f4("ABCC_m")
verdict("fourth", "F1 two steps: the opening's return falls 1.3 to 2.3 times another line's return (ABCB, ABCC), both above 1 bit",
        fb > 1 and fc > 1 and 1.3 <= fa / fb <= 2.3 and 1.3 <= fa / fc <= 2.3, cert("ABCA_m", "ABCB_m", "ABCC_m"), seen="research vectors counted these from sound (+5.49, +3.90, +3.77)", note=f"{fa:+.2f} / {fb:+.2f} / {fc:+.2f}; ratios {fa / fb if fb else float('nan'):.2f}, {fa / fc if fc else float('nan'):.2f}")
verdict("fourth", "F2 nothing returns (ABCD): fall under 0.5 bit", f4("ABCD_m") < 0.5, cert("ABCD_m"), seen="counted from sound by research vectors", note=f"{f4('ABCD_m'):+.2f}")
verdict("fourth", "F3 A A A A: fall under 0.5 bit", f4("AAAA_m") < 0.5, cert("AAAA_m"), seen="counted from sound by research vectors", note=f"{f4('AAAA_m'):+.2f}")
late = [f4("ABCDA_m"), f4("ABCDEA_m"), f4("ABCDEFA_m")]
verdict("fourth", "F4 no fall-off with how late the opening returns (4, 5, 6 lines): neither later fall under the first by more than 0.5", min(late[1:]) >= late[0] - 0.5, cert("ABCDA_m", "ABCDEA_m", "ABCDEFA_m"), seen="counted from sound by research vectors", note=" / ".join(f"{x:+.2f}" for x in late))
verdict("fourth", "F5 A B C A B C A: the opening's return at line 7 falls more than 1 bit", f4("ABCABCA_m") > 1.0, cert("ABCABCA_m"), note=f"{f4('ABCABCA_m'):+.2f}")
verdict("fourth", "F6 A B C A D: nothing returns at line 5: fall under 0.5 bit", f4("ABCAD_m") < 0.5, cert("ABCAD_m"), note=f"{f4('ABCAD_m'):+.2f}")
OUT["verdicts"] = V; OUT["finished"] = time.strftime("%Y-%m-%d %H:%M:%S %z")
json.dump(OUT, open(os.path.join(HERE, "READ2.json"), "w"), indent=1, default=str)
open(os.path.join(HERE, "READ2.txt"), "w").write("\n".join(LOG) + "\n")
