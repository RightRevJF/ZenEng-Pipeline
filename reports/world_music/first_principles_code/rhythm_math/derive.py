"""First-principles derivation of 3/4 and 6/8 bar-rhythm statistics.

Run:   python3 derive.py            (prints every table; ~1-2 min)
       python3 derive.py --quick    (skips the Monte Carlo repetition part)
Writes results.json beside this file.

Nothing here reads any corpus. Every number printed is a consequence of the
metric trees, the scoring rules in rhythm_core.py and the free parameters
(beta, gamma, q, rho) printed with it.
"""
import json
import math
import sys
from collections import Counter, defaultdict

import numpy as np

from rhythm_core import (TREES, tree_info, all_patterns, lhl, cross_equal,
                         ratio_ok, ioi_set_ok, dft, balance, evenness,
                         offbeatness, wnbd, pe_cscore, to_str, iois)

QUICK = "--quick" in sys.argv
RNG = np.random.default_rng(20261128)
OUT = {}
BETAS = [0.0, 0.5, 1.0, 1.5, 2.0, 3.0, 5.0, math.inf]


def hr(t):
    print("\n" + "=" * 78 + "\n" + t + "\n" + "=" * 78)


def table_for(name):
    n, w, beats = tree_info(name)
    rows = []
    for x in all_patterns(n):
        rows.append(dict(
            x=x, s=to_str(x), K=sum(x), down=x[0],
            S=lhl(x, w), E=cross_equal(x, w), R=ratio_ok(x), Rset=ioi_set_ok(x),
            off=offbeatness(x), bal=balance(x), even=evenness(x),
            wnbd=wnbd(x, beats), minioi=min(iois(x)),
        ))
    return n, w, beats, rows


def cost(r, gamma):
    return r["S"] + gamma * r["E"]


def maxent(rows, beta, gamma=0.0, K=None, ratio_filter=False, mu=None):
    """P(x) proportional to exp(-beta*C(x)) [* exp(-mu*K) if mu given],
    over patterns with K onsets (or all non-empty patterns)."""
    sel = [r for r in rows if (K is None or r["K"] == K)
           and (not ratio_filter or r["R"])]
    c = np.array([cost(r, gamma) for r in sel], float)
    if math.isinf(beta):
        logw = np.where(c == c.min(), 0.0, -np.inf)
    else:
        logw = -beta * c
    if mu is not None:
        logw = logw - mu * np.array([r["K"] for r in sel])
    logw -= logw.max()
    p = np.exp(logw)
    p /= p.sum()
    return sel, p


def profile(sel, p, n, beats):
    X = np.array([r["x"] for r in sel], float)
    slot = p @ X                                    # P(onset at slot)
    onbeat = slot[beats] / slot[beats].sum()
    ant = {}
    for b in beats:
        a = np.array([1.0 if (r["x"][b] == 0 and r["x"][(b - 1) % n] == 1) else 0.0
                      for r in sel])
        ant[b] = float(p @ a)
    ant2 = {}
    for b in beats:   # two grid units early (for 16th grids: an eighth early)
        a = np.array([1.0 if (r["x"][b] == 0 and r["x"][(b - 1) % n] == 0
                              and r["x"][(b - 2) % n] == 1) else 0.0 for r in sel])
        ant2[b] = float(p @ a)
    H = float(-(p[p > 0] * np.log(p[p > 0])).sum())
    off = float(sum(slot[s] for s in range(n) if s not in beats) / slot.sum())
    meanS = float(p @ np.array([r["S"] for r in sel], float))
    meanK = float(p @ np.array([r["K"] for r in sel], float))
    return dict(slot=slot.tolist(), onbeat=onbeat.tolist(), ant=ant, ant2=ant2,
                H=H, Neff=math.exp(H), off=off, meanS=meanS, meanK=meanK,
                ED16=float(np.sum(1 - (1 - p) ** 16)))


def fmt(v, k=3):
    return f"{v:.{k}f}"


