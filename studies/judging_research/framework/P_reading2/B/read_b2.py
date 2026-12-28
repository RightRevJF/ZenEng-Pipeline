"""Judging research, 28 Dec 2026, the 10:17 pass: the second reading, part B2 (P1 with teeth), exactly as RULES_B2.md says.
Run once:  python3 read_b2.py   (from this folder). The guard refuses unless RULES_B2.md, this file, build_b2.py,
BUILD_B2.txt and records_b2.json are committed, unmodified and pushed to origin/judging-research, records_b2.json has the
sha256 named in RULES_B2.md, and the objects are at their pins. No object is given a record's meta.
Progress is kept outside the repository (PROG); a record already in it is not read again. Writes READ_B2.json, READ_B2.txt."""
import io, contextlib, sys, os, json, hashlib, subprocess, math, random, time
import multiprocessing as mp
HERE = os.path.dirname(os.path.abspath(__file__)); RV = "/home/claude/rv/ideas"
NR = "/home/claude/lv8/studies/math_checks_test_songs/ideas"
PIN_RV, PIN_LV8 = "df8f81bc", "2dc90239"
REC_SHA = "3927fc5347e972c457e383f87530c5dbe6df5e1cbe33eb3b92b8abb9f15399f1"
MINE = ["RULES_B2.md", "read_b2.py", "build_b2.py", "BUILD_B2.txt", "records_b2.json"]
PROG = "/home/claude/b2_progress.jsonl"
def sh(cmd, cwd): return subprocess.run(cmd, cwd=cwd, shell=True, capture_output=True, text=True).stdout.strip()
def guard():
    for f in MINE:
        assert sh(f"git status --porcelain -- {f}", HERE) == "", f"guard: {f} is modified or not committed"
        assert sh(f"git log -1 --format=%h -- {f}", HERE) != "", f"guard: {f} is not committed"
    sh("git fetch -q origin judging-research", HERE)
    head = sh("git rev-parse HEAD", HERE)
    assert sh(f"git merge-base --is-ancestor {head} origin/judging-research && echo yes", HERE) == "yes", "guard: not pushed"
    assert sh("git rev-parse --short=8 HEAD", RV) == PIN_RV, "guard: research-vectors not at pin"
    assert sh("git rev-parse --short=8 HEAD", NR) == PIN_LV8, "guard: luthier-v8-stage1 not at pin"
    assert sh("git status --porcelain", RV) == "" and sh("git status --porcelain", NR) == "", "guard: object worktree dirty"
    assert hashlib.sha256(open(os.path.join(HERE, "records_b2.json"), "rb").read()).hexdigest() == REC_SHA, "guard: records differ"
    return head
LIMIT_BYTES, LIMIT_S = 3_500_000_000, 900
sys.path.insert(0, RV)
with contextlib.redirect_stdout(io.StringIO()):
    import tank_listener as T       # imported once in the parent, so each forked worker has it (speed only; RUNS_B2.md)
def one(item, q):
    import resource, signal
    resource.setrlimit(resource.RLIMIT_AS, (LIMIT_BYTES, LIMIT_BYTES))
    key, notes = item; notes = [tuple(x) for x in notes]
    def late(*a): raise TimeoutError()
    signal.signal(signal.SIGALRM, late); signal.alarm(LIMIT_S)
    try:
        t0 = time.time(); r = T.listen(notes, 0.3, pipe=False)
        out = dict(key=key, bits=r["bits"], lines=list(r["lines"]), most=r["most"], forced=r["forced"], secs=round(time.time() - t0, 2))
    except (MemoryError, TimeoutError) as e: out = dict(key=key, not_read=type(e).__name__)
    finally: signal.alarm(0)
    q.put(out)
def read_all(R, order):
    done = {}
    if os.path.exists(PROG):
        for ln in open(PROG): x = json.loads(ln); done[x["key"]] = x
    todo = [k for k in order if k not in done]; ctx = mp.get_context("fork"); q = ctx.Queue(); running = {}
    while todo or running:
        while todo and len(running) < 2:
            k = todo.pop(0); p = ctx.Process(target=one, args=((k, R[k]["notes"]), q)); p.start(); running[k] = (p, time.time())
        try:
            x = q.get(timeout=5); done[x["key"]] = x; open(PROG, "a").write(json.dumps(x) + "\n")
            p, _ = running.pop(x["key"]); p.join()
        except Exception:
            for k, (p, t0) in list(running.items()):
                if not p.is_alive() and k not in done:       # killed from outside (the sandbox): not read
                    x = dict(key=k, not_read="killed"); done[k] = x; open(PROG, "a").write(json.dumps(x) + "\n"); running.pop(k)
                elif time.time() - t0 > LIMIT_S + 60:
                    p.kill(); x = dict(key=k, not_read="hung"); done[k] = x; open(PROG, "a").write(json.dumps(x) + "\n"); running.pop(k)
    return done
