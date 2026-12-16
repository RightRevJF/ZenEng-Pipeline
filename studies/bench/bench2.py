"""bench2.py: the bench's four checks (BENCH.md and its amendment of 11 Dec), for any reading that declares its channels.

    python3 bench2.py pr01 [--dry]

A reading module declares CHANNELS, OF_RECORD, B2 (its breaks and control, with the control's tolerance), B3_SIGN (None: not read),
analyse(rec, R), place_cost(A, bars0, ch), song_cost(A, ch) and, when B3 is read, b3_values(S) on a CoCoPops song.
The guard runs first and refuses, before any side, rating, copy or mark is joined, unless BENCH.md, bench2.py, the reading's code and
its PREDICTION.md are committed, unmodified and pushed on judging-research, and the luthier-v8-stage1 worktree sits at the pin.
--dry computes the readings and prints coverage only (ratings replaced by seeded noise through J6's own --dry; no side or mark joined).
Inputs, read-only and outside the repository: /home/claude/lv8 (origin/luthier-v8-stage1 at PIN) and /home/claude/corp/CoCoPops."""
import os, sys, json, gzip, glob, math, random, subprocess, importlib, importlib.util, collections
import numpy as np
from scipy import stats
from scipy.stats import binom

HERE = os.path.dirname(os.path.abspath(__file__)); JR = os.path.join(os.path.dirname(HERE), "judging_research")
sys.path[:0] = [HERE, os.path.join(JR, "run12", "experiments")]
import common12 as C12
REF = os.environ.get("ZENENG_REF", "/home/claude/lv8"); PIN = "803a4bb6"          # BENCH.md, second amendment (11 Dec, PR06); b89fa0af before
CORP = "/home/claude/corp/CoCoPops/Billboard/Data"
DRY = "--dry" in sys.argv
NAME = [a for a in sys.argv[1:] if not a.startswith("--")][0]
FOLDER = os.path.join(HERE, NAME)