# ---------------------------------------------------------------------------
hr("1. ENUMERATION COUNTS (onset patterns, cyclic, notes held to next onset)")
TAB = {}
for name in ["3/4@8", "6/8@8", "4/4@8", "3/4@16", "6/8@16", "4/4@16",
             "3/4x2@8", "6/8x2@8"]:
    n, w, beats, rows = table_for(name)
    TAB[name] = (n, w, beats, rows)
    c = Counter()
    for r in rows:
        c["nonempty"] += 1
        c["downbeat"] += r["down"]
        c["S=0"] += r["S"] == 0
        c["S<=1"] += r["S"] <= 1
        c["S=0,E=0"] += (r["S"] == 0 and r["E"] == 0)
        c["ratio{1,2,3}"] += r["R"]
        c["down&ratio"] += (r["down"] and r["R"])
        c["WF=S0E0R"] += (r["S"] == 0 and r["E"] == 0 and r["R"])
        c["WF_lenient=S<=1,R"] += (r["S"] <= 1 and r["R"])
    print(f"{name:9s} n={n:2d} weights={w}")
    print("          " + "  ".join(f"{k}:{v}" for k, v in c.items()))
    OUT.setdefault("counts", {})[name] = dict(c)

# by K for the two 6-slot trees
hr("1b. 6-slot grid: well-formed counts by number of onsets K")
print("K | all | down | 3/4 S=0 | 3/4 S0E0 | 3/4 WF(S0E0R) | 6/8 S=0 | 6/8 S0E0 | 6/8 WF")
r34 = TAB["3/4@8"][3]; r68 = TAB["6/8@8"][3]
for K in range(1, 7):
    a = [r for r in r34 if r["K"] == K]; b = [r for r in r68 if r["K"] == K]
    print(K, "|", len(a), "|", sum(r["down"] for r in a), "|",
          sum(r["S"] == 0 for r in a), "|", sum(r["S"] == 0 and r["E"] == 0 for r in a), "|",
          sum(r["S"] == 0 and r["E"] == 0 and r["R"] for r in a), "|",
          sum(r["S"] == 0 for r in b), "|", sum(r["S"] == 0 and r["E"] == 0 for r in b), "|",
          sum(r["S"] == 0 and r["E"] == 0 and r["R"] for r in b))

# ---------------------------------------------------------------------------
hr("2. THE 32 DOWNBEAT PATTERNS OF A 6-EIGHTH BAR (= compositions of 6)")
print("pattern  IOIs        | 3/4: S E WNBD PEc | 6/8: S E WNBD PEc | ratio |F1| |F2| |F3| bal  even off | fits")
w34 = TAB["3/4@8"][1]; w68 = TAB["6/8@8"][1]
listing = []
for r, q in zip(r34, r68):
    if not r["down"]:
        continue
    x = r["x"]
    F = dft(x)
    pe34 = pe_cscore(x, 2); pe68 = pe_cscore(x, 3)
    wf34 = r["S"] == 0 and r["E"] == 0 and r["R"]
    wf68 = q["S"] == 0 and q["E"] == 0 and q["R"]
    fits = ("both" if wf34 and wf68 else "3/4" if wf34 else "6/8" if wf68 else "-")
    pref = "3/4" if pe34 / 3 < pe68 / 2 else "6/8" if pe68 / 2 < pe34 / 3 else "="  # per clock tick
    listing.append(dict(s=r["s"], iois=iois(x), S34=r["S"], E34=r["E"], S68=q["S"],
                        E68=q["E"], R=r["R"], F=[abs(f) for f in F[1:4]],
                        bal=r["bal"], even=r["even"], off=r["off"], fits=fits,
                        pe34=pe34, pe68=pe68, pe_pref=pref))
    print(f"{r['s']}   {str(iois(x)):11s} |  {r['S']} {r['E']} {r['wnbd']:4.2f} {pe34:2d}  |"
          f"  {q['S']} {q['E']} {q['wnbd']:4.2f} {pe68:2d}  |  {'y' if r['R'] else 'n'}   "
          f"{abs(F[1]):4.2f} {abs(F[2]):4.2f} {abs(F[3]):4.2f} {r['bal']:4.2f} {r['even']:4.2f} {r['off']}  | {fits:4s} PE-pref {pref}")
