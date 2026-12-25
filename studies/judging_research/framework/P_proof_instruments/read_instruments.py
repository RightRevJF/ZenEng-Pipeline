"""Read one candidate system on the proof instruments (P1, P2, P3, P6). Judging research, 24 Dec 2026.
WRITTEN 24 DEC, NOT RUN ON ANY SYSTEM. Under ORDER_the_reading, nothing is read before 08:00 ET on 27 Dec, and then only
under a filled EXPECTATIONS_<system>.md, committed and pushed first (the guard below refuses otherwise).

    python3 read_instruments.py <system_module.py> <system_name>
    python3 read_instruments.py --selftest          # code checks on two toy measures that are no candidate system

A system module supplies:
    V(song) -> float                 its verdict on a whole song (any single number it stands behind; only order is read
                                     in P2 and P6's sign, only differences in P1)
  optional:
    STATE(lines) -> tuple            its declared state after the given lines (list of lines, each [[dur, midi], ...])
    CLOSE(song, t) -> float          its expectation that line t (0-based) ends a phrase, having heard lines 0..t-1
    MEMORY_LINES = int               its declared memory span in lines, for P3
"""
import sys, os, json, hashlib, subprocess, importlib.util, itertools, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ceiling as CE

INSTR_SHA = None    # filled from INSTRUMENTS_SHA256 below at load
def load_instruments():
    p = os.path.join(HERE, "instruments.json"); txt = open(p).read()
    want = open(os.path.join(HERE, "INSTRUMENTS_SHA256")).read().split()[0]
    got = hashlib.sha256(txt.encode()).hexdigest()
    if got != want: sys.exit(f"instruments.json sha256 {got} is not the committed {want}: refused")
    return json.loads(txt)

def lines_of(s): return [ln for sec in s["sections"] for ln in sec["lines"]]

# ------------------------------------------------------------------------------------------------ the guard
def git(*a): return subprocess.run(["git", *a], cwd=HERE, capture_output=True, text=True).stdout.strip()
def guard(paths):
    for p in paths:
        rel = os.path.relpath(p, git("rev-parse", "--show-toplevel"))
        if not git("ls-files", "--", p): sys.exit(f"guard: {rel} is not committed: refused")
        if git("status", "--porcelain", "--", p): sys.exit(f"guard: {rel} is modified: refused")
    git("fetch", "origin", "judging-research")
    head = git("rev-parse", "HEAD")
    if subprocess.run(["git", "merge-base", "--is-ancestor", head, "origin/judging-research"], cwd=HERE).returncode != 0:
        sys.exit("guard: HEAD is not pushed to origin/judging-research: refused")

def expectations_ok(path):
    if not os.path.exists(path): sys.exit(f"guard: {os.path.basename(path)} does not exist: refused")
    if unfilled(open(path).read()): sys.exit(f"guard: {os.path.basename(path)} still has BLANK entries: refused")

def unfilled(txt):
    """a BLANK left anywhere but the title line (the template's title, and the windows' titles, say 'every BLANK filled';
    mended 25 Dec 18:17, before any reading, when the dry run of gather.py showed the old test refusing two filled files)"""
    return "BLANK" in "\n".join(txt.split("\n")[1:])

