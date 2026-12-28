"""Judging research, 28 Dec 2026, the 02:17 pass: the second reading, part B1 (P3 with teeth on the 56-note records),
exactly as RULES_B1.md says. Run once:  python3 read_b1.py   (from this folder). The guard refuses unless RULES_B1.md,
this file, build_b1.py, closure_traced.py, check_closure_traced.py(.txt), records_b1.json, ideal_b1.json and
like_places_b1.md are committed, unmodified and pushed to origin/judging-research, records_b1.json has the sha256 named in
RULES_B1.md, and the objects are at their pins. No object is given a record's meta. Writes READ_B1.json and READ_B1.txt."""
import io, contextlib, sys, os, json, hashlib, subprocess, math, importlib.util, time, random
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__)); RV = "/home/claude/rv/ideas"; FM = "/home/claude/fm/reports/formulas/ideas"
PIN_RV, PIN_FM = "df8f81bc", "d70cd89b"
REC_SHA = "7f05cc44fc95df292d6cdaf875c4ddf1250edd0d4891984c0b4c4e28063752b7"
MINE = ["RULES_B1.md", "RUNS_B1.md", "read_b1.py", "build_b1.py", "closure_traced.py", "check_closure_traced.py", "check_closure_traced.txt",
        "records_b1.json", "ideal_b1.json", "like_places_b1.md"]
def sh(cmd, cwd): return subprocess.run(cmd, cwd=cwd, shell=True, capture_output=True, text=True).stdout.strip()
def guard():
    for f in MINE:
        assert sh(f"git status --porcelain -- {f}", HERE) == "", f"guard: {f} is modified or not committed"
        assert sh(f"git log -1 --format=%h -- {f}", HERE) != "", f"guard: {f} is not committed"
    sh("git fetch -q origin judging-research", HERE)
    head = sh("git rev-parse HEAD", HERE)
    assert sh(f"git merge-base --is-ancestor {head} origin/judging-research && echo yes", HERE) == "yes", "guard: not pushed"
    assert sh("git rev-parse --short=8 HEAD", RV) == PIN_RV, "guard: research-vectors not at pin"
    assert sh("git rev-parse --short=8 HEAD", FM) == PIN_FM, "guard: formulas not at pin"
    assert sh("git status --porcelain", RV) == "" and sh("git status --porcelain", FM) == "", "guard: object worktree dirty"
    assert hashlib.sha256(open(os.path.join(HERE, "records_b1.json"), "rb").read()).hexdigest() == REC_SHA, "guard: records differ"
    return head
sys.path.insert(0, FM); sys.path.insert(0, RV); sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "..", "P_proof_instruments"))
from ceiling import auc, dprime
from statistics import NormalDist
with contextlib.redirect_stdout(io.StringIO()):
    import tank_listener as T
    import one_listener_cut as M
    import one_listener_instrument_nest as N
    from closure_traced import run_traced
    def load_cl():
        spec = importlib.util.spec_from_file_location("CL", os.path.join(FM, "one_state_closure_load.py")); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
    CL4 = load_cl(); CL5 = load_cl()
CL4.LOG_N = False; CL5.LOG_N = True
NL, LL = 8, 7
def name(nts, line_ends):                  # part A's naming (read2.py), unchanged
    sym = M.features_open(nts)[0]; segs, a = [], 0
    for e in line_ends: segs.append(tuple(sym[a:e + 1])); a = e + 1
    nm, s = {}, ""
    for x in segs: nm.setdefault(x, chr(65 + len(nm))); s += nm[x]
    return s
LIMIT_BYTES, LIMIT_S = 3_500_000_000, 900      # run 2 (RUNS_B1.md): each object's reading of a record has 3.5 GB and 900 s
class Late(Exception): pass
def _alarm(*a): raise Late()
def guarded(fn):
    import signal
    signal.signal(signal.SIGALRM, _alarm); signal.alarm(LIMIT_S)
    try: return fn()
    except (MemoryError, Late) as e: return dict(not_read=type(e).__name__)
    finally: signal.alarm(0)
def one(item):
    import resource
    resource.setrlimit(resource.RLIMIT_AS, (LIMIT_BYTES, LIMIT_BYTES))
    key, kind, notes = item; notes = [tuple(x) for x in notes]; out = dict(key=key, kind=kind)
    rec_ends = [LL * k + LL - 1 for k in range(NL)]
    out["fourth"] = guarded(lambda: fourth(notes, rec_ends)); out["pipe_off"] = guarded(lambda: pipe_off(notes, rec_ends))
    return out
