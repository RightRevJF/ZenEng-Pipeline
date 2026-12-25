"""Read P4 (frozen constants) and P5 (two routes) on the listeners of the 27th. Judging research, 25 Dec 2026.
WRITTEN 25 DEC, NOT RUN ON ANY WINDOW'S SYSTEM. Verdict rules: ../P_join_interface/INTERFACE.md section 3 and RULES.md here.

    python3 read_join.py --selftest                                   # toy measures only, no window's system
    python3 read_join.py formulas=path/mod.py test_songs=path/mod.py research_vectors=path/mod.py [joined=path/mod.py]

A module supplies (beside V, STATE, CLOSE and MEMORY_LINES for read_instruments.py):
    CONSTANTS = {name: [value, source] or [value, source, shared_as]}   must equal ../P_proof_instruments/CONSTANTS_<name>.json
    ROUTES    = {"R1".."R4": f(song) -> float,  "R5": f(song) -> pitch class 0..11,
                 "R6": f(song) -> sorted list of 0-based note indices (in adapters.stream order) on which a line ends}
    ROUTE_UNITS (optional) = {"R4": "as is" | "per second" | "per note"}, declared in the EXPECTATIONS file before reading
Songs are handed only through ../P_join_interface/adapters.py; a route reads the record only by those functions.
"""
import sys, os, json, hashlib, subprocess, importlib.util, itertools, statistics
HERE = os.path.dirname(os.path.abspath(__file__))
PI = os.path.join(HERE, "..", "P_proof_instruments"); JI = os.path.join(HERE, "..", "P_join_interface")
sys.path.insert(0, JI); sys.path.insert(0, PI)
import adapters as AD

NUMBER, CATEGORY = ("R1", "R2", "R3", "R4"), ("R5", "R6")
TAU_MIN, AGREE_MIN, MOVE_SD = 0.8, 0.9, 0.1

def _load_checked(path, shafile):
    txt = open(path).read(); want = open(shafile).read().split()[0]
    if hashlib.sha256(txt.encode()).hexdigest() != want: sys.exit(f"{os.path.basename(path)}: sha256 differs: refused")
    return json.loads(txt)
def songs():
    I = _load_checked(os.path.join(PI, "instruments.json"), os.path.join(PI, "INSTRUMENTS_SHA256"))
    P = _load_checked(os.path.join(HERE, "parting.json"), os.path.join(HERE, "PARTING_SHA256"))
    return I["P1_matches"] + I["P2_crossed"], P

def kendall_tau_b(x, y):
    n = len(x); c = d = tx = ty = 0
    for i, j in itertools.combinations(range(n), 2):
        a, b = x[i] - x[j], y[i] - y[j]
        if a == 0 and b == 0: continue
        if a == 0: tx += 1
        elif b == 0: ty += 1
        elif (a > 0) == (b > 0): c += 1
        else: d += 1
    den = ((c + d + tx) * (c + d + ty)) ** 0.5
    return None if den == 0 else (c - d) / den

def units(m, r, s, v):
    u = getattr(m, "ROUTE_UNITS", {}).get(r, "as is")
    if u == "per second": return v / sum(d for _, d, _ in AD.stream(s))
    if u == "per note": return v / len(AD.stream(s))
    return v

def told_ends(s):
    out, i = [], -1
    for n in AD.lines_told(s): i += n; out.append(i)
    return out

# ------------------------------------------------------------------------------------------------ P4
def p4_constants(name, m):
    f = os.path.join(PI, f"CONSTANTS_{name}.json")
    if not os.path.exists(f): return {"forbidden": True, "why": "no committed constants file"}
    want = json.load(open(f)); got = json.loads(json.dumps(getattr(m, "CONSTANTS", {})))
    diff = sorted(k for k in set(want) | set(got) if want.get(k) != got.get(k))
    return {"forbidden": bool(diff), "differ": diff}
def fingerprint(m, S, P):
    h = hashlib.sha256()
    for s in S + P["songs"]:
        h.update(repr(m.V(s) if hasattr(m, "V") else None).encode())
        for r in sorted(getattr(m, "ROUTES", {})): h.update(repr(m.ROUTES[r](s)).encode())
    return h.hexdigest()
def p4_determinism(spec):
    runs = [subprocess.run([sys.executable, os.path.abspath(__file__), "--fingerprint", spec], capture_output=True, text=True)
            for _ in range(2)]
    fp = [r.stdout.strip() for r in runs]
    return {"forbidden": fp[0] != fp[1] or not fp[0], "runs": fp, "stderr": [r.stderr[-300:] for r in runs if r.returncode]}