# ------------------------------------------------------------------------------------------------ P1
def read_P1(sysm, I, tau):
    songs = {s["id"]: s for s in I["P1_matches"]}
    B = sorted({s["meta"]["beginning"] for s in songs.values()}); E = sorted({s["meta"]["ending"] for s in songs.values()})
    H = np.array([[sysm.V(songs[f"P1_{b}_{e}"]) for e in E] for b in B], float)
    Hc = H - H.mean()
    sv = np.linalg.svd(Hc - Hc.mean(axis=0, keepdims=True), compute_uv=False)
    scale = sv[0] if sv[0] > 0 else 1.0
    rank = int((sv / scale > tau).sum())
    dist = lambda a, b: float(np.abs(H[B.index(a)] - H[B.index(b)]).max())
    between = [dist(a, b) for a, b in itertools.combinations(B, 2)]
    med = float(np.median(between)) or 1.0
    pairs = [dict(p, row_gap=dist(p["a"], p["b"]), row_gap_rel=dist(p["a"], p["b"]) / med) for p in I["P1_pairs"]]
    state = None
    if hasattr(sysm, "STATE"):
        beg_lines = {b: lines_of(songs[f"P1_{b}_{E[0]}"])[:4] for b in B}
        st = {b: tuple(sysm.STATE(beg_lines[b])) for b in B}
        groups = {}
        for b in B: groups.setdefault(st[b], []).append(b)
        viol = []
        for g in groups.values():
            for a, b in itertools.combinations(g, 2):
                if dist(a, b) / med > tau: viol.append((a, b, dist(a, b) / med))
        state = {"groups": [g for g in groups.values()], "metamer_violations": viol}
    return {"singular_values_rel": (sv / scale).round(4).tolist(), "rank_at_tau": rank, "pairs": pairs, "state": state}

# ------------------------------------------------------------------------------------------------ P2
def cancellation(V, eps):
    """V: rows (tunes) x cols (rhythms). Single cancellation: an order of two rows (cols) never reverses across cols (rows).
    Double cancellation (Luce and Tukey): for distinct rows i, j, k and cols x, y, z, if V[i,y] >= V[j,x] and
    V[j,z] >= V[k,y] then V[i,z] >= V[k,x]. Differences within eps count as ties (>= holds both ways)."""
    ge = lambda a, b: a >= b - eps
    n, m = V.shape; single_tests = single_fail = 0
    for i, j in itertools.combinations(range(n), 2):
        sg = [np.sign(V[i, x] - V[j, x]) if abs(V[i, x] - V[j, x]) > eps else 0 for x in range(m)]
        single_tests += 1; single_fail += int(1 in sg and -1 in sg)
    for x, y in itertools.combinations(range(m), 2):
        sg = [np.sign(V[i, x] - V[i, y]) if abs(V[i, x] - V[i, y]) > eps else 0 for i in range(n)]
        single_tests += 1; single_fail += int(1 in sg and -1 in sg)
    dc_tests = dc_fail = 0
    for i, j, k in itertools.permutations(range(n), 3):
        for x, y, z in itertools.permutations(range(m), 3):
            if ge(V[i, y], V[j, x]) and ge(V[j, z], V[k, y]):
                dc_tests += 1; dc_fail += int(not ge(V[i, z], V[k, x]))
    return {"single_tests": single_tests, "single_fail": single_fail, "double_tests": dc_tests, "double_fail": dc_fail}

def read_P2(sysm, I, eps_rel):
    S = {s["id"]: s for s in I["P2_crossed"]}
    out = {}
    for name, tunes, rh in (("3x3", ["A1", "A2", "A3"], ["R1", "R2", "R3"]), ("4x4", ["A1", "A2", "A3", "A4"], ["R1", "R2", "R3", "R4"])):
        V = np.array([[sysm.V(S[f"P2_{a}_{r}"]) for r in rh] for a in tunes], float)
        eps = eps_rel * (V.std() if V.std() > 0 else 1.0)
        out[name] = dict(cancellation(V, eps), table=V.round(6).tolist())
    return out

# ------------------------------------------------------------------------------------------------ P3
def read_P3(sysm, I):
    if not hasattr(sysm, "CLOSE"): return None
    songs, G = I["P3_ceiling"], I["P3_generator"]
    table, nq, npos = CE.ceiling_table(songs, G)
    qs = list(CE.questions(songs)); sc = [sysm.CLOSE(s, t) for s, t, _ in qs]
    a = CE.auc(sc, [y for _, _, y in qs]); d = CE.dprime(a)
    se = CE.bootstrap_se(sysm.CLOSE, songs, G)
    M = getattr(sysm, "MEMORY_LINES", 8)
    return {"questions": nq, "phrase_final": npos, "ceiling": table, "system_auc": a, "system_dprime": d, "system_dprime_se": se,
            "memory_declared": M, "eta_at_declared": (d / table[min(M, 8)]["dprime"]) ** 2, "eta_full": (d / table[8]["dprime"]) ** 2}