head = subprocess.run(["git", "-C", REF, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
if not head.startswith(PIN): raise SystemExit(f"REFUSED: {REF} is at {head[:8]}, not {PIN}")
if not DRY:
    for p in (os.path.join(HERE, "BENCH.md"), os.path.join(HERE, "bench2.py"), os.path.join(HERE, NAME + ".py"), os.path.join(FOLDER, "PREDICTION.md")):
        if not C12._pushed_clean(p): raise SystemExit(f"REFUSED: {p} not committed, unmodified and pushed: nothing joined")

RD = importlib.import_module(NAME)
sys.path.insert(0, os.path.join(REF, "studies", "framework", "order_harmony")); import oh_measures as O
_spec = importlib.util.spec_from_file_location("j6run", os.path.join(JR, "framework", "J6_moments", "run.py"))
J6 = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(J6)
P1 = os.path.join(REF, "studies", "ears_to_notes", "P1")
WRITER6 = ["1", "2", "8", "16", "17", "19"]; SESSION3 = ["3", "18", "18b"]
K = sum(1 for _ in RD.B2) + (1 if RD.B3_SIGN is not None else 0); ALPHA = 0.05 / K; DEFF = 3.0; EFFECT = 0.05
EPS = 1e-12


def load(path):
    return json.load(gzip.open(path)) if path.endswith(".gz") else json.load(open(path))


def ref_path(p):
    if os.path.isabs(p): p = p.replace("/home/claude/zeneng-pipeline/", "")
    for d in (P1, REF):
        f = os.path.join(d, p)
        if os.path.exists(f): return f
    return None


def analyse(path):
    rec = load(path); key = turns = None
    if "lead" not in rec and "key" not in rec:
        key, turns = ("Dm", {55: "D"}) if ("gardener" in path or "fourteenth" in path) else ("C", None)
    return RD.analyse(rec, O.Rec(rec, key, turns))


def costs(A):
    return {c: RD.song_cost(A, c) for c in RD.CHANNELS}


def main():
    res = dict(reading=NAME, dry=DRY, pin=PIN, K=K, alpha=ALPHA, channels=list(RD.CHANNELS), of_record=RD.OF_RECORD)

    # ---- B1 ----
    PL = json.load(open(os.path.join(P1, "PLACES.json"))); b1 = {}
    for pid, p in PL.items():
        side = {}
        for s, bk in (("set_aside", "bars_set_aside"), ("kept", "bars_kept")):
            f = ref_path(p[s])
            if f is None: side[s] = None; continue
            A = analyse(f); bars0 = set()
            for ln in p["lines"]:
                b = ln.get(bk)
                if b: bars0 |= set(range(b[0] - 1, b[1]))
            side[s] = {c: RD.place_cost(A, bars0, c) for c in RD.CHANNELS}
        b1[pid] = side
    if DRY:
        res["B1"] = {pid: {s: (None if v is None else {c: v[c] is not None for c in RD.CHANNELS}) for s, v in sd.items()} for pid, sd in b1.items()}
    else:
        V = {}
        for c in RD.CHANNELS:
            per = {}
            for pid, sd in b1.items():
                ca, ck = (sd.get("set_aside") or {}).get(c), (sd.get("kept") or {}).get(c)
                per[pid] = dict(set_aside=ca, kept=ck, right=bool(ca is not None and ck is not None and ca - ck > EPS),
                                tie=bool(ca is not None and ck is not None and abs(ca - ck) <= EPS), readable=ca is not None and ck is not None)
            ra = sum(x["right"] for x in per.values()); n = len(per)
            r6 = sum(per[i]["right"] for i in WRITER6 if i in per); r3 = sum(per[i]["right"] for i in SESSION3 if i in per)
            V[c] = dict(pairs=per, all=f"{ra} of {n}", writer6=f"{r6} of 6", session3=f"{r3} of 3",
                        verdict_all="passes" if ra >= 9 else ("out" if ra <= 6 else "unsettled"),
                        verdict_writer6="passes" if r6 == 6 else ("out" if r6 <= 3 else "unsettled"),
                        ties=sum(x["tie"] for x in per.values()), readable=sum(x["readable"] for x in per.values()),
                        right_of_readable=f"{ra} of {sum(x['readable'] for x in per.values())}")
        anyr = {pid: any(V[c]["pairs"][pid]["right"] for c in RD.CHANNELS) for pid in b1}
        V["any channel (reported)"] = dict(all=f"{sum(anyr.values())} of {len(anyr)}", writer6=f"{sum(anyr[i] for i in WRITER6 if i in anyr)} of 6",
                                           right=[p for p, v in anyr.items() if v])
        res["B1"] = V
    print("B1 done", flush=True)

    # ---- the songs, B2 and B4 ----
    t1 = json.load(open(os.path.join(REF, "studies/framework/degraded/MANIFEST.json")))
    pr = json.load(open(os.path.join(REF, "studies/framework/probes/MANIFEST.json")))
    for root, man in getattr(RD, "PROBE_MANIFESTS", []):      # BENCH.md, third amendment (16 Dec, P11): a further manifest at a stated commit
        pr += [dict(e, _root=root) for e in json.load(open(os.path.join(root, man)))]
    ours = collections.OrderedDict()
    for e in t1:
        if not e["song"].startswith("real"): ours.setdefault(e["song"], e["source"].replace("luthier-v8-stage1:", ""))
    def copy_file(song, src, kind, s):
        if src == "t1":
            e = next((e for e in t1 if e["song"] == song and e["kind"] == kind and e["strength"] == s and e["file"]), None)
        else:
            e = next((e for e in pr if e["song"] == song and e.get("probe") == kind and e.get("strength") == s and e.get("made") and e.get("file")), None)
        return None if e is None else os.path.join(e.get("_root", REF), e["file"])
    orig = {s: costs(analyse(os.path.join(REF, src))) for s, src in ours.items()}
    extra = {}
    if hasattr(RD, "final_length"):
        extra["final_length_median_by_song"] = {s: RD.final_length(analyse(os.path.join(REF, src))) for s, src in ours.items()}
    if hasattr(RD, "voice"):
        extra["streams_by_song"] = {s: analyse(os.path.join(REF, src))["streams"] for s, src in ours.items()}
    res["extra"] = extra
    b2 = {}
    for T in RD.B2:
        ch = T["channel"]; pairs = []; ctrl = []
        for s in ours:
            for src, kind, st in T["breaks"]:
                f = copy_file(s, src, kind, st)
                if f: pairs.append(dict(song=s, kind=f"{kind} s{st}", copy=costs(analyse(f))[ch], orig=orig[s][ch]))
            src, kind, st = T["control"]; f = copy_file(s, src, kind, st)
            if f: ctrl.append(dict(song=s, copy=costs(analyse(f))[ch], orig=orig[s][ch]))
        if DRY:
            b2[ch] = dict(pairs=len(pairs), readable=sum(1 for p in pairs if p["copy"] is not None and p["orig"] is not None),
                          controls=len(ctrl), songs=sorted({p["song"] for p in pairs})); continue
        per = collections.defaultdict(list); byk = collections.defaultdict(lambda: [0, 0, 0]); ties = wrong = 0
        for p in pairs:
            a, b = p["orig"], p["copy"]; ok = a is not None and b is not None and b - a > EPS; t = a is not None and b is not None and abs(b - a) <= EPS
            per[p["song"]].append(ok); ties += t; wrong += (not ok and not t)
            byk[p["kind"]][0] += ok; byk[p["kind"]][1] += 1; byk[p["kind"]][2] += t
        N = len(per); tells = sum(1 for x in per.values() if sum(x) > len(x) / 2)
        allr = [x for y in per.values() for x in y]; n = len(allr); right = sum(allr); share = right / n if n else 0.0
        kc = next((kk for kk in range(N + 1) if binom.sf(kk - 1, N, 0.5) <= ALPHA), None)
        power = float(binom.sf(kc - 1, N, 0.8)) if kc is not None else 0.0; pv = float(binom.sf(tells - 1, N, 0.5))
        if power >= 0.2 and pv < ALPHA and share >= 0.75: v = "passes"
        elif share < 0.60 or tells <= N / 2: v = "out"
        else: v = "unsettled"
        moved = [c for c in ctrl if c["copy"] is None or c["orig"] is None or abs(c["copy"] - c["orig"]) > T["tol"]]
        cshare = len(moved) / len(ctrl) if ctrl else None
        final = v
        if cshare is not None and cshare > 0.25: final = "out (moves on its control)" if v != "out" else "out (and moves on its control)"
        b2[ch] = dict(N_songs=N, tells=tells, k_crit=kc, power=round(power, 3), p_songs=pv, pairs=n, right=right, wrong=wrong, ties=ties,
                      share=round(share, 3), breaks_verdict=v, control=dict(n=len(ctrl), moved=len(moved), tol=T["tol"],
                      moves={c["song"]: (None if c["copy"] is None or c["orig"] is None else round(c["copy"] - c["orig"], 4)) for c in ctrl}),
                      verdict=final, by_kind={k: dict(right=x[0], n=x[1], ties=x[2]) for k, x in sorted(byk.items())},
                      by_song={s: f"{sum(x)} of {len(x)}" for s, x in per.items()},
                      deltas={f"{p['song']} {p['kind']}": (None if p["copy"] is None or p["orig"] is None else round(p["copy"] - p["orig"], 4)) for p in pairs})
    res["B2"] = b2
    if DRY:
        res["B4"] = dict(songs=list(orig), readable={s: {c: v[c] is not None for c in RD.CHANNELS} for s, v in orig.items()})
    else:
        V4 = {}; nines = ["song52", "song54", "song55"]
        rel = [(n9, o) for n9 in nines for o in ("song70", "song76", "gardener_V3")] + [("song70", "gardener_V3"), ("song76", "gardener_V3"), ("gardener_original", "gardener_V3")]
        for c in RD.CHANNELS:
            cc = {s: orig[s][c] for s in orig}
            if any(v is None for v in cc.values()): V4[c] = dict(costs=cc, verdict="unreadable (a song has no cost)"); continue
            fails = any(cc[n9] >= cc[o] - EPS for n9 in nines for o in ("gardener_V3", "song76"))
            held = [f"{a}<{b}" for a, b in rel if cc[a] < cc[b] - EPS]
            V4[c] = dict(costs={s: round(x, 4) for s, x in cc.items()}, verdict="fails" if fails else "not ruled out", relations=f"{len(held)} of {len(rel)}", held=held)
        res["B4"] = V4
    print("B2, B4 done", flush=True)

    # ---- B3 ----
    if RD.B3_SIGN is None:
        res["B3"] = "not read (the reading makes no claim on arousal)"
    else:
        rng = random.Random(20261210); songs = []
        for f in sorted(glob.glob(os.path.join(CORP, "*.varms.hum"))):
            S = J6.parse(f, rng)
            if len(S["notes"]) < 2: continue
            J6.words_and_stress(S); J6.features(S); songs.append((S, RD.b3_values(S)))
        per_rater = {}
        for r in ("mean", 0, 1, 2, 3):
            rows3 = []
            for S, x in songs:
                resp = J6.responses(S)[("A", r)]; bs = [b for b in sorted(x) if b in resp]
                if len(bs) < 3: continue
                xv = np.array([x[b] for b in bs], float); sd = xv.std()
                if sd <= 0: continue
                zz = (xv - xv.mean()) / sd; rows3 += [(S["name"], resp[b], q) for b, q in zip(bs, zz)]
            fr = J6.fit(rows3, [])
            if r == "mean":
                n = len(rows3); se0 = math.sqrt(DEFF / n) if n else float("inf"); power = float(stats.norm.cdf(EFFECT / se0 - stats.norm.ppf(1 - ALPHA)))
                p1 = float(stats.t.sf(RD.B3_SIGN * fr["t"], fr["df"])) if fr else None
                per_rater["mean"] = dict(fr or {}, rows=n, songs=len({x[0] for x in rows3}), power=round(power, 3), p_one_sided=p1)
            else: per_rater[r] = None if fr is None else round(fr["beta"], 4)
        m = per_rater["mean"]; same = sum(1 for r in (0, 1, 2, 3) if per_rater[r] is not None and np.sign(per_rater[r]) == RD.B3_SIGN)
        if DRY: verdict = "dry (noise ratings)"
        elif m.get("power", 0) < 0.2: verdict = "below power (a reading)"
        elif m.get("beta") is None: verdict = "unreadable"
        elif np.sign(m["beta"]) != RD.B3_SIGN: verdict = "killed"
        elif m["p_one_sided"] < ALPHA and same >= 3: verdict = "holds"
        else: verdict = "unsettled"
        res["B3"] = dict(mean=m, raters=[per_rater[r] for r in (0, 1, 2, 3)], raters_same_sign=same, verdict=verdict,
                         songs_read=len(songs), bars_valued=sum(len(x) for _, x in songs))
    json.dump(res, open(os.path.join(FOLDER, "result_dry.json" if DRY else "result.json"), "w"), indent=1, default=float)
    print(json.dumps({k: res[k] for k in ("B2", "B3", "B4", "extra") if k in res}, default=float)[:6000])


if __name__ == "__main__":
    main()