OUT["listing6"] = listing
print("\nfits tally:", Counter(l["fits"] for l in listing))
print("Povel-Essens clock preference tally (C-score per tick, W=4):", Counter(l["pe_pref"] for l in listing))
print("downbeat patterns obeying the within-bar ratio rule:", sum(l["R"] for l in listing), "of 32")

# ---------------------------------------------------------------------------
hr("3. FOURIER SPECTRUM OF THE METRIC WEIGHT VECTORS (weights shifted to >= 0)")
for name in ["3/4@8", "6/8@8", "3/4@16", "6/8@16"]:
    n, w, beats, _ = TAB[name]
    v = [wi - min(w) for wi in w]
    F = dft(v)
    print(f"{name:7s} w+ = {v}")
    print("         |W_k| k=0..n/2:", " ".join(fmt(abs(f), 2) for f in F),
          "  phases(deg):", " ".join(f"{math.degrees(math.atan2(f.imag, f.real)):.0f}" for f in F))
print("Metric fit <x,w+> = (1/n) sum_k Re(X_k conj W_k): the 3/4 tree loads on k=3 "
      "(quarter pulse), the 6/8 tree on k=2 (dotted-quarter pulse); both on k=1 (downbeat).")

# ---------------------------------------------------------------------------
hr("4. MAX-ENTROPY PRIOR P(x|K) ~ exp(-beta*C(x)): ONSET PROFILES")
MODELS = [("L  (C=S_LHL)", 0.0, False), ("LE (C=S+E)", 1.0, False),
          ("LER(C=S+E, ratio filter)", 1.0, True)]
prof_store = {}
for metre in ["3/4@8", "6/8@8"]:
    n, w, beats, rows = TAB[metre]
    for mname, gamma, rf in MODELS:
        print(f"\n--- {metre}  model {mname} ---")
        if metre == "3/4@8":
            print("K  beta | on-beat shares b1 b2 b3 | b1/b2 b3/b2 | off-beat share | P(antic) b1 b2 b3 per bar | Neff  E[D16]")
        else:
            print("K  beta | slot shares s1..s6 (of all onsets)      | s4/s2 s3/s2 s6/s5 | P(antic) b1 b4 | Neff E[D16]")
        for K in [1, 2, 3, 4]:
            for beta in BETAS:
                sel, p = maxent(rows, beta, gamma, K=K, ratio_filter=rf)
                pr = profile(sel, p, n, beats)
                prof_store[(metre, mname, K, beta)] = pr
                sl = np.array(pr["slot"]); sh = sl / sl.sum()
                if metre == "3/4@8":
                    ob = pr["onbeat"]
                    print(f"{K}  {beta:4} | {fmt(ob[0])} {fmt(ob[1])} {fmt(ob[2])} | "
                          f"{(ob[0]/ob[1] if ob[1] else float('nan')):5.2f} {(ob[2]/ob[1] if ob[1] else float('nan')):5.2f} | "
                          f"{fmt(pr['off'])} | {fmt(pr['ant'][0])} {fmt(pr['ant'][2])} {fmt(pr['ant'][4])} | "
                          f"{pr['Neff']:5.2f} {pr['ED16']:5.2f}")
                else:
                    print(f"{K}  {beta:4} | " + " ".join(fmt(v) for v in sh) +
                          f" | {(sh[3]/sh[1] if sh[1] else float('nan')):5.2f} {(sh[2]/sh[1] if sh[1] else float('nan')):5.2f} "
                          f"{(sh[5]/sh[4] if sh[4] else float('nan')):5.2f} | {fmt(pr['ant'][0])} {fmt(pr['ant'][3])} | "
                          f"{pr['Neff']:5.2f} {pr['ED16']:5.2f}")

# density-constrained (mixture over K): mean onsets per bar = d (exogenous: syllables/bar)
hr("4b. MAX-ENT WITH A DENSITY CONSTRAINT  P(x) ~ exp(-beta*C - mu*K), E[K]=d")