# ------------------------------------------------------------------------------------------------ P6
def read_P6(sysm, I, eps_rel):
    base = {s["id"]: s for s in I["P2_crossed"] + I["P1_matches"]}
    rows = []
    for s in I["P6_reversal"]:
        b = base[s["meta"]["made_from"]]; rows.append((s["meta"]["change"], sysm.V(b), sysm.V(s)))
    allv = [v for _, v, _ in rows]; spread = float(np.std(allv)) or 1.0
    out = {}
    for ch in sorted({c for c, _, _ in rows}):
        d = [w - v for c, v, w in rows if c == ch]
        out[ch] = {"n": len(d), "moved_share": float(np.mean([abs(x) > eps_rel * spread for x in d])),
                   "reversed_reads_lower_share": float(np.mean([x < -eps_rel * spread for x in d])),
                   "median_abs_change_in_spreads": float(np.median([abs(x) for x in d]) / spread)}
    return out

# ------------------------------------------------------------------------------------------------ beside V (no verdict)
def beside_quantities(sysm):
    """the maintainer's ruling of 25 Dec 15:06 (2): Paid and understood over the whole song, reported beside V and not as
    verdicts, for every object that hands them. Read from what the object hands: route R2 (cost: Paid, L), route R3 (what
    is learned or taught: Learned, S1), and any BESIDE = {name: f(song) -> float} the module declares. Added 25 Dec 18:17,
    before any reading."""
    q = {}
    R = getattr(sysm, "ROUTES", {})
    if "R2" in R: q["R2 (cost)"] = R["R2"]
    if "R3" in R: q["R3 (learned)"] = R["R3"]
    for k, f in sorted(getattr(sysm, "BESIDE", {}).items()): q[f"BESIDE {k}"] = f
    return q

def read_beside(sysm, I, tau, eps_rel):
    """the P1 table, the P2 cancellations and P6 read again with each quantity in V's place; descriptions only"""
    out = {}
    for name, f in beside_quantities(sysm).items():
        shim = type("Beside", (), {"V": staticmethod(lambda s, f=f: float(f(s)))})
        p1 = read_P1(shim, I, tau)
        out[name] = {"P1_rank_at_tau": p1["rank_at_tau"], "P1_pairs_row_gap_rel": {f"{p['a']}/{p['b']}": round(p["row_gap_rel"], 4) for p in p1["pairs"]},
                     "P2": {k: {kk: v[kk] for kk in ("single_fail", "double_fail", "double_tests")} for k, v in read_P2(shim, I, eps_rel).items()},
                     "P6": read_P6(shim, I, eps_rel)}
    return out

def read_all(sysm, I, tau=0.05, eps_rel=0.01):
    return {"P1": read_P1(sysm, I, tau), "P2": read_P2(sysm, I, eps_rel), "P3": read_P3(sysm, I), "P6": read_P6(sysm, I, eps_rel),
            "beside_V_no_verdict": read_beside(sysm, I, tau, eps_rel)}

# ------------------------------------------------------------------------------------------------ self-test (toys only)
class ToyAdditive:
    """sum of a pitch part and a time part: must pass every cancellation by construction (a check of the code)"""
    @staticmethod
    def V(s):
        L = lines_of(s)
        return sum((m % 12) * 0.1 for ln in L for _, m in ln) + sum(math.log(d + 1) for ln in L for d, _ in ln)
class ToyOpenCount:
    """reads only the JOB_B open count after the whole song: its rows must be equal within any equal-state group"""
    @staticmethod
    def STATE(lines):
        o = 0
        for ln in lines: o = 0 if (int(ln[-1][1]) - 60) % 12 == 0 else o + 1
        return (o,)
    @staticmethod
    def V(s): return float(ToyOpenCount.STATE(lines_of(s))[0])
    @staticmethod
    def CLOSE(s, t):     # last ending held only
        L = lines_of(s); return 1.0 if (int(L[t - 1][-1][1]) - 60) % 12 != 0 else 0.0
    MEMORY_LINES = 1