def p4_shared(mods):
    shared = {}
    for name, m in mods.items():
        for k, v in getattr(m, "CONSTANTS", {}).items():
            if len(v) > 2: shared.setdefault(v[2], []).append((name, k, v[0]))
    bad = {s: e for s, e in shared.items() if len({json.dumps(x[2]) for x in e}) > 1}
    return {"forbidden": bool(bad), "shared": shared, "two_values": bad}

# ------------------------------------------------------------------------------------------------ P5
def contrasts(fa, fb, P, fam):
    by = {}
    for s in P["songs"]:
        if s["meta"]["family"] != fam: continue
        lv = "/".join(str(s["meta"][k]) for k in (("sign", "lines") if fam == "SIGNS" else ("level",)))
        by[(lv, s["meta"]["seed"])] = s
    fam_songs = list(by.values()); out = []
    va = {id(s): fa(s) for s in fam_songs}; vb = {id(s): fb(s) for s in fam_songs}
    sda = statistics.pstdev(va.values()) or 1.0; sdb = statistics.pstdev(vb.values()) or 1.0
    seeds = sorted({k for _, k in by})
    for lev, base in P["contrasts"][fam]:
        ma = statistics.median((va[id(by[(lev, k)])] - va[id(by[(base, k)])]) / sda for k in seeds)
        mb = statistics.median((vb[id(by[(lev, k)])] - vb[id(by[(base, k)])]) / sdb for k in seeds)
        mv = lambda x: 0 if abs(x) <= MOVE_SD else (1 if x > 0 else -1)
        out.append({"family": fam, "contrast": f"{lev} against {base}", "median_sd_a": round(ma, 4), "median_sd_b": round(mb, 4),
                    "agree": mv(ma) == mv(mb)})
    return out

def p5_pair(r, na, ma, nb, mb, S, P):
    fa = lambda s: units(ma, r, s, ma.ROUTES[r](s)); fb = lambda s: units(mb, r, s, mb.ROUTES[r](s))
    res = {"route": r, "a": na, "b": nb}
    if r in NUMBER:
        xa, xb = [fa(s) for s in S], [fb(s) for s in S]
        t = kendall_tau_b(xa, xb)
        ca, cb = len(set(xa)) == 1, len(set(xb)) == 1
        res["tau_b_instruments"] = t; res["constant"] = [ca, cb]
        res["instruments_forbidden"] = (not (ca and cb)) and (t is None or t < TAU_MIN)
        res["contrasts"] = [c for fam in P["route_families"][r] for c in contrasts(fa, fb, P, fam)]
        res["parting_forbidden"] = not all(c["agree"] for c in res["contrasts"])
    elif r == "R5":
        fams = P["route_families"][r]; pr = [s for s in P["songs"] if s["meta"]["family"] in fams]
        res["agree_instruments"] = statistics.mean(int(fa(s)) % 12 == int(fb(s)) % 12 for s in S)
        res["agree_parting"] = statistics.mean(int(fa(s)) % 12 == int(fb(s)) % 12 for s in pr)
        res["instruments_forbidden"] = res["agree_instruments"] < AGREE_MIN; res["parting_forbidden"] = res["agree_parting"] < AGREE_MIN
    else:   # R6: pooled share of line ends marked by either that both mark
        def share(group):
            both = either = 0
            for s in group:
                A, B = set(fa(s)), set(fb(s)); both += len(A & B); either += len(A | B)
            return both / either if either else 1.0
        fams = P["route_families"][r]; pr = [s for s in P["songs"] if s["meta"]["family"] in fams]
        res["agree_instruments"] = share(S); res["agree_parting"] = share(pr)
        res["instruments_forbidden"] = res["agree_instruments"] < AGREE_MIN; res["parting_forbidden"] = res["agree_parting"] < AGREE_MIN
        res["against_told_a"] = statistics.mean(len(set(fa(s)) & set(told_ends(s))) / len(told_ends(s)) for s in S + pr)
        res["against_told_b"] = statistics.mean(len(set(fb(s)) & set(told_ends(s))) / len(told_ends(s)) for s in S + pr)
    return res