def fourth(notes, rec_ends):
    # the fourth object: lines from the nest instrument (B = 128, doubling check 256), the load by run(letters, 17), LOG_N off
    with contextlib.redirect_stdout(io.StringIO()):
        a = N.listen(notes, 17.0, B=128); b = N.listen(notes, 17.0, B=256)
    lines4 = list(a[0]); cert = lines4 == list(b[0]); let4 = name(notes, lines4)
    r4 = run_traced(CL4, let4, 17.0); L4 = [x[2] for x in r4]
    fall = [(0.0 if j == 0 else L4[j - 1]) - L4[j] for j in range(len(L4))]
    s4 = [fall[lines4.index(e)] if e in lines4 else float("-inf") for e in rec_ends]
    return dict(lines=lines4, certified=cert, letters=let4, load=L4, score=s4)
def pipe_off(notes, rec_ends):
    # the pipe-off object: its own lines, the chance of a phrase cut after each at its own time by run(letters, 17), LOG_N on
    r = T.listen(notes, 0.3, pipe=False); lines5 = list(r["lines"]); let5 = name(notes, lines5)
    r5 = run_traced(CL5, let5, 17.0); cut = [x[5] for x in r5]
    s5 = [cut[lines5.index(e)] if e in lines5 else float("-inf") for e in rec_ends]
    return dict(lines=lines5, letters=let5, most=r["most"], forced=r["forced"], cut=cut, score=s5)
Z = None
def dp(scores, truth): return dprime(auc(scores, truth))
def boot(keys, fn, seed):
    br = random.Random(seed); bs = []
    for _ in range(200):
        pick = [keys[br.randrange(len(keys))] for _ in keys]; bs.append(fn(pick))
    m = sum(bs) / len(bs); return (sum((x - m) ** 2 for x in bs) / (len(bs) - 1)) ** .5