def selftest():
    I = load_instruments()
    r = read_P2(ToyAdditive, I, 1e-9)
    assert r["3x3"]["single_fail"] == 0 and r["3x3"]["double_fail"] == 0, r
    assert r["4x4"]["single_fail"] == 0 and r["4x4"]["double_fail"] == 0, r
    V = np.array([[0, 1, 2], [1, 0, 1], [2, 1, 0]], float)      # a table that breaks single cancellation
    assert cancellation(V, 1e-9)["single_fail"] > 0
    V = np.array([[0, 3, 4], [2, 5, 7], [6, 6.5, 8]], float)   # monotone both ways (single holds), double broken:
    c = cancellation(V, 1e-9)                                   # V[0,1] >= V[1,0], V[1,2] >= V[2,1], yet V[0,2] < V[2,0]
    assert c["single_fail"] == 0 and c["double_fail"] > 0, c
    p1 = read_P1(ToyOpenCount, I, 0.05)
    assert not p1["state"]["metamer_violations"], p1["state"]
    p3 = read_P3(ToyOpenCount, I)
    cs = [p3["ceiling"][M]["dprime"] for M in range(1, 9)]
    assert all(b >= a - 0.05 for a, b in zip(cs, cs[1:])), cs      # more memory never hurts the ideal in expectation; pooled AUC on a sample may dip a little
    assert p3["system_dprime"] <= p3["ceiling"][1]["dprime"] + 2 * p3["system_dprime_se"]
    p6 = read_P6(ToyAdditive, I, 0.01)
    class ToyRoutes:
        V = staticmethod(ToyOpenCount.V)
        ROUTES = {"R2": ToyAdditive.V}
        BESIDE = {"notes": lambda s: float(sum(len(ln) for ln in lines_of(s)))}
    bs = read_beside(ToyRoutes, I, 0.05, 0.01)
    assert set(bs) == {"R2 (cost)", "BESIDE notes"} and bs["R2 (cost)"]["P2"] == {k: {kk: r[k][kk] for kk in ("single_fail", "double_fail", "double_tests")} for k in r}, bs
    print("selftest passed (toy measures only; no candidate system read)")
    print("  P2 toy additive:", {k: {kk: v[kk] for kk in ("single_fail", "double_fail", "double_tests")} for k, v in r.items()})
    print("  double-cancellation code on a built 3 x 3:", c)
    print("  P1 toy open count: rank", p1["rank_at_tau"], "groups", p1["state"]["groups"])
    print("  P3 ceiling d' by memory span 1..8:", [round(x, 3) for x in cs], f"({p3['questions']} questions, {p3['phrase_final']} phrase-final)")
    print("  P3 toy (last ending only): d'", round(p3["system_dprime"], 3), "+-", round(p3["system_dprime_se"], 3), "eta at M=1", round(p3["eta_at_declared"], 3))
    print("  P6 toy additive:", p6)
    print("  beside V (toy R2 = the additive toy; toy BESIDE = note count): P2", {k: v["P2"] for k, v in bs.items()})

if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]: selftest(); sys.exit()
    mod, name = sys.argv[1], sys.argv[2]
    exp = os.path.join(HERE, f"EXPECTATIONS_{name}.md")
    expectations_ok(exp)
    guard([exp, mod, os.path.abspath(__file__), os.path.join(HERE, "ceiling.py"), os.path.join(HERE, "instruments.json")])
    spec = importlib.util.spec_from_file_location("sysm", mod); sysm = importlib.util.module_from_spec(spec); spec.loader.exec_module(sysm)
    res = read_all(sysm, load_instruments())
    out = os.path.join(HERE, f"READ_{name}.json"); json.dump(res, open(out, "w"), indent=1, default=float)
    print("written", out)
