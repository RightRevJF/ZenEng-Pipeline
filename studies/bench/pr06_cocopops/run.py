"""PR06 away from home (PREDICTION.md): the maintainer's fl.py on test songs' CoCoPops records, with test songs' own p06_refrain_low (a middle
chorus down a minor third) and p_transpose (the whole song up a tone, P02_ctrl_transpose) made in memory; and, reported only, the bench's B3
slope with the page's controls (loudness and place in the song) at both tau.
The guard runs first and refuses, before any record is read by PR06, unless PREDICTION.md, this file and ../pr06.py are committed, unmodified
and pushed on judging-research, and the worktree's fl.py, probes.py, degrade.py, oh_measures.py and cocopops_to_record.py are the blobs named.
--dry reads nothing by PR06 and no rating: it counts records, probes and controls made (coverage only).
Usage: python3 run.py [--dry]   (expects /home/claude/lv8 = origin/luthier-v8-stage1 at 803a4bb6 and the CoCoPops clone at /home/claude/corp)."""
import os, sys, json, copy, glob, math, random, subprocess, collections, importlib.util
import numpy as np
from scipy import stats
from scipy.stats import binom
HERE = os.path.dirname(os.path.abspath(__file__)); BENCH = os.path.dirname(HERE); JR = os.path.join(os.path.dirname(BENCH), "judging_research")
sys.path[:0] = [BENCH, os.path.join(JR, "run12", "experiments")]
import common12 as C12
LV8 = "/home/claude/lv8"; FW = os.path.join(LV8, "studies/framework"); DATA = "/home/claude/corp/CoCoPops/Billboard/Data"
BLOBS = {os.path.join(LV8, "studies/information/PR06/fl.py"): "e82231c82384b7eaf4f0c8b71322fc8a0ae826c9",
         os.path.join(FW, "probes/probes.py"): "6e9cbe652186aac8a418a8aad35ebfa74b4e9e65",
         os.path.join(FW, "degrade.py"): "e46fc2f37f287bdc70b4ad45d413cb66e967d338",
         os.path.join(FW, "order_harmony/oh_measures.py"): "cf55fd6215a91871625c532f13a1599d32d23833",
         os.path.join(FW, "cocopops_to_record.py"): "fc8b4c5027bc1d2a79a1d880e833f036be15a469"}
DRY = "--dry" in sys.argv
if not DRY:
    for p in (os.path.join(HERE, "PREDICTION.md"), os.path.join(HERE, "run.py"), os.path.join(BENCH, "pr06.py")):
        if not C12._pushed_clean(p): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed: no record read")
for p, b in BLOBS.items():
    got = subprocess.run(["git", "hash-object", p], capture_output=True, text=True).stdout.strip()
    if got != b: raise SystemExit(f"REFUSED: {p} blob {got} is not {b}")
sys.path[:0] = [os.path.join(FW, "order_harmony"), FW, os.path.join(FW, "probes")]
import degrade as D, probes as P, cocopops_to_record as CC
import pr06
F = pr06.F
_spec = importlib.util.spec_from_file_location("j6run", os.path.join(JR, "framework", "J6_moments", "run.py"))
J6 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(J6)          # J6's own --dry replaces ratings with noise

ALPHA = 0.05; EPS = 1e-12; CTRL_TOL = 0.01; DELTA = 1.0; DEFF = 3.0; EFFECT = 0.05


def made(r, fn, allowed, probe):
    Dm = copy.deepcopy(r); V = D.Rec(Dm, r["key"]["key"], r["key"]["turns"]); n, notes = fn(V, 1, None)
    ch = json.dumps(r, sort_keys=True) != json.dumps(Dm, sort_keys=True)
    bad = P.check(r, Dm, allowed, probe) if ch else ["unchanged"]
    return (Dm if n and ch and not bad else None), (notes if n else notes) + ([f"CHECK: {bad}"] if bad and ch else [])


def read(r, tau):
    turns = {int(b): k for b, k in (r["key"].get("turns") or {}).items()} or None          # RUNS.md: the record's own key (FL never reads it)
    Fl = F.felt(r, r["key"]["key"], turns, tau); return F.cost(Fl, DELTA), Fl


def floor(pairs):
    per = collections.defaultdict(list); ties = wrong = left = 0
    for p in pairs:
        a, b = p["orig"], p["copy"]
        if a is None or b is None: left += 1; continue
        ok = b - a > EPS; t = abs(b - a) <= EPS
        per[p["song"]].append(ok); ties += t; wrong += (not ok and not t)
    N = len(per); tells = sum(1 for v in per.values() if sum(v) > len(v) / 2)
    allr = [x for v in per.values() for x in v]; n = len(allr); right = sum(allr); share = right / n if n else None
    kc = next((k for k in range(N + 1) if binom.sf(k - 1, N, 0.5) <= ALPHA), None) if N else None
    power = float(binom.sf(kc - 1, N, 0.8)) if kc is not None else 0.0
    pv = float(binom.sf(tells - 1, N, 0.5)) if N else None
    return dict(N_songs=N, tells=tells, k_crit=kc, power=round(power, 3), p_songs=pv, pairs=n, right=right, wrong=wrong, ties=ties, left_out=left,
                share=None if share is None else round(share, 3))