def p6_reversed(m, P):
    """P6 on the RETURN and ENDSIGN songs' reversed copies, read exactly as ../P_proof_instruments RULES.md reads P6"""
    if not hasattr(m, "V"): return None
    base = {s["id"]: s for s in P["songs"]}; rows = []
    for s in P["songs"]:
        if s["meta"]["family"] == "REVERSED": rows.append((s["meta"]["change"], m.V(base[s["meta"]["made_from"]]), m.V(s)))
    spread = statistics.pstdev([v for _, v, _ in rows]) or 1.0; out = {}
    for ch in sorted({c for c, _, _ in rows}):
        d = [w - v for c, v, w in rows if c == ch]
        out[ch] = {"n": len(d), "moved_share": statistics.mean(abs(x) > 0.01 * spread for x in d),
                   "reversed_reads_lower_share": statistics.mean(x < -0.01 * spread for x in d)}
    return out

def finder_report(m, P):
    """reported, not a verdict: the share of told line ends a module's R6 marks, and of its marks that are told ends,
    by how the ENDSIGN songs sign their ends and by RETURN level"""
    if "R6" not in getattr(m, "ROUTES", {}): return None
    out = {}
    for s in P["songs"]:
        if s["meta"]["family"] not in ("ENDSIGN", "RETURN"): continue
        k = s["meta"]["family"] + "/" + str(s["meta"]["level"]); t = set(told_ends(s)); f = set(m.ROUTES["R6"](s))
        a = out.setdefault(k, [0, 0, 0]); a[0] += len(t & f); a[1] += len(t); a[2] += len(f)
    return {k: {"told_found": round(a / b, 3), "marks_that_are_told": round(a / c, 3) if c else None} for k, (a, b, c) in sorted(out.items())}

def conformed(name, path):
    f = os.path.join(PI, f"CONFORMS_{name}.txt")
    if not os.path.exists(f): return False
    want = hashlib.sha256(open(path, "rb").read()).hexdigest()
    return open(f).read().split()[:2] == [want, "conforms"]

def read_p5(mods, S, P):
    out = []
    for r in NUMBER + CATEGORY:
        have = [(n, m) for n, m in mods.items() if r in getattr(m, "ROUTES", {})]
        for (na, ma), (nb, mb) in itertools.combinations(have, 2): out.append(p5_pair(r, na, ma, nb, mb, S, P))
    return out

# ------------------------------------------------------------------------------------------------ loading and the guard
def load(path, nm):
    spec = importlib.util.spec_from_file_location(nm, path); m = importlib.util.module_from_spec(spec)
    sys.path.insert(0, os.path.dirname(os.path.abspath(path))); spec.loader.exec_module(m); return m
def git(*a): return subprocess.run(["git", *a], cwd=HERE, capture_output=True, text=True).stdout.strip()
def guard(paths):
    for p in paths:
        if not git("ls-files", "--", p): sys.exit(f"guard: {p} is not committed: refused")
        if git("status", "--porcelain", "--", p): sys.exit(f"guard: {p} is modified: refused")
    git("fetch", "origin", "judging-research")
    if subprocess.run(["git", "merge-base", "--is-ancestor", git("rev-parse", "HEAD"), "origin/judging-research"], cwd=HERE).returncode:
        sys.exit("guard: HEAD is not pushed to origin/judging-research: refused")

# ------------------------------------------------------------------------------------------------ self-test (toys only)
def _distinct_lines(s, key): return len({key(n) for n, _ in AD.sound(s)})
def _pitches(s): return len({c for n, _ in AD.sound(s) for _, c in n})
def _ivs(n): return tuple(b[1] - a[1] for a, b in zip(n, n[1:]))
class ToyPitch:      # a cost that is new pitches plus new lines by their pitches; no window's quantity
    CONSTANTS = {"slots": [4, "toy", "slot count"]}
    ROUTES = {"R2": lambda s: _pitches(s) + 7 * _distinct_lines(s, lambda n: tuple(c for _, c in n)),
              "R4": lambda s: sum(d for _, d, _ in AD.stream(s)),           # a held total in seconds
              "R6": lambda s: told_ends(s)}
class ToyPitchAgain:   # the same quantity rescaled: must agree everywhere
    CONSTANTS = {"slots": [4, "toy", "slot count"]}
    ROUTES = {"R2": lambda s: 2 * ToyPitch.ROUTES["R2"](s) + 1, "R4": lambda s: 3 * ToyPitch.ROUTES["R4"](s),
              "R6": lambda s: told_ends(s)}
class ToyInterval:   # a cost by intervals (transposition-blind), a held total in notes; ends at every long note
    CONSTANTS = {"slots": [5, "toy", "slot count"]}
    ROUTES = {"R2": lambda s: 7 * _distinct_lines(s, _ivs) + len({i for n, _ in AD.sound(s) for i in _ivs(n)}),
              "R4": lambda s: float(len(AD.stream(s))),
              "R6": lambda s: [i for i, (_, d, _) in enumerate(AD.stream(s)) if d >= 1.3 * min(x for _, x, _ in AD.stream(s))]}