def boot_se(items, fn, seed=4444, B=2000):
    """items: dict pool -> list of values; SE of fn(mean over all items) by resampling pool lines"""
    br = random.Random(seed); keys = sorted(items); vals = []
    for _ in range(B):
        xs = [v for k in (br.choice(keys) for _ in keys) for v in items[k]]
        vals.append(sum(xs) / len(xs))
    m = sum(vals) / B; return math.sqrt(sum((v - m) ** 2 for v in vals) / (B - 1))
def need_check(R):
    """need_reference.price unchanged, at the line level on the F records' own lines (a line named by its notes), S = 0"""
    sys.path.insert(0, NR)
    import need_reference as NRF
    out = {}
    for form in ("as_it_was", "moved", "changed_early", "changed_late", "decoy"):
        row = []
        for k in range(1, 9):
            gs = []
            for p in range(12):
                def stream(key):
                    nts = R[key]["notes"]; return [tuple(map(tuple, nts[i:i + 7])) for i in range(0, len(nts), 7)]
                sf, sc = stream("F_p%02d_k%d_%s" % (p, k, form)), stream("F_p%02d_k%d_control" % (p, k))
                gs.append((NRF.price(sc, k) - NRF.price(sf, k),
                           sum(NRF.price(sc, t) for t in range(1, len(sc))) - sum(NRF.price(sf, t) for t in range(1, len(sf)))))
            row.append([round(sum(x[0] for x in gs) / len(gs), 3), round(sum(x[1] for x in gs) / len(gs), 3)])
        out[form] = row   # per k: [gain on the returned line itself, gain on the whole record]
    return out