def b3_controls(tau):
    """reported only: the bench's B3 (mean of raters) with bar loudness (rms, z within song) and place in the song (bar / bars) as covariates"""
    pr06.TAU = tau; rng = random.Random(20261210); rows = []; rows0 = []
    for f in sorted(glob.glob(os.path.join(DATA, "*.varms.hum"))):
        S = J6.parse(f, rng)
        if len(S["notes"]) < 2: continue
        J6.words_and_stress(S); J6.features(S); x = pr06.b3_values(S); resp = J6.responses(S)[("A", "mean")]
        bs = [b for b in sorted(x) if b in resp]
        if len(bs) < 3: continue
        xv = np.array([x[b] for b in bs], float)
        if xv.std() <= 0: continue
        zz = (xv - xv.mean()) / xv.std(); nb = len(S["bars"])
        rm = [S["bars"][b]["rms"] for b in bs]
        for b, q, r in zip(bs, zz, rm):
            rows0.append((S["name"], resp[b], q))
            if r is not None and S.get("rms_sd"): rows.append((S["name"], resp[b], q, r / S["rms_sd"], b / nb))
    pr06.TAU = 20.0
    f0 = J6.fit(rows0, []); f1 = J6.fit(rows, [0, 1])
    out = {}
    for nm, fr, n in (("bench_form", f0, len(rows0)), ("with_controls", f1, len(rows))):
        out[nm] = None if fr is None else dict(fr, rows=n, p_one_sided=float(stats.t.sf(fr["t"], fr["df"])))
    return out


def main():
    res = dict(rule="PREDICTION.md", dry=DRY, blobs={os.path.relpath(p, LV8): b for p, b in BLOBS.items()}, refused=[], songs={})
    recs = {}
    for f in sorted(glob.glob(os.path.join(DATA, "*.varms.hum"))):
        name = "cc_" + os.path.basename(f).split(".")[0]
        try: r = CC.convert(f)
        except Exception as e: res["refused"].append(dict(file=os.path.basename(f), why=str(e)[:100])); continue
        S = J6.parse(f, random.Random(0)); r["qbpm"] = 60.0 / pr06._sec_per_quarter(S)          # the song's own tempo, on original, probe and control alike
        recs[name] = r
    probe = {s: made(r, P.p06_refrain_low, {"lead", "melody", "harm", "harm_hi", "harm_lo"}, "P06_refrain_low") for s, r in recs.items()}
    ctrl = {s: made(r, P.p_transpose, None, "P02_ctrl_transpose") for s, r in recs.items()}
    if DRY:
        print(f"DRY: {len(recs)} records ({len(res['refused'])} refused); probes made {sum(1 for v in probe.values() if v[0] is not None)}; "
              f"controls made {sum(1 for v in ctrl.values() if v[0] is not None)}; tempo (qbpm) median {np.median([r['qbpm'] for r in recs.values()]):.1f}, "
              f"range {min(r['qbpm'] for r in recs.values()):.0f} to {max(r['qbpm'] for r in recs.values()):.0f}")
        b3 = b3_controls(20.0); print("DRY B3 rows (noise ratings):", {k: (v or {}).get("rows") for k, v in b3.items()})
        return
    out = {}
    for tau in (20.0, 60.0):
        pairs, cl = [], []
        for s, r in recs.items():
            c0, F0 = read(r, tau); row = dict(cost=c0, refrains=[round(x[4], 3) for x in F0 if x[1] and x[4] is not None])
            if probe[s][0] is not None:
                c1, _ = read(probe[s][0], tau); pairs.append(dict(song=s, orig=c0, copy=c1)); row["probe_cost"] = c1
            if ctrl[s][0] is not None:
                c2, F2 = read(ctrl[s][0], tau)
                d = max([abs(a[4] - b[4]) for a, b in zip(F0, F2) if a[4] is not None and b[4] is not None] or [0.0])
                cl.append(dict(song=s, move=abs(c2 - c0), max_dFL=d)); row["control_cost"] = c2
            if tau == 20.0: res["songs"][s] = row
        fl = floor(pairs); moved = sum(1 for c in cl if c["move"] > CTRL_TOL); ok = moved <= 0.25 * len(cl)
        if fl["share"] is None: v = "unreadable"
        elif not ok or fl["share"] < 0.60 or fl["tells"] <= fl["N_songs"] / 2: v = "out"
        elif fl["power"] >= 0.2 and fl["p_songs"] < ALPHA and fl["share"] >= 0.75: v = "passes the floor"
        else: v = "unsettled"
        out[f"tau{int(tau)}"] = dict(probe=fl, control=dict(read=len(cl), moved=moved, tol=CTRL_TOL, rule_met=ok,
                                     max_dFL=max([c["max_dFL"] for c in cl] or [0.0])), verdict=v)
    res["away"] = out
    res["B3_with_controls_reported"] = {f"tau{int(t)}": b3_controls(t) for t in (20.0, 60.0)}
    json.dump(res, open(os.path.join(HERE, "result.json"), "w"), indent=1, default=float)
    L = ["| tau | N songs | tell | power | p (songs) | right | wrong | ties | left out | share | control moved | verdict |", "|" + "---|" * 12]
    for k, o in out.items():
        f = o["probe"]; L.append(f"| {k[3:]} s | {f['N_songs']} | {f['tells']} | {f['power']} | {f['p_songs']:.2e} | {f['right']} | {f['wrong']} | {f['ties']} | "
                                  f"{f['left_out']} | {f['share']} | {o['control']['moved']} of {o['control']['read']} (max dFL {o['control']['max_dFL']:.2e}) | {o['verdict']} |")
    L += ["", "B3 reported (mean of raters, refrains' first two bars):"]
    for k, o in res["B3_with_controls_reported"].items():
        for nm, fr in o.items():
            L.append(f"- {k} {nm}: " + ("none" if fr is None else f"beta {fr['beta']:+.4f}, se {fr['se']:.4f}, t {fr['t']:+.2f}, one-sided p {fr['p_one_sided']:.3f}, rows {fr['rows']}, songs {fr['G']}"))
    open(os.path.join(HERE, "table.md"), "w").write("\n".join(L) + "\n"); print("\n".join(L))


if __name__ == "__main__":
    main()