def selftest():
    S, P = songs()
    a = p5_pair("R2", "pitch", ToyPitch, "again", ToyPitchAgain, S, P)
    assert a["tau_b_instruments"] > 0.99 and not a["parting_forbidden"], a
    b = p5_pair("R2", "pitch", ToyPitch, "interval", ToyInterval, S, P)
    mv = {c["contrast"]: c for c in b["contrasts"]}
    assert not mv["chromatic against fresh"]["agree"] and b["parting_forbidden"], mv   # the MOVE family parts them
    c = p5_pair("R4", "pitch", ToyPitch, "interval", ToyInterval, S, P)
    tm = {x["contrast"]: x for x in c["contrasts"] if x["family"] == "TEMPO"}
    assert not tm["60 against 90"]["agree"], tm                                         # seconds against counts: TEMPO parts them
    d = p5_pair("R6", "pitch", ToyPitch, "interval", ToyInterval, S, P)
    sh = p4_shared({"pitch": ToyPitch, "interval": ToyInterval}); assert sh["forbidden"]
    print("selftest passed (toy measures only; no window's system read)")
    print("  R2 toy pitch-cost against itself rescaled: tau_b", round(a["tau_b_instruments"], 3), "parting forbidden:", a["parting_forbidden"])
    print("  R2 toy pitch-cost against toy interval-cost: tau_b on the 160 instrument songs", round(b["tau_b_instruments"], 3),
          "| forbidden there:", b["instruments_forbidden"], "| parting forbidden:", b["parting_forbidden"])
    for x in b["contrasts"]: print("     ", x)
    print("  R4 toy seconds against toy note count: tau_b", c["tau_b_instruments"], "| parting:", [(x["contrast"], x["agree"]) for x in c["contrasts"]])
    print("  R6 told ends against ends at long notes: agreement on the instruments", round(d["agree_instruments"], 3),
          "parting", round(d["agree_parting"], 3), "| against told", round(d["against_told_b"], 3))
    print("  P4 shared constant 'slot count' at 4 and 5:", sh["two_values"])
    fr = finder_report(ToyInterval, P)
    print("  finder report, toy 'an end at every long note':", {k: v["told_found"] for k, v in fr.items()})
    assert fr["ENDSIGN/long"]["told_found"] == 1.0 and fr["ENDSIGN/none"]["told_found"] == 0.0
    class ToyV:
        V = staticmethod(lambda s: ToyPitch.ROUTES["R2"](s))
    p6 = p6_reversed(ToyV, P); print("  P6 on the reversed RETURN and ENDSIGN copies, toy pitch cost:", p6)

if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]: selftest(); sys.exit()
    if sys.argv[1:2] == ["--fingerprint"]:
        n, p = sys.argv[2].split("=", 1); S, P = songs(); print(fingerprint(load(p, n), S, P)); sys.exit()
    specs = dict(a.split("=", 1) for a in sys.argv[1:])
    paths = [os.path.abspath(__file__), os.path.join(HERE, "parting.json"), os.path.join(JI, "adapters.py")]
    for n, p in specs.items():
        exp = os.path.join(PI, f"EXPECTATIONS_{n}.md")
        if not os.path.exists(exp) or "BLANK" in "\n".join(open(exp).read().split("\n")[1:]): sys.exit(f"guard: {exp} missing or has BLANK: refused")
        if not conformed(n, p): sys.exit(f"guard: {n} has not passed conform.py at this module's sha256: refused")
        paths += [exp, os.path.join(PI, f"CONSTANTS_{n}.json"), os.path.join(PI, f"CONFORMS_{n}.txt"), p]
    guard(paths)
    mods = {n: load(p, n) for n, p in specs.items()}; S, P = songs()
    res = {"P4": {n: {"constants": p4_constants(n, m), "determinism": p4_determinism(f"{n}={specs[n]}")} for n, m in mods.items()},
           "P4_shared": p4_shared(mods), "P5": read_p5(mods, S, P),
           "P6_returns_and_endsigns": {n: p6_reversed(m, P) for n, m in mods.items()},
           "finder_report": {n: finder_report(m, P) for n, m in mods.items()}}
    out = os.path.join(HERE, "READ_join_" + "_".join(sorted(specs)) + ".json"); json.dump(res, open(out, "w"), indent=1, default=str)
    print("written", out)