def solve_mu(rows, beta, gamma, d, rf):
    lo, hi = -20.0, 20.0
    for _ in range(80):
        mid = (lo + hi) / 2
        sel, p = maxent(rows, beta, gamma, ratio_filter=rf, mu=mid)
        mk = p @ np.array([r["K"] for r in sel], float)
        if mk > d:
            lo = mid
        else:
            hi = mid
    return (lo + hi) / 2


dens_store = {}
for metre in ["3/4@8", "6/8@8"]:
    n, w, beats, rows = TAB[metre]
    for mname, gamma, rf in MODELS:
        print(f"\n--- {metre} model {mname} ---")
        print(" d  beta |  slot shares (all onsets)              | on-beat shares | off  | antic/bar by beat | mean S | Neff | E[D16]")
        for d in [2.0, 2.5, 3.0]:
            for beta in [0.5, 1.0, 2.0, 3.0, 5.0]:
                mu = solve_mu(rows, beta, gamma, d, rf)
                sel, p = maxent(rows, beta, gamma, ratio_filter=rf, mu=mu)
                pr = profile(sel, p, n, beats)
                dens_store[(metre, mname, d, beta)] = pr
                sl = np.array(pr["slot"]); sh = sl / sl.sum()
                print(f"{d:3} {beta:4} | " + " ".join(fmt(v) for v in sh) + " | " +
                      " ".join(fmt(v) for v in pr["onbeat"]) + f" | {fmt(pr['off'])} | " +
                      " ".join(fmt(pr["ant"][b]) for b in beats) +
                      f" | {pr['meanS']:.2f} | {pr['Neff']:5.2f} | {pr['ED16']:5.2f}")

# ---------------------------------------------------------------------------
hr("5. MODEL D: WELL-FORMED DEEP RHYTHM + DISPLACEMENT ONE DIVISION EARLY (prob q)")
print("Deep = uniform over WF (S=0,E=0,ratio) patterns with E[K]=d (mu solved, beta=inf).")
print("Each beat-level onset whose preceding slot is empty moves one slot early with prob q.")
dispD = {}
for metre in ["3/4@8", "6/8@8"]:
    n, w, beats, rows = TAB[metre]
    for d in [2.0, 2.5, 3.0]:
        mu = solve_mu(rows, math.inf, 1.0, d, True) if False else None
        # beta=inf: restrict to WF set then fit mu on it
        wf = [r for r in rows if r["S"] == 0 and r["E"] == 0 and r["R"]]
        Ks = np.array([r["K"] for r in wf], float)
        lo, hi = -20, 20
        for _ in range(80):
            m = (lo + hi) / 2
            pw = np.exp(-m * Ks); pw /= pw.sum()
            if pw @ Ks > d: lo = m
            else: hi = m
        pw = np.exp(-((lo + hi) / 2) * Ks); pw /= pw.sum()
        X = np.array([r["x"] for r in wf], float)
        slot = pw @ X
        # opportunity: deep onset at b and slot b-1 empty
        opp = {b: float(pw @ np.array([1.0 if (r["x"][b] and not r["x"][(b - 1) % n]) else 0.0
                                        for r in wf])) for b in beats}
        tot = sum(opp.values())
        share = {b: opp[b] / tot for b in beats}
        dispD[(metre, d)] = dict(opp=opp, share=share, deep_slot=slot.tolist())
        print(f"{metre} d={d}: deep slot P(onset) = " + " ".join(fmt(v) for v in slot) +
              " | opportunities per bar by beat " + " ".join(f"b{b}:{fmt(opp[b])}" for b in beats) +
              " | share of anticipations by target " + " ".join(f"b{b}:{fmt(share[b])}" for b in beats))
    print("  Anticipated strong beats per bar = q * sum(opportunities); per strong beat divide by #beats.")
print("\nContrast with model L (surface max-ent): anticipating beat 1 costs S=2 in 3/4 "
      "(note on weight -2 before a rest of weight 0) but anticipating beat 2 or 3 costs S=1;"
      " in 6/8 anticipating beat 1 costs 2 (slot 6, w=-2 -> 0) and beat 4 costs 1.")

