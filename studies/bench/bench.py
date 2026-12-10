"""bench.py: the bench's four checks (BENCH.md), fixed for every reading.

    python3 bench.py ledger_11_23 [--dry]

The guard runs first and refuses, before any side, rating, copy or mark is joined, unless BENCH.md, bench.py, the reading's code and its
PREDICTION.md are committed, unmodified and pushed on judging-research, and the luthier-v8-stage1 worktree sits at the pinned commit.
--dry computes the readings and prints coverage only (ratings replaced by seeded noise through J6's own --dry; no side or mark joined).
Inputs, read-only and outside the repository: /home/claude/lv8 (origin/luthier-v8-stage1 at PIN) and /home/claude/corp/CoCoPops."""
import os, sys, json, gzip, glob, math, random, subprocess, importlib, importlib.util, collections
import numpy as np
from scipy import stats
from scipy.stats import binom

HERE = os.path.dirname(os.path.abspath(__file__)); JR = os.path.join(os.path.dirname(HERE), "judging_research")
sys.path[:0] = [HERE, os.path.join(JR, "run12", "experiments")]
import common12 as C12
REF = os.environ.get("ZENENG_REF", "/home/claude/lv8"); PIN = "b8ccd9aa"
CORP = "/home/claude/corp/CoCoPops/Billboard/Data"
DRY = "--dry" in sys.argv
NAME = [a for a in sys.argv[1:] if not a.startswith("--")][0]
FOLDER = os.path.join(HERE, NAME)