if __name__ == "__main__":
    HEAD = guard(); t0 = time.time()
    R = json.load(open(os.path.join(HERE, "records_b1.json"))); IDEAL = json.load(open(os.path.join(HERE, "ideal_b1.json")))
    for k, v in R.items(): assert hashlib.sha256(json.dumps(v["notes"]).encode()).hexdigest() == v["sha256"], k
    items = [(k, v["kind"], v["notes"]) for k, v in R.items()]
    PROG = os.path.join("/tmp", "judging_b1_progress.jsonl")     # outside the repository; a record read is never read again
    done = {}
    if os.path.exists(PROG):
        for ln in open(PROG): x = json.loads(ln); done[x["key"]] = x
    todo = [it for it in items if it[0] not in done]
    with Pool(2, maxtasksperchild=1) as pool, open(PROG, "a") as fp:
        for x in pool.imap_unordered(one, todo):
            fp.write(json.dumps(x) + "\n"); fp.flush(); done[x["key"]] = x
            if len(done) % 40 == 0: print(f"{len(done)} of {len(items)} records, {time.time() - t0:.0f} s", flush=True)
    RES = {k: done[k] for k in R}
    LOG = []
    def say(s): print(s, flush=True); LOG.append(s)
    K_TESTS = 9; ALPHA = .05 / K_TESTS; z = NormalDist().inv_cdf(1 - ALPHA)
    say(f"judging-research {HEAD}; pins research-vectors {PIN_RV}, formulas {PIN_FM}; K {K_TESTS}, alpha {ALPHA:.5f}, z {z:.3f}; {time.time() - t0:.0f} s")
    BANDS = {("fourth", "G_S"): (0.5, 1.0), ("fourth", "G_R"): (0.40, 0.70), ("fourth", "G"): (0.0, 0.10), ("fourth", "G_0"): (0.0, 0.0),
             ("pipe_off", "G_S"): (0.0, 0.10), ("pipe_off", "G"): (0.0, 0.10), ("pipe_off", "G_0"): (0.0, 0.0), ("pipe_off", "G_R"): ("ceiling",)}
    OUT = {"head": HEAD, "pins": dict(research_vectors=PIN_RV, formulas=PIN_FM), "z": z, "alpha": ALPHA, "records": RES, "rows": {}, "verdicts": []}
    for obj in ("fourth", "pipe_off"):
        for kind in ("G", "G_S", "G_R", "G_0"):
            keys = [k for k in R if R[k]["kind"] == kind]
            notread = [k for k in keys if "not_read" in RES[k][obj]]
            uncert = [k for k in keys if obj == "fourth" and k not in notread and not RES[k]["fourth"]["certified"]]
            use = [k for k in keys if k not in uncert and k not in notread]
            match = sum(RES[k][obj].get("lines") == [LL * j + LL - 1 for j in range(NL)] for k in keys)
            def fn(ks):
                sc = [RES[k][obj]["score"][t] for k in ks for t in range(1, NL)]; tr = [R[k]["meta"]["final"][t] for k in ks for t in range(1, NL)]
                return dp(sc, tr)
            d = fn(use); se = boot(use, fn, 4242); di = IDEAL[kind]["d_ideal"]
            eta = (math.copysign((d / di) ** 2, d) if di > 0 else None)
            row = dict(d=d, se=se, d_ideal=di, eta=eta, n_songs=len(use), uncertified=len(uncert), not_read=len(notread), found_lines_equal_record_lines=match)
            band = BANDS[(obj, kind)]
            if band == ("ceiling",):
                holds = d <= di + z * se; why = f"ceiling: d' {d:+.3f} <= ideal {di:.3f} + z SE {z * se:.3f}"
            else:
                lo, hi = band; lo_d, hi_d = math.sqrt(lo) * di, math.sqrt(hi) * di
                holds = (lo_d - z * se) <= d <= (hi_d + z * se); why = f"band eta {lo}-{hi}: d' must lie in [{lo_d - z * se:+.3f}, {hi_d + z * se:+.3f}]; read {d:+.3f}"
            counted = not (len(uncert) + len(notread) > 0.10 * len(keys))
            row.update(holds=holds, counted=counted, why=why); OUT["rows"][f"{obj}:{kind}"] = row
            say(f"[{obj:8s}] {kind:4s}: d' {d:+.3f} (SE {se:.3f}) ideal {di:.3f} eta {eta if eta is None else round(eta, 3)}; songs {len(use)} (uncertified {len(uncert)}, not read {len(notread)}); found lines = the record's 8 lines on {match} of {len(keys)}; "
                f"{'holds' if holds else 'FORBIDDEN outcome'}{'' if counted else ' (NOT COUNTED: over 10% uncertified or not read)'} -- {why}")
            OUT["verdicts"].append(dict(object=obj, row=kind, holds=holds, counted=counted, why=why))
    # the knee (fourth object, G_R): eta at distances 4-5 against 1-2 (distance = phrase length - 1), ratio d'/d'_ideal
    keys = [k for k in R if R[k]["kind"] == "G_R" and RES[k]["fourth"].get("certified")]
    sys.path.insert(0, HERE); import build_b1 as B
    def plen(k, t):     # the length of the phrase that line t ends (meta, used only to split the questions)
        f = R[k]["meta"]["final"]; j = t - 1
        while j >= 0 and not f[j]: j -= 1
        return t - j     # lines in the phrase as heard in the song (a phrase begun before the song is short by its unseen lines)
    def ratio(ks, near):
        sc, tr, si = [], [], []
        for k in ks:
            let = R[k]["meta"]["letters"]
            for t in range(1, NL):
                fin = R[k]["meta"]["final"][t]
                if fin:
                    dist = plen(k, t) - 1
                    if (dist in (1, 2)) != near or dist not in (1, 2, 4, 5): continue
                sc.append(RES[k]["fourth"]["score"][t]); tr.append(fin); si.append(B.ideal_ret(list(let), t))
        return dp(sc, tr) / dp(si, tr)
    def diff(ks): return ratio(ks, False) - ratio(ks, True)
    dd = diff(keys); se = boot(keys, diff, 4343); holds = dd >= -z * se
    knee_counted = OUT["rows"]["fourth:G_R"]["counted"]     # the knee is read on G_R, so G_R's 10% rule holds for it (RULES_B1 4)
    say(f"[fourth  ] knee on G_R: (d'/d'_ideal) at distances 4-5 less at 1-2 = {dd:+.3f} (SE {se:.3f}); forbidden below {-z * se:+.3f}: {'holds' if holds else 'FORBIDDEN outcome'}{'' if knee_counted else ' (NOT COUNTED: G_R over 10% uncertified)'}"
        f"  [near {ratio(keys, True):.3f}, far {ratio(keys, False):.3f}]")
    OUT["rows"]["fourth:knee"] = dict(diff=dd, se=se, holds=holds, counted=knee_counted); OUT["verdicts"].append(dict(object="fourth", row="knee", holds=holds, counted=knee_counted))
    OUT["log"] = LOG; OUT["finished"] = time.strftime("%Y-%m-%d %H:%M:%S %z")
    json.dump(OUT, open(os.path.join(HERE, "READ_B1.json"), "w"), indent=0, default=str)
    open(os.path.join(HERE, "READ_B1.txt"), "w").write("\n".join(LOG) + "\n")