# ---------------------------------------------------------------------------
hr("5b. METRE IDENTIFIABILITY: how much early arrival before the bar's metre is lost?")
print("Listener posterior over 12 parses (3/4 or 6/8 tree x 6 rotations), P(x|parse) = exp(-bL*C)/Z_parse,")
print("flat prior. Reported: E[posterior of the true parse] and P(true parse is the MAP parse).")
from rhythm_core import tree_info as _ti


def parse_costs(x, gamma=1.0):
    out = []
    for name in ("3/4@8", "6/8@8"):
        n, w, beats = _ti(name)
        for r in range(n):
            wr = [w[(s - r) % n] for s in range(n)]
            out.append(lhl(x, wr) + gamma * cross_equal(x, wr))
    return np.array(out, float)


allx = [r["x"] for r in TAB["3/4@8"][3]]
COST = np.array([parse_costs(x) for x in allx])      # (63, 12)


def ident(gen_p, true_idx, bL=2.0):
    L = np.exp(-bL * COST)
    L = L / L.sum(axis=0, keepdims=True)              # normalise each parse (Z_parse)
    post = L / L.sum(axis=1, keepdims=True)
    ep = float(gen_p @ post[:, true_idx])
    mapok = float(gen_p @ (post[:, true_idx] >= post.max(axis=1) - 1e-12))
    return ep, mapok


def displaced(deep_p, metre, q):
    """surface distribution after moving each beat-level onset with an empty
    preceding slot one slot early with prob q (independently)."""
    n, w, beats = _ti(metre)
    idx = {tuple(x): i for i, x in enumerate(allx)}
    out = np.zeros(len(allx))
    for i, x in enumerate(allx):
        if deep_p[i] == 0:
            continue
        cand = [b for b in beats if x[b] and not x[(b - 1) % n]]
        for m in range(2 ** len(cand)):
            y = list(x); pr = 1.0
            for j, b in enumerate(cand):
                if (m >> j) & 1:
                    y[b] = 0; y[(b - 1) % n] = 1; pr *= q
                else:
                    pr *= 1 - q
            out[idx[tuple(y)]] += deep_p[i] * pr
    return out


for metre, tidx in (("3/4@8", 0), ("6/8@8", 6)):
    n, w, beats, rows = TAB[metre]
    for d in (2.0, 2.5, 3.0):
        wfm = np.array([1.0 if (r["S"] == 0 and r["E"] == 0 and r["R"]) else 0.0 for r in rows])
        Ks = np.array([r["K"] for r in rows], float)
        lo, hi = -20, 20
        for _ in range(80):
            m = (lo + hi) / 2
            pw = wfm * np.exp(-m * Ks); pw /= pw.sum()
            if pw @ Ks > d: lo = m
            else: hi = m
        deep = wfm * np.exp(-((lo + hi) / 2) * Ks); deep /= deep.sum()
        line = f"{metre} d={d} model D: q -> (E[post true], P(MAP true), antic per strong beat)"
        for q in (0.0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.7):
            sp = displaced(deep, metre, q)
            ep, mp = ident(sp, tidx)
            ant = sum(float(sp @ np.array([1.0 if (x[b] == 0 and x[(b - 1) % n] == 1) else 0.0 for x in allx]))
                      for b in beats) / len(beats)
            line += f"\n     q={q:.1f}: {ep:.3f} {mp:.3f} {ant:.3f}"
        print(line)
    for beta in (0.5, 1.0, 2.0, 3.0):
        sel, p = maxent(rows, beta, 1.0)
        full = np.zeros(len(allx)); 
        idx = {tuple(x): i for i, x in enumerate(allx)}
        for r, pp in zip(sel, p):
            full[idx[tuple(r["x"])]] += pp
        ep, mp = ident(full, tidx)
        ant = sum(float(full @ np.array([1.0 if (x[b] == 0 and x[(b - 1) % n] == 1) else 0.0 for x in allx]))
                  for b in beats) / len(beats)
        print(f"{metre} model LE (no density constraint) beta={beta}: E[post true] {ep:.3f}  P(MAP true) {mp:.3f}  antic/strong beat {ant:.3f}")