def main():
    head = guard()
    R = json.load(open(os.path.join(HERE, "records_b2.json")))
    order = sorted(k for k in R if R[k]["part"] == "S") + sorted(k for k in R if R[k]["part"] != "S")
    done = read_all(R, [k for k in order if R[k]["part"] == "S"])          # S first, wholly, before any other record
    done = read_all(R, order)
    nr = {part: sum(1 for k in R if R[k]["part"] == part and "not_read" in done[k]) for part in ("S", "T", "F", "P")}
    tot = {part: sum(1 for k in R if R[k]["part"] == part) for part in ("S", "T", "F", "P")}
    counted = {part: nr[part] <= 0.10 * tot[part] for part in tot}
    bits = {k: done[k].get("bits") for k in R}
    exact = {part: sum(1 for k in R if R[k]["part"] == part and done[k].get("lines") == [7 * i + 6 for i in range(len(R[k]["notes"]) // 7)]) for part in tot}
    z = 2.61; TAU = 1.0; rows = []; rep = {}
    def band(name, items, lo, hi, kind="band"):
        xs = [v for vs in items.values() for v in vs]
        if not xs: rows.append(dict(row=name, read=None, verdict="not read")); return
        m = sum(xs) / len(xs); se = boot_se(items, None)
        if kind == "band": ok = lo - z * se <= m <= hi + z * se
        elif kind == "max": ok = m <= hi + z * se
        elif kind == "below0": ok = m < z * se
        elif kind == "above0": ok = m > -z * se
        rows.append(dict(row=name, mean=round(m, 3), se=round(se, 3), n=len(xs), lo=lo, hi=hi, kind=kind, verdict="holds" if ok else "FORBIDDEN", weak=se > 1.0))
    # ---------- T ----------
    import numpy as np
    begs = sorted({R[k]["meta"]["beg"] for k in R if R[k]["part"] == "T"}); ends = sorted({R[k]["meta"]["end"] for k in R if R[k]["part"] == "T"})
    tk = {(R[k]["meta"]["beg"], R[k]["meta"]["end"]): k for k in R if R[k]["part"] == "T"}
    if counted["T"] and all(bits[tk[b, e]] is not None for b in begs for e in ends):
        V = np.array([[bits[tk[b, e]] for e in ends] for b in begs])
        inc = np.array([[1.0 if R[tk[b, e]]["meta"]["n_held"] > 0 else 0.0 for e in ends] for b in begs])
        C = V - V.mean(1, keepdims=True) - V.mean(0, keepdims=True) + V.mean()
        I = inc - inc.mean(1, keepdims=True) - inc.mean(0, keepdims=True) + inc.mean()
        corr = float(np.corrcoef(C.ravel(), -I.ravel())[0, 1]); sv = np.linalg.svd(C, compute_uv=False); rank = int((sv > .05 * sv[0]).sum())
        rows.append(dict(row="1. T interaction", corr=round(corr, 3), verdict="holds" if corr >= 0.9 else "FORBIDDEN"))
        rows.append(dict(row="2. T rank", rank=rank, sv=[round(float(x / sv[0]), 3) for x in sv], verdict="holds" if rank <= 4 else "FORBIDDEN"))
    else:
        rows.append(dict(row="1. T interaction", verdict="not counted (not read)")); rows.append(dict(row="2. T rank", verdict="not counted (not read)"))
    # ---------- F ----------
    S = {p: (bits["S_p%02d_f1p" % p] - bits["S_p%02d_f1" % p]) if bits["S_p%02d_f1p" % p] is not None and bits["S_p%02d_f1" % p] is not None else None for p in range(12)}
    def g(p, k, form):
        a, b = bits["F_p%02d_k%d_control" % (p, k)], bits["F_p%02d_k%d_%s" % (p, k, form)]
        return None if a is None or b is None else a - b
    def items(fn, ks=range(1, 9)):
        out = {}
        for p in range(12):
            vs = [fn(p, k) for k in ks]; vs = [v for v in vs if v is not None]
            if vs: out[p] = vs
        return out
    G = {form: [[g(p, k, form) for k in range(1, 9)] for p in range(12)] for form in ("as_it_was", "moved", "changed_early", "changed_late", "decoy")}
    rep["S"] = {p: (round(S[p], 3) if S[p] is not None else None) for p in range(12)}
    rep["gain_by_form_and_k"] = {f: [round(sum(G[f][p][k] for p in range(12) if G[f][p][k] is not None) / max(1, sum(1 for p in range(12) if G[f][p][k] is not None)), 3) for k in range(8)] for f in G}
    def sub(x, y): return None if x is None or y is None else x - y
    if counted["F"] and counted["S"]:
        band("3. As it was (gain - S)", items(lambda p, k: sub(g(p, k, "as_it_was"), S[p])), -2.5, -0.5)
        band("4. Moved (as it was - moved)", items(lambda p, k: sub(g(p, k, "as_it_was"), g(p, k, "moved"))), 1.0, 3.3)
        band("5. Changed late (gain - S)", items(lambda p, k: sub(g(p, k, "changed_late"), S[p])), -16, -8)
        band("6. Changed early (early - late)", items(lambda p, k: sub(g(p, k, "changed_early"), g(p, k, "changed_late"))), -1, 1)
        band("7. Decoy (gain)", items(lambda p, k: g(p, k, "decoy")), None, TAU, "max")
        band("8. The limit (gain k=1 - gain k=8)", items(lambda p, k: sub(g(p, 1, "as_it_was"), g(p, 8, "as_it_was")), ks=[1]), None, 1.0, "max")
    else:
        for r in ("3", "4", "5", "6", "7", "8"): rows.append(dict(row=r, verdict="not counted (not read)"))
    # ---------- P ----------
    def gp(p, d, form):
        a, b = bits["P_p%02d_d%d_control" % (p, d)], bits["P_p%02d_d%d_%s" % (p, d, form)]
        return None if a is None or b is None else a - b
    def pitems(fn):
        out = {}
        for p in range(12):
            vs = [fn(p, d) for d in (1, 4)]; vs = [v for v in vs if v is not None]
            if vs: out[p] = vs
        return out
    def mean4(p, d):
        vs = [gp(p, d, "unheld_%s%d" % (o, k)) for o in "OE" for k in (3, 4)]
        return None if None in vs else sum(vs) / 4
    rep["pair_gains"] = {f: round(sum(v for p in range(12) for d in (1, 4) for v in [gp(p, d, f)] if v is not None) / 24, 3) for f in
                         ["held_O3", "held_E3", "held_O4", "held_E4", "unheld_O3", "unheld_E3", "unheld_O4", "unheld_E4"]}
    if counted["P"]:
        band("9. Pair, delta_3 (below 0; seen)", pitems(lambda p, d: sub(gp(p, d, "held_O3"), gp(p, d, "held_E3"))), None, None, "below0")
        band("10. Pair, delta_4 (above 0; seen)", pitems(lambda p, d: sub(gp(p, d, "held_O4"), gp(p, d, "held_E4"))), None, None, "above0")
        band("11. Incidence control (unheld gain)", pitems(mean4), None, TAU, "max")
    else:
        for r in ("9", "10", "11"): rows.append(dict(row=r, verdict="not counted (not read)"))
    rep["need_build_check"] = need_check(R)
    rep["not_read"] = nr; rep["exact_lines"] = exact; rep["totals"] = tot
    rep["most_max"] = max(done[k].get("most", 0) for k in R); rep["forced_records"] = sum(1 for k in R if done[k].get("forced", 0))
    out = dict(head=head, rows=rows, reported=rep)
    json.dump(dict(out, per_record=done), open(os.path.join(HERE, "READ_B2.json"), "w"), indent=0, sort_keys=True)
    L = ["Part B2, read at judging-research %s" % head[:8], ""]
    for r in rows: L.append(json.dumps(r))
    L.append(""); L.append("reported: " + json.dumps(rep, indent=1))
    open(os.path.join(HERE, "READ_B2.txt"), "w").write("\n".join(L) + "\n"); print("\n".join(L))
if __name__ == "__main__": main()