head = subprocess.run(["git", "-C", REF, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
if not head.startswith(PIN): raise SystemExit(f"REFUSED: {REF} is at {head[:8]}, not {PIN}")
if not DRY:
    for p in (os.path.join(HERE, "BENCH.md"), os.path.join(HERE, "bench.py"), os.path.join(HERE, NAME + ".py"), os.path.join(FOLDER, "PREDICTION.md")):
        if not C12._pushed_clean(p): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed: nothing joined")

RD = importlib.import_module(NAME)
sys.path.insert(0, os.path.join(REF, "studies", "framework", "order_harmony")); import oh_measures as O
_spec = importlib.util.spec_from_file_location("j6run", os.path.join(JR, "framework", "J6_moments", "run.py"))
J6 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(J6)       # J6's parse and fit, unchanged (its DRY follows ours)
P1 = os.path.join(REF, "studies", "ears_to_notes", "P1")
WRITER6 = ["1", "2", "8", "16", "17", "19"]; SESSION3 = ["3", "18", "18b"]
K = 4; ALPHA = 0.05 / K; DEFF = 3.0; EFFECT = 0.05
VERSIONS = ("LEDGER", "LEDGER_PRINTED")


# ---- structs -------------------------------------------------------------------------------------------------------------
def from_rec(rec, key=None, turns=None):
    R = O.Rec(rec, key, turns); ns = []
    for n in R.notes:
        b = R.bar_of(n["on"]); s = R.bars[b][0]
        ns.append(dict(bar=b, pos=(n["on"] - s) / 12.0, beat=R.beat(n["on"]) / 12.0, midi=n["midi"], tonic=R.barkey[b][0]))
    return dict(notes=ns)


def from_j6(S):
    first = next((n["tonic"] for n in S["notes"] if n["tonic"] is not None), None)
    if first is None: return None
    ns, cur = [], first
    for n in sorted(S["notes"], key=lambda n: (n["on"], n["midi"])):
        if n["tonic"] is not None: cur = n["tonic"]
        b = n["bar"]; ns.append(dict(bar=b, pos=n["on"] - S["bars"][b]["start"], beat=S["bars"][b]["beat"], midi=n["midi"], tonic=cur))
    return dict(notes=ns)


def ref_path(p):
    if os.path.isabs(p): p = p.replace("/home/claude/zeneng-pipeline/", "")
    for d in (P1, REF):
        f = os.path.join(d, p)
        if os.path.exists(f): return f
    return None


def keyed(path):
    """the two Gardener records carry no key: D minor, the turn to D major at bar 55 (the maintainer's V1 run)."""
    return ("Dm", {55: "D"}) if ("gardener" in path or "fourteenth" in path) else (None, None)


def load(path):
    return json.load(gzip.open(path)) if path.endswith(".gz") else json.load(open(path))


# ---- calibration on CoCoPops ---------------------------------------------------------------------------------------------
def cocopops():
    rng = random.Random(20261210); songs = []
    for f in sorted(glob.glob(os.path.join(CORP, "*.varms.hum"))):
        S = J6.parse(f, rng); st = from_j6(S)
        if st is None or len(st["notes"]) < 2: continue
        songs.append((S, RD.bar_inputs(st)))
    return songs


def main():
    res = dict(reading=NAME, dry=DRY, pin=PIN, K=K, alpha=ALPHA)
    songs = cocopops(); rows = [r for _, bi in songs for r in bi.values()]
    cal = dict(LEDGER=RD.calibrate(rows), LEDGER_PRINTED=dict(RD.PRINTED))
    P = cal["LEDGER_PRINTED"]
    shares = dict(te_below_p10=np.mean([r["te"] < P["te_p10"] for r in rows]), te_above_p90=np.mean([r["te"] > P["te_p90"] for r in rows]),
                  ic_at_p75=np.mean([r["ic"] >= P["ic_p75"] for r in rows]), ic_at_p90=np.mean([r["ic"] >= P["ic_p90"] for r in rows]))
    LP = [RD.ledger(bi, P) for _, bi in songs]
    shares["wasted_precision"] = np.mean([x["precision"] <= P["wasted"] for L in LP for x in L.values()])
    shares["ceiling_rs"] = np.mean([x["rs"] > P["ceiling"] for L in LP for x in L.values()])
    res["calibration"] = dict(songs=len(songs), bars=len(rows), recomputed={k: round(v, 3) for k, v in cal["LEDGER"].items()},
                              printed=P, shares_past_printed={k: round(float(v), 3) for k, v in shares.items()},
                              paper_shares=dict(te_below_p10=0.10, te_above_p90=0.10, ic_at_p75=0.25, ic_at_p90=0.10, wasted_precision=0.25, ceiling_rs=0.10))
    print("calibration", json.dumps(res["calibration"]), flush=True)

    # ---- B1 ----
    PL = json.load(open(os.path.join(P1, "PLACES.json"))); b1 = {}
    for pid, p in PL.items():
        side = {}
        for s, bk in (("set_aside", "bars_set_aside"), ("kept", "bars_kept")):
            f = ref_path(p[s])
            if f is None: side[s] = None; continue
            k, t = keyed(f); st = from_rec(load(f), k, t); bi = RD.bar_inputs(st)
            bars0 = set()
            for ln in p["lines"]:
                b = ln.get(bk)
                if b: bars0 |= set(range(b[0] - 1, b[1]))
            side[s] = {v: RD.place_cost(RD.ledger(bi, cal[v]), bars0) for v in VERSIONS}
            side[s]["n_read"] = sum(1 for b in bars0 if b in bi); side[s]["n_place"] = len(bars0)
        b1[pid] = side
    if DRY:
        res["B1"] = {pid: {s: (None if v is None else dict(n_read=v["n_read"], n_place=v["n_place"])) for s, v in sd.items()} for pid, sd in b1.items()}
    else:
        V = {}
        for v in VERSIONS:
            per = {}
            for pid, sd in b1.items():
                a, k = sd.get("set_aside"), sd.get("kept")
                ca, ck = (a or {}).get(v), (k or {}).get(v)
                per[pid] = dict(set_aside=ca, kept=ck, right=bool(ca is not None and ck is not None and ca - ck > 1e-12),
                                tie=bool(ca is None or ck is None or abs(ca - ck) <= 1e-12))
            ra = sum(x["right"] for x in per.values()); n = len(per)
            r6 = sum(per[i]["right"] for i in WRITER6 if i in per); r3 = sum(per[i]["right"] for i in SESSION3 if i in per)
            verdict = "passes" if ra >= 9 else ("out" if ra <= 6 else "unsettled")
            v6 = "passes" if r6 == 6 else ("out" if r6 <= 3 else "unsettled")
            V[v] = dict(pairs=per, all=f"{ra} of {n}", writer6=f"{r6} of 6", session3=f"{r3} of 3", verdict_all=verdict, verdict_writer6=v6,
                        ties=sum(x["tie"] for x in per.values()))
        res["B1"] = V
    print("B1 done", flush=True)

    # ---- B2 (interim) and B4 ----
    man = json.load(open(os.path.join(REF, "studies/framework/degraded/MANIFEST.json")))
    ours = collections.OrderedDict(); copies = collections.defaultdict(list)
    for e in man:
        if e["song"].startswith("real"): continue
        ours.setdefault(e["song"], e["source"].replace("luthier-v8-stage1:", ""))
        if e["file"] and e["kind"] in RD.B2_KINDS: copies[e["song"]].append(e)
    orig = {}
    for s, src in ours.items():
        f = os.path.join(REF, src); k, t = keyed(f); bi = RD.bar_inputs(from_rec(load(f), k, t))
        orig[s] = {v: RD.song_cost(RD.ledger(bi, cal[v])) for v in VERSIONS}
    pairs = []
    for s, cs in copies.items():
        f0 = os.path.join(REF, ours[s]); k, t = keyed(f0)
        for e in cs:
            try: bi = RD.bar_inputs(from_rec(load(os.path.join(REF, e["file"])), k, t)); c = {v: RD.song_cost(RD.ledger(bi, cal[v])) for v in VERSIONS}
            except Exception as ex: c = {v: None for v in VERSIONS}; print("unreadable copy", e["file"], str(ex)[:60])
            pairs.append(dict(song=s, kind=e["kind"], strength=e["strength"], copy=c))
    if DRY:
        res["B2"] = dict(pairs=len(pairs), readable=sum(1 for p in pairs if p["copy"]["LEDGER"] is not None), songs=len(copies))
        res["B4"] = dict(songs=list(orig), readable=sum(1 for v in orig.values() if v["LEDGER"] is not None))
    else:
        V2 = {}
        for v in VERSIONS:
            per = collections.defaultdict(list); byk = collections.defaultdict(lambda: [0, 0, 0]); wrong = ties = 0
            for p in pairs:
                a, b = orig[p["song"]][v], p["copy"][v]
                ok = a is not None and b is not None and b - a > 1e-12; t = a is None or b is None or abs(b - a) <= 1e-12
                per[p["song"]].append(ok); ties += t; wrong += (not ok and not t)
                kk = f"{p['kind']} s{p['strength']}"; byk[kk][0] += ok; byk[kk][1] += 1; byk[kk][2] += t
            N = len(per); tells = sum(1 for x in per.values() if sum(x) > len(x) / 2)
            allr = [x for y in per.values() for x in y]; n = len(allr); right = sum(allr); share = right / n if n else None
            kc = next((kk for kk in range(N + 1) if binom.sf(kk - 1, N, 0.5) <= ALPHA), None)
            power = float(binom.sf(kc - 1, N, 0.8)) if kc is not None else 0.0; pv = float(binom.sf(tells - 1, N, 0.5))
            if power >= 0.2 and pv < ALPHA and share >= 0.75: verdict = "passes"
            elif share < 0.60 or tells <= N / 2: verdict = "out"
            else: verdict = "unsettled"
            V2[v] = dict(N_songs=N, tells=tells, k_crit=kc, power=round(power, 3), p_songs=pv, pairs=n, right=right, wrong=wrong, ties=ties,
                         share=round(share, 3), verdict=verdict, by_kind={k: dict(right=x[0], n=x[1], ties=x[2]) for k, x in sorted(byk.items())},
                         by_song={s: f"{sum(x)} of {len(x)}" for s, x in per.items()})
        res["B2"] = V2
        V4 = {}
        nines = ["song52", "song54", "song55"]
        for v in VERSIONS:
            c = {s: orig[s][v] for s in orig}
            fails = any(c[n9] >= c[o] - 1e-12 for n9 in nines for o in ("gardener_V3", "song76"))
            rel = [(n9, o) for n9 in nines for o in ("song70", "song76", "gardener_V3")] + [("song70", "gardener_V3"), ("song76", "gardener_V3"), ("gardener_original", "gardener_V3")]
            held = [f"{a}<{b}" for a, b in rel if c[a] < c[b] - 1e-12]
            V4[v] = dict(costs={s: round(x, 4) for s, x in c.items()}, verdict="fails" if fails else "not ruled out", relations=f"{len(held)} of {len(rel)}", held=held)
        res["B4"] = V4
    print("B2, B4 done", flush=True)

    # ---- B3 ----
    V3 = {}
    for v in VERSIONS:
        for which, fn in (("RS", RD.bar_value), ("raw_IC", RD.bar_raw)):
            per_rater = {}
            for r in ("mean", 0, 1, 2, 3):
                rows3 = []
                for S, bi in songs:
                    L = RD.ledger(bi, cal[v]); x = fn(L); resp = J6.responses(S)[("A", r)]
                    bs = [b for b in x if b in resp]
                    if len(bs) < 3: continue
                    xv = np.array([x[b] for b in bs], float); sd = xv.std()
                    if sd <= 0: continue
                    z = (xv - xv.mean()) / sd
                    rows3 += [(S["name"], resp[b], zz) for b, zz in zip(bs, z)]
                fr = J6.fit(rows3, [])
                if r == "mean":
                    n = len(rows3); se0 = math.sqrt(DEFF / n) if n else float("inf"); power = float(stats.norm.cdf(EFFECT / se0 - stats.norm.ppf(1 - ALPHA)))
                    p1 = float(stats.t.sf(RD.B3_SIGN * fr["t"], fr["df"])) if fr else None
                    per_rater["mean"] = dict(fr or {}, rows=n, power=round(power, 3), p_one_sided=p1)
                else:
                    per_rater[r] = None if fr is None else round(fr["beta"], 4)
            m = per_rater["mean"]; same = sum(1 for r in (0, 1, 2, 3) if per_rater[r] is not None and np.sign(per_rater[r]) == RD.B3_SIGN)
            if DRY: verdict = "dry (noise ratings)"
            elif m.get("power", 0) < 0.2: verdict = "below power (a reading)"
            elif m.get("beta") is None: verdict = "unreadable"
            elif np.sign(m["beta"]) != RD.B3_SIGN: verdict = "killed"
            elif m["p_one_sided"] < ALPHA and same >= 3: verdict = "holds"
            else: verdict = "unsettled"
            V3[f"{v} {which}"] = dict(mean=m, raters=[per_rater[r] for r in (0, 1, 2, 3)], raters_same_sign=same,
                                      verdict=verdict if which == "RS" else f"(not counted) {verdict}")
    res["B3"] = V3
    json.dump(res, open(os.path.join(FOLDER, "result_dry.json" if DRY else "result.json"), "w"), indent=1, default=float)
    print(json.dumps({k: res[k] for k in ("B2", "B3", "B4") if k in res}, default=float)[:4000])


if __name__ == "__main__":
    main()