# ---------------------------------------------------------------------------
hr("6. 4/4 CHECK AGAINST THE MEASURED ESSEN 4/4 ON-BEAT SHARES (check only, not a fit)")
essen = np.array([19221, 10226, 14280, 13458], float)
print("Essen 4/4 on-beat shares (Huron & Ommen via Murphy 2020):", " ".join(fmt(v) for v in essen / essen.sum()),
      " b4/b2 =", fmt(essen[3] / essen[1], 2), " off-beat share of all onsets =",
      fmt(1 - essen.sum() / 75242))
n, w, beats, rows = TAB["4/4@8"]
qb = [0, 2, 4, 6]
for mname, gamma, rf in MODELS:
    print(f"--- 4/4@8 model {mname} ---")
    for d in [3.0, 4.0]:
        for beta in [0.5, 1.0, 2.0, 3.0, 5.0]:
            mu = solve_mu(rows, beta, gamma, d, rf)
            sel, p = maxent(rows, beta, gamma, ratio_filter=rf, mu=mu)
            pr = profile(sel, p, n, qb)
            ob = pr["onbeat"]
            print(f" d={d} beta={beta}: b1..b4 " + " ".join(fmt(v) for v in ob) +
                  f" | b4/b2 {ob[3]/ob[1]:.2f} b3/b2 {ob[2]/ob[1]:.2f} | off {fmt(pr['off'])}")

# ---------------------------------------------------------------------------
hr("7. SIXTEENTH RESOLUTION (12 slots per bar) with London's 100 ms floor")
for metre in ["3/4@16", "6/8@16"]:
    n, w, beats, rows = TAB[metre]
    # tempo: 3/4 quarter = 60..180; 6/8 dotted quarter = 40..120
    if metre == "3/4@16":
        tempi = [(bpm, 60000 / bpm / 4) for bpm in (72, 96, 120, 150, 180)]
        lab = "quarter bpm"
    else:
        tempi = [(bpm, 60000 / bpm / 6) for bpm in (44, 56, 72, 96, 120)]
        lab = "dotted-quarter bpm"
    wfall = [r for r in rows if r["S"] == 0 and r["E"] == 0 and r["R"]]
    print(f"{metre}: WF(S0,E0,ratio) = {len(wfall)} of {len(rows)} non-empty patterns")
    for bpm, ms16 in tempi:
        ok = [r for r in wfall if r["minioi"] * ms16 >= 100]
        ok_any = [r for r in rows if r["minioi"] * ms16 >= 100]
        print(f"   {lab} {bpm:4d}: 16th = {ms16:5.1f} ms; patterns obeying 100 ms floor {len(ok_any)}, WF & floor {len(ok)}")
    for mname, gamma, rf in MODELS[:2]:
        print(f"  model {mname}")
        for d in [2.5, 3.0, 4.0]:
            for beta in [1.0, 2.0, 3.0]:
                mu = solve_mu(rows, beta, gamma, d, rf)
                sel, p = maxent(rows, beta, gamma, ratio_filter=rf, mu=mu)
                pr = profile(sel, p, n, beats)
                sl = np.array(pr["slot"]); sh = sl / sl.sum()
                eighths = [sh[i] for i in range(0, n, 2)]
                print(f"   d={d} beta={beta}: eighth-slot shares " + " ".join(fmt(v) for v in eighths) +
                      f" | 16th-offbeat share {fmt(sum(sh[1::2]))} | on-beat " +
                      " ".join(fmt(v) for v in pr["onbeat"]) +
                      " | antic 16th-early " + " ".join(fmt(pr['ant'][b]) for b in beats) +
                      " | antic 8th-early " + " ".join(fmt(pr['ant2'][b]) for b in beats) +
                      f" | Neff {pr['Neff']:.1f} E[D16] {pr['ED16']:.2f}")

# ---------------------------------------------------------------------------
hr("8. ONE- AND TWO-BAR WINDOWS AT EIGHTHS: does the cyclic one-bar assumption matter?")
for metre in ["3/4x2@8", "6/8x2@8"]:
    n, w, beats, rows = TAB[metre]
    bar_beats = [b for b in beats]
    for mname, gamma, rf in MODELS[:2]:
        for d in [4.0, 5.0]:
            for beta in [1.0, 2.0, 3.0]:
                mu = solve_mu(rows, beta, gamma, d, rf)
                sel, p = maxent(rows, beta, gamma, ratio_filter=rf, mu=mu)
                pr = profile(sel, p, n, beats)
                ob = pr["onbeat"]
                print(f"{metre} {mname} d={d} beta={beta}: on-beat shares " + " ".join(fmt(v) for v in ob) +
                      " | antic " + " ".join(fmt(pr['ant'][b]) for b in beats) +
                      f" | Neff(2-bar) {pr['Neff']:.1f}")

# ---------------------------------------------------------------------------
if not QUICK:
    hr("9. HOW MANY DISTINCT BAR RHYTHMS IN 16 BARS?")
    print("Base distribution: model LE, density d, beta. Three generators:")
    print(" iid: every bar drawn fresh;  copy(rho): with prob rho a bar copies a uniformly chosen earlier bar;")
    print(" tree(rho): 16 = 2x2x2x2 binary spans; the second half of each span copies the first with prob rho.")

    def sample_iid(p, m, reps):
        idx = RNG.choice(len(p), size=(reps, m), p=p)
        return np.array([len(set(r)) for r in idx])

    def sample_copy(p, rho, m, reps):
        out = np.empty(reps, int)
        fresh = RNG.choice(len(p), size=(reps, m), p=p)
        u = RNG.random((reps, m))
        pick = RNG.random((reps, m))
        for t in range(reps):
            seq = []
            for i in range(m):
                if i > 0 and u[t, i] < rho:
                    seq.append(seq[int(pick[t, i] * i)])
                else:
                    seq.append(fresh[t, i])
            out[t] = len(set(seq))
        return out

    def sample_tree(p, rho, levels, reps):
        out = np.empty(reps, int)
        for t in range(reps):
            def gen(l):
                if l == 0:
                    return [RNG.choice(len(p), p=p)]
                a = gen(l - 1)
                b = list(a) if RNG.random() < rho else gen(l - 1)
                return a + b
            out[t] = len(set(gen(levels)))
        return out

    rep_store = {}
    for metre in ["3/4@8", "6/8@8"]:
        n, w, beats, rows = TAB[metre]
        for d in [2.0, 2.5, 3.0]:
            for beta in [1.0, 2.0, 3.0, 5.0]:
                mu = solve_mu(rows, beta, 1.0, d, False)
                sel, p = maxent(rows, beta, 1.0, mu=mu)
                H = float(-(p[p > 0] * np.log(p[p > 0])).sum())
                iid = sample_iid(p, 16, 20000)
                line = f"{metre} d={d} beta={beta}: Neff={math.exp(H):5.1f} iid E[D]={iid.mean():5.2f} (IQR {np.percentile(iid,25):.0f}-{np.percentile(iid,75):.0f})"
                res = {}
                for rho in [0.2, 0.4, 0.5, 0.6, 0.7]:
                    c = sample_copy(p, rho, 16, 3000).mean()
                    tr = sample_tree(p, rho, 4, 3000).mean()
                    res[rho] = (c, tr)
                line += " | copy/tree E[D] at rho " + " ".join(f"{r}:{v[0]:.1f}/{v[1]:.1f}" for r, v in res.items())
                print(line)
                rep_store[f"{metre}|{d}|{beta}"] = dict(Neff=math.exp(H), iid=float(iid.mean()),
                                                        copy_tree={str(k): v for k, v in res.items()})
    OUT["repetition"] = rep_store

    hr("9b. CLOSED FORMS (no collisions) and the rho that gives 10 and 6")
    print("copy(rho):  E[D] = 1 + sum_{i=1}^{15} (1-rho) * (1 - collision)  ~ 1 + 15(1-rho)")
    for D in (10, 6):
        print(f"   D={D}: rho ~ {1 - (D - 1) / 15:.3f} (no collisions)")
    print("tree(rho): E[D] = (2-rho)^4 (no collisions)")
    for D in (10, 6):
        print(f"   D={D}: rho = 2 - D^(1/4) = {2 - D ** 0.25:.3f}")
    print("Deterministic forms, 4 phrases x 4 bars (letters = bar rhythms):")
    forms = {
        "no repetition": "abcd efgh ijkl mnop",
        "AABA, phrases all-new bars (abcd)": "abcd abcd efgh abcd",
        "AABA, phrases x y x z (abac / dfdg)": "abac abac dfdg abac",
        "AABA, x y x z, B shares A's cadence bar": "abac abac dfdc abac",
        "AABA, phrases x x y z (aabc / ddef)": "aabc aabc ddef aabc",
        "ABAB' (period x y x z, z new in B')": "abac dfdg abac dfdh",
        "two 8-bar periods, ant/cons x y x z / x y x w": "abac abad abac abad",
        "ABAC, phrases x y x z": "abac dfdg abac hjhk",
    }
    for k, v in forms.items():
        print(f"   {k:45s} {v}   D={len(set(v.replace(' ', '')))}  repeated-bar share={(16 - len(set(v.replace(' ', ''))))/16:.3f}")


    hr("9c. LAG STRUCTURE: exact repeats of a 2-bar unit one back vs two back (8 units)")
    def lag_rates(seq):
        u = [tuple(seq[2*i:2*i+2]) for i in range(8)]
        l1 = np.mean([u[j] == u[j-1] for j in range(1, 8)])
        l2 = np.mean([u[j] == u[j-2] for j in range(2, 8)])
        return l1, l2
    n, w, beats, rows = TAB["3/4@8"]
    mu = solve_mu(rows, 2.0, 1.0, 2.5, False)
    sel, p = maxent(rows, 2.0, 1.0, mu=mu)
    def gen_tree(rhos):   # rhos[l] for span 2^(l+1) bars, l=0 (bar pairs) .. 3 (8|8)
        def g(l):
            if l < 0:
                return [RNG.choice(len(p), p=p)]
            a = g(l - 1)
            return a + (list(a) if RNG.random() < rhos[l] else g(l - 1))
        return g(3)
    for lab, rhos in [("iid", (0, 0, 0, 0)), ("tree equal rho=0.3", (0.3,)*4),
                      ("tree equal rho=0.5", (0.5,)*4),
                      ("phrase-level only: rho_2bar->4=0, 4->8=0.7, 8->16=0.7, bar=0.3", (0.3, 0.0, 0.7, 0.7))]:
        L = np.array([lag_rates(gen_tree(rhos)) for _ in range(4000)])
        D = np.mean([len(set(gen_tree(rhos))) for _ in range(4000)])
        print(f"   {lab:62s} lag1 {L[:,0].mean():.3f}  lag2 {L[:,1].mean():.3f}  E[D] {D:.2f}")
    for k, v in forms.items():
        l1, l2 = lag_rates(list(v.replace(' ', '')))
        print(f"   form {k:45s} lag1 {l1:.3f} lag2 {l2:.3f}")

OUT["profiles_K"] = {f"{k[0]}|{k[1]}|K{k[2]}|b{k[3]}": dict(onbeat=v["onbeat"], slot=v["slot"],
                     ant=v["ant"], Neff=v["Neff"], ED16=v["ED16"], off=v["off"])
                     for k, v in prof_store.items()}
OUT["profiles_d"] = {f"{k[0]}|{k[1]}|d{k[2]}|b{k[3]}": dict(onbeat=v["onbeat"], slot=v["slot"],
                     ant=v["ant"], Neff=v["Neff"], ED16=v["ED16"], off=v["off"], meanS=v["meanS"])
                     for k, v in dens_store.items()}
OUT["modelD"] = {f"{k[0]}|{k[1]}": v for k, v in dispD.items()}
with open(__file__.replace("derive.py", "results.json"), "w") as f:
    json.dump(OUT, f, indent=1, default=str)
print("\nwrote results.json")
